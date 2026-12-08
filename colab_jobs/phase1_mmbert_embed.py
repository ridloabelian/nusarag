#!/usr/bin/env python3
"""Phase 1 on Colab GPU:
1. 60-second smoke test (Matryoshka InfoNCE + ONNX opset17 + QUInt8 cosine parity)
2. External TyDiQA-ID loader & strict zero-leakage filter + BM25 hard-negative mining
3. Matryoshka Representation Learning (384/256/128/64d) + Hard-Negative InfoNCE on jhu-clsp/mmBERT-small (8K ctx)
4. SentenceTransformers export (no custom code needed) + Per-Channel QUInt8 ONNX export & parity audit
5. Full-corpus evaluation across 4 suites (test_asymmetric_slang, test_regional_codemix, test_long_context_traps, tydiqa_id_val)
   against BM25Okapi, untuned mmBERT-small, and LazarusNLP/all-indo-e5-small-v4
6. Browser KB index generation & Stage-1 Top-20 candidate pools export for Phase 2 Reranker
"""

from __future__ import annotations

import gc
import hashlib
import json
import math
import os
import random
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["TORCH_COMPILE_DISABLE"] = "1"
os.environ["HF_HUB_DISABLE_IMPLICIT_TOKEN"] = "1"
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"

import numpy as np
import onnx
import onnxruntime as ort
import torch
import torch._dynamo
import torch.nn as nn
import torch.nn.functional as F
from datasets import load_dataset
from onnxruntime.quantization import QuantType, quantize_dynamic
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from torch.utils.data import DataLoader, Dataset
from transformers import AutoConfig, AutoModel, AutoTokenizer, get_cosine_schedule_with_warmup

torch._dynamo.config.disable = True
torch.backends.cuda.matmul.allow_tf32 = True

BASE_MODEL_ID = "jhu-clsp/mmBERT-small"
INDO_E5_BASELINE_ID = "LazarusNLP/all-indo-e5-small-v4"
MRL_DIMS = [384, 256, 128, 64]
MRL_WEIGHTS = [1.0, 0.75, 0.50, 0.35]
TEMPERATURE = 0.05  # InfoNCE scale = 20.0


def set_seed(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def norm_text(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def mean_pool_norm(last_hidden: torch.Tensor, attention_mask: torch.Tensor) -> torch.Tensor:
    mask = attention_mask.unsqueeze(-1).to(last_hidden.dtype)
    summed = torch.sum(last_hidden * mask, dim=1)
    denom = torch.clamp(mask.sum(dim=1), min=1e-9)
    pooled = summed / denom
    return F.normalize(pooled.float(), p=2, dim=-1)


class EmbedExportWrapper(nn.Module):
    """Wraps ModernBERT backbone -> L2-normalized mean-pooled [B, 384] vector."""

    def __init__(self, encoder: nn.Module) -> None:
        super().__init__()
        self.encoder = encoder

    def forward(self, input_ids: torch.Tensor, attention_mask: torch.Tensor) -> torch.Tensor:
        out = self.encoder(input_ids=input_ids, attention_mask=attention_mask, return_dict=True)
        return mean_pool_norm(out.last_hidden_state, attention_mask)


class TripletDataset(Dataset):
    def __init__(self, rows: list[dict[str, Any]], tokenizer: Any, max_length: int = 1280) -> None:
        self.items: list[dict[str, Any]] = []
        for r in rows:
            q_enc = tokenizer(f"query: {r['query']}", truncation=True, max_length=256, add_special_tokens=True)
            p_enc = tokenizer(f"passage: {r['pos_text']}", truncation=True, max_length=max_length, add_special_tokens=True)
            n_enc = tokenizer(f"passage: {r['hard_neg_text']}", truncation=True, max_length=max_length, add_special_tokens=True)
            sort_len = len(q_enc["input_ids"]) + max(len(p_enc["input_ids"]), len(n_enc["input_ids"]))
            self.items.append({
                "q_ids": q_enc["input_ids"],
                "p_ids": p_enc["input_ids"],
                "n_ids": n_enc["input_ids"],
                "pos_id": str(r["pos_id"]),
                "sort_len": sort_len,
            })

    def __len__(self) -> int:
        return len(self.items)

    def __getitem__(self, idx: int) -> dict[str, Any]:
        return self.items[idx]


def make_triplet_collator(pad_token_id: int):
    def pad_seq(seqs: list[list[int]]) -> tuple[torch.Tensor, torch.Tensor]:
        ml = max(len(s) for s in seqs)
        ids = torch.full((len(seqs), ml), pad_token_id, dtype=torch.long)
        mask = torch.zeros((len(seqs), ml), dtype=torch.long)
        for i, s in enumerate(seqs):
            ids[i, : len(s)] = torch.tensor(s, dtype=torch.long)
            mask[i, : len(s)] = 1
        return ids, mask

    def collate(batch: list[dict[str, Any]]) -> dict[str, Any]:
        q_ids, q_mask = pad_seq([x["q_ids"] for x in batch])
        p_ids, p_mask = pad_seq([x["p_ids"] for x in batch])
        n_ids, n_mask = pad_seq([x["n_ids"] for x in batch])
        return {
            "q_ids": q_ids,
            "q_mask": q_mask,
            "p_ids": p_ids,
            "p_mask": p_mask,
            "n_ids": n_ids,
            "n_mask": n_mask,
            "pos_ids": [x["pos_id"] for x in batch],
        }

    return collate


def build_bucketed_loader(dataset: TripletDataset, batch_size: int, collate_fn: Any, seed: int) -> DataLoader:
    """Length-sorted megabatch bucketing (window 64) to minimize padding waste without breaking randomness."""
    rng = random.Random(seed)
    indices = list(range(len(dataset)))
    rng.shuffle(indices)
    window = max(batch_size * 8, 64)
    ordered_batches: list[list[int]] = []
    for start in range(0, len(indices), window):
        chunk = indices[start : start + window]
        chunk.sort(key=lambda idx: dataset.items[idx]["sort_len"])
        for b_start in range(0, len(chunk), batch_size):
            ordered_batches.append(chunk[b_start : b_start + batch_size])
    rng.shuffle(ordered_batches)
    flat = [idx for b in ordered_batches for idx in b]
    return DataLoader(dataset, batch_size=batch_size, sampler=flat, shuffle=False, collate_fn=collate_fn)


def matryoshka_infonce_loss(
    q_emb: torch.Tensor,
    p_emb: torch.Tensor,
    n_emb: torch.Tensor,
    pos_ids: list[str],
) -> torch.Tensor:
    bsz = q_emb.size(0)
    cand_emb = torch.cat([p_emb, n_emb], dim=0)  # [2B, D]
    # Mask accidental in-batch positive collisions (excluding the diagonal positive)
    false_neg_mask = torch.zeros((bsz, 2 * bsz), dtype=torch.bool, device=q_emb.device)
    for i in range(bsz):
        for j in range(bsz):
            if i != j and pos_ids[i] == pos_ids[j]:
                false_neg_mask[i, j] = True

    targets = torch.arange(bsz, device=q_emb.device, dtype=torch.long)
    with torch.amp.autocast("cuda", enabled=False):
        q_f = q_emb.float()
        c_f = cand_emb.float()
        total_loss = torch.tensor(0.0, device=q_emb.device, dtype=torch.float32)
        weight_sum = sum(MRL_WEIGHTS)
        for dim, w in zip(MRL_DIMS, MRL_WEIGHTS):
            qd = F.normalize(q_f[:, :dim], p=2, dim=-1)
            cd = F.normalize(c_f[:, :dim], p=2, dim=-1)
            logits = torch.matmul(qd, cd.T) / TEMPERATURE
            logits = logits.masked_fill(false_neg_mask, -1e9)
            total_loss = total_loss + (w / weight_sum) * F.cross_entropy(logits, targets)
    return total_loss


@torch.no_grad()
def encode_pytorch_texts(
    model: nn.Module,
    tokenizer: Any,
    texts: list[str],
    device: torch.device,
    max_length: int = 1536,
    batch_size: int = 24,
    compute_dtype: torch.dtype = torch.float16,
) -> np.ndarray:
    model.eval()
    order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
    vecs: list[np.ndarray | None] = [None] * len(texts)
    for s in range(0, len(order), batch_size):
        idxs = order[s : s + batch_size]
        chunk = [texts[i] for i in idxs]
        enc = tokenizer(chunk, padding=True, truncation=True, max_length=max_length, return_tensors="pt")
        ids = enc["input_ids"].to(device)
        mask = enc["attention_mask"].to(device)
        with torch.amp.autocast("cuda", dtype=compute_dtype, enabled=(device.type == "cuda")):
            out = model(input_ids=ids, attention_mask=mask, return_dict=True)
        emb = mean_pool_norm(out.last_hidden_state, mask).cpu().numpy().astype(np.float32)
        for j, orig_i in enumerate(idxs):
            vecs[orig_i] = emb[j]
    return np.stack([v for v in vecs if v is not None], axis=0)


@torch.no_grad()
def encode_onnx_texts(
    sess: ort.InferenceSession,
    tokenizer: Any,
    texts: list[str],
    max_length: int = 1536,
    batch_size: int = 16,
    log_tag: str = "",
) -> np.ndarray:
    order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
    vecs: list[np.ndarray | None] = [None] * len(texts)
    t_enc = time.time()
    for step_idx, s in enumerate(range(0, len(order), batch_size), start=1):
        idxs = order[s : s + batch_size]
        chunk = [texts[i] for i in idxs]
        enc = tokenizer(chunk, padding=True, truncation=True, max_length=max_length, return_tensors="np")
        emb = sess.run(
            ["sentence_embedding"],
            {
                "input_ids": enc["input_ids"].astype(np.int64),
                "attention_mask": enc["attention_mask"].astype(np.int64),
            },
        )[0]
        for j, orig_i in enumerate(idxs):
            vecs[orig_i] = emb[j].astype(np.float32)
        if log_tag and (step_idx % 10 == 0 or s + batch_size >= len(order)):
            done_n = min(len(order), s + batch_size)
            print(f"    [ONNX {log_tag}] encoded {done_n}/{len(order)} ({time.time()-t_enc:.1f}s)", flush=True)
    return np.stack([v for v in vecs if v is not None], axis=0)


def compute_retrieval_metrics(
    scores_matrix: np.ndarray,
    gold_doc_indices: list[int],
    corpus_ids: list[str],
) -> dict[str, Any]:
    """Compute exact nDCG@10, MRR@10, Recall@1, Recall@10 over full candidate matrix."""
    n = len(gold_doc_indices)
    ndcgs: list[float] = []
    mrrs: list[float] = []
    r1 = 0
    r10 = 0
    top20_lists: list[list[tuple[int, float]]] = []

    top_k = min(20, scores_matrix.shape[1])
    for i in range(n):
        row = scores_matrix[i]
        sorted_idx = np.argsort(-row, kind="stable")[:top_k]
        top_list = [(int(idx), float(row[idx])) for idx in sorted_idx]
        top20_lists.append(top_list)

        gold = gold_doc_indices[i]
        rank = None
        for r_pos, idx in enumerate(sorted_idx[:10], start=1):
            if int(idx) == gold:
                rank = r_pos
                break
        if rank is not None:
            ndcgs.append(1.0 / math.log2(rank + 1.0))
            mrrs.append(1.0 / float(rank))
            r10 += 1
            if rank == 1:
                r1 += 1
        else:
            ndcgs.append(0.0)
            mrrs.append(0.0)

    return {
        "n": n,
        "ndcg@10": round(float(np.mean(ndcgs)), 4),
        "mrr@10": round(float(np.mean(mrrs)), 4),
        "recall@1": round(r1 / max(1, n), 4),
        "recall@10": round(r10 / max(1, n), 4),
        "_top20": top20_lists,
    }


def eval_mrl_dims(
    q_vecs_384: np.ndarray,
    d_vecs_384: np.ndarray,
    gold_indices: list[int],
    corpus_ids: list[str],
    dims: list[int] = MRL_DIMS,
) -> dict[str, dict[str, Any]]:
    res: dict[str, dict[str, Any]] = {}
    for d in dims:
        qd = q_vecs_384[:, :d].copy()
        dd = d_vecs_384[:, :d].copy()
        qd /= np.maximum(np.linalg.norm(qd, axis=1, keepdims=True), 1e-12)
        dd /= np.maximum(np.linalg.norm(dd, axis=1, keepdims=True), 1e-12)
        sims = qd @ dd.T
        m = compute_retrieval_metrics(sims, gold_indices, corpus_ids)
        m.pop("_top20", None)
        res[f"d{d}"] = m
    return res


def eval_bm25_suite(queries: list[str], corpus_texts: list[str], gold_indices: list[int], corpus_ids: list[str]) -> dict[str, Any]:
    tok_fn = lambda s: re.findall(r"[a-z0-9]+", s.lower())
    bm25 = BM25Okapi([tok_fn(t) for t in corpus_texts])
    scores = np.stack([bm25.get_scores(tok_fn(q)) for q in queries], axis=0)
    m = compute_retrieval_metrics(scores, gold_indices, corpus_ids)
    m.pop("_top20", None)
    return m


def prepare_tydiqa_indonesian(work_dir: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Load TyDiQA secondary_task Indonesian rows with strict train/val zero-leakage filtering & BM25 hard-negative mining."""
    ds = load_dataset("google-research-datasets/tydiqa", "secondary_task")
    val_raw = [dict(r) for r in ds["validation"] if str(r["id"]).startswith("indonesian-")]
    tr_raw = [dict(r) for r in ds["train"] if str(r["id"]).startswith("indonesian-")]

    # Deduplicate validation questions and build unique validation passage pool
    val_passages_map: dict[str, dict[str, str]] = {}
    val_queries: list[dict[str, Any]] = []
    seen_val_q: set[str] = set()
    val_norm_ctx: set[str] = set()
    val_norm_q: set[str] = set()

    for r in val_raw:
        ctx_full = f"{r['title'].strip()} — {r['context'].strip()}"
        nc = norm_text(r["context"])
        nq = norm_text(r["question"])
        val_norm_ctx.add(nc)
        val_norm_q.add(nq)
        if nc not in val_passages_map:
            doc_id = f"tydi_val_{len(val_passages_map):04d}"
            val_passages_map[nc] = {
                "doc_id": doc_id,
                "title": r["title"].strip(),
                "text": ctx_full,
            }
        doc_id = val_passages_map[nc]["doc_id"]
        if nq not in seen_val_q:
            seen_val_q.add(nq)
            val_queries.append({
                "id": r["id"],
                "query": r["question"].strip(),
                "pos_id": doc_id,
                "pos_text": ctx_full,
                "title": r["title"].strip(),
            })

    # Zero-leakage filter on TyDiQA train against validation
    clean_tr: list[dict[str, Any]] = []
    tr_passages_map: dict[str, dict[str, str]] = {}
    removed_leak = 0
    for r in tr_raw:
        nc = norm_text(r["context"])
        nq = norm_text(r["question"])
        if nc in val_norm_ctx or nq in val_norm_q:
            removed_leak += 1
            continue
        ctx_full = f"{r['title'].strip()} — {r['context'].strip()}"
        if nc not in tr_passages_map:
            tr_passages_map[nc] = {
                "doc_id": f"tydi_tr_{len(tr_passages_map):04d}",
                "title": r["title"].strip(),
                "text": ctx_full,
                "nc": nc,
            }
        clean_tr.append({**r, "pos_text": ctx_full, "pos_nc": nc, "pos_id": tr_passages_map[nc]["doc_id"]})

    # Mine 1 BM25 lexical hard-negative passage per TyDiQA train query
    tr_corpus_list = list(tr_passages_map.values())
    tok_fn = lambda s: re.findall(r"[a-z0-9]+", s.lower())
    bm25 = BM25Okapi([tok_fn(d["text"]) for d in tr_corpus_list])

    tr_triplets: list[dict[str, Any]] = []
    for idx, r in enumerate(clean_tr):
        q = r["question"].strip()
        scores = bm25.get_scores(tok_fn(q))
        top_idxs = np.argsort(-scores)[:15]
        chosen_neg = None
        for ci in top_idxs:
            cand = tr_corpus_list[int(ci)]
            if cand["doc_id"] != r["pos_id"] and norm_text(cand["title"]) != norm_text(r["title"]):
                chosen_neg = cand
                break
        if chosen_neg is None:
            chosen_neg = tr_corpus_list[(idx + 17) % len(tr_corpus_list)]
            if chosen_neg["doc_id"] == r["pos_id"]:
                chosen_neg = tr_corpus_list[(idx + 29) % len(tr_corpus_list)]
        tr_triplets.append({
            "id": r["id"],
            "split": "tydiqa_id_train",
            "query": q,
            "pos_id": r["pos_id"],
            "pos_text": r["pos_text"],
            "hard_neg_id": chosen_neg["doc_id"],
            "hard_neg_text": chosen_neg["text"],
        })

    # Double-assert zero leakage
    tr_q_set = {norm_text(x["query"]) for x in tr_triplets}
    tr_p_set = {norm_text(x["pos_text"]) for x in tr_triplets}
    va_q_set = {norm_text(x["query"]) for x in val_queries}
    va_p_set = {norm_text(v["text"]) for v in val_passages_map.values()}
    assert len(tr_q_set & va_q_set) == 0 and len(tr_p_set & va_p_set) == 0, "TyDiQA train/val leak detected!"

    work_dir.mkdir(parents=True, exist_ok=True)
    (work_dir / "tydiqa_train_triplets.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in tr_triplets) + "\n", encoding="utf-8"
    )
    tydi_val_bundle = {
        "queries": val_queries,
        "corpus": list(val_passages_map.values()),
        "stats": {
            "raw_train": len(tr_raw),
            "filtered_train_leaks_removed": removed_leak,
            "clean_train_triplets": len(tr_triplets),
            "raw_val": len(val_raw),
            "unique_val_queries": len(val_queries),
            "unique_val_corpus": len(val_passages_map),
        },
    }
    (work_dir / "tydiqa_val_eval.json").write_text(json.dumps(tydi_val_bundle, ensure_ascii=False, indent=2), encoding="utf-8")
    print("[Step 1B TyDiQA-ID Zero-Leakage Stats]", json.dumps(tydi_val_bundle["stats"], indent=2), flush=True)
    return tr_triplets, tydi_val_bundle


def export_and_quantize_onnx(
    fp16_model_dir: Path,
    onnx_dir: Path,
    tokenizer: Any,
    sample_texts: list[str],
) -> dict[str, Any]:
    """Export eager FP32 ONNX -> validate parity + padding invariance -> Per-Channel QUInt8."""
    onnx_dir.mkdir(parents=True, exist_ok=True)
    cfg = AutoConfig.from_pretrained(str(fp16_model_dir))
    cfg.reference_compile = False
    cfg._attn_implementation = "eager"
    model = AutoModel.from_pretrained(str(fp16_model_dir), config=cfg, torch_dtype=torch.float32).cpu().eval()
    if hasattr(model, "config"):
        model.config.reference_compile = False
        model.config._attn_implementation = "eager"

    wrapper = EmbedExportWrapper(model).eval()
    tmp_dir = Path(tempfile.mkdtemp(prefix="nusarag_onnx_"))
    fp32_path = tmp_dir / "fp32.onnx"
    prep_path = tmp_dir / "prep.onnx"

    dummy_ids = torch.tensor([[tokenizer.cls_token_id or 1, 100, 101, 102, tokenizer.sep_token_id or 1, tokenizer.pad_token_id or 0]], dtype=torch.long)
    dummy_mask = torch.tensor([[1, 1, 1, 1, 1, 0]], dtype=torch.long)
    torch.onnx.export(
        wrapper,
        (dummy_ids, dummy_mask),
        str(fp32_path),
        opset_version=17,
        dynamo=False,
        do_constant_folding=True,
        input_names=["input_ids", "attention_mask"],
        output_names=["sentence_embedding"],
        dynamic_axes={
            "input_ids": {0: "batch_size", 1: "sequence_length"},
            "attention_mask": {0: "batch_size", 1: "sequence_length"},
            "sentence_embedding": {0: "batch_size"},
        },
    )

    quant_src = fp32_path
    used_preprocess = False
    try:
        from onnxruntime.quantization.shape_inference import quant_pre_process

        quant_pre_process(str(fp32_path), str(prep_path), skip_symbolic_shape=True)
        if prep_path.exists() and prep_path.stat().st_size > 0:
            quant_src = prep_path
            used_preprocess = True
    except Exception as exc:
        print(f"  quant_pre_process note: {exc}", flush=True)

    # Parity check FP32 PyTorch vs ONNX FP32
    sample_enc = tokenizer(sample_texts[:12], padding=True, truncation=True, max_length=512, return_tensors="pt")
    with torch.no_grad():
        pt_vec = wrapper(sample_enc["input_ids"], sample_enc["attention_mask"]).numpy()
    sess32 = ort.InferenceSession(str(fp32_path), providers=["CPUExecutionProvider"])
    ort32_vec = sess32.run(
        ["sentence_embedding"],
        {"input_ids": sample_enc["input_ids"].numpy().astype(np.int64), "attention_mask": sample_enc["attention_mask"].numpy().astype(np.int64)},
    )[0]
    fp32_max_abs = float(np.max(np.abs(pt_vec - ort32_vec)))

    # Batch-padding invariance check
    e1 = tokenizer([sample_texts[0]], padding=True, truncation=True, max_length=512, return_tensors="np")
    pad_to = max(e1["input_ids"].shape[1] + 64, 256)
    e2_ids = np.full((1, pad_to), tokenizer.pad_token_id or 0, dtype=np.int64)
    e2_mask = np.zeros((1, pad_to), dtype=np.int64)
    L0 = e1["input_ids"].shape[1]
    e2_ids[0, :L0] = e1["input_ids"][0]
    e2_mask[0, :L0] = e1["attention_mask"][0]
    v_a = sess32.run(["sentence_embedding"], {"input_ids": e1["input_ids"].astype(np.int64), "attention_mask": e1["attention_mask"].astype(np.int64)})[0]
    v_b = sess32.run(["sentence_embedding"], {"input_ids": e2_ids, "attention_mask": e2_mask})[0]
    pad_inv_diff = float(np.max(np.abs(v_a - v_b)))

    # Exclude zero-weight attention MatMul nodes so QUInt8 stays crisp & accurate
    onnx_graph = onnx.load(str(quant_src), load_external_data=False).graph
    init_names = {init.name for init in onnx_graph.initializer}
    exclude_nodes = [
        node.name
        for node in onnx_graph.node
        if node.name and node.op_type == "MatMul" and not any(inp in init_names for inp in node.input)
    ]

    int8_path = onnx_dir / "nusarag-mmbert-embed-v1-int8.onnx"
    quantize_dynamic(
        model_input=str(quant_src),
        model_output=str(int8_path),
        weight_type=QuantType.QUInt8,
        per_channel=True,
        reduce_range=True,
        nodes_to_exclude=exclude_nodes,
    )

    sess_int8 = ort.InferenceSession(str(int8_path), providers=["CPUExecutionProvider"])
    ort8_vec = sess_int8.run(
        ["sentence_embedding"],
        {"input_ids": sample_enc["input_ids"].numpy().astype(np.int64), "attention_mask": sample_enc["attention_mask"].numpy().astype(np.int64)},
    )[0]
    cos_fp32_int8 = float(np.mean(np.sum(ort32_vec * ort8_vec, axis=1) / (np.linalg.norm(ort32_vec, axis=1) * np.linalg.norm(ort8_vec, axis=1) + 1e-12)))

    # Latency benchmark on CPU (2 threads if available)
    t_start = time.time()
    for _ in range(30):
        sess_int8.run(["sentence_embedding"], {"input_ids": e1["input_ids"].astype(np.int64), "attention_mask": e1["attention_mask"].astype(np.int64)})
    cpu_ms = ((time.time() - t_start) / 30.0) * 1000.0

    shutil.rmtree(tmp_dir, ignore_errors=True)
    del wrapper, model, sess32
    gc.collect()

    return {
        "recipe": "QUInt8_per_channel_reduce_range_fp32_attn_matmuls",
        "quant_pre_process": used_preprocess,
        "excluded_fp32_attn_matmuls": len(exclude_nodes),
        "fp32_vs_pytorch_max_abs_diff": fp32_max_abs,
        "fp32_padding_invariance_max_diff": pad_inv_diff,
        "fp32_vs_quint8_cosine_sim": cos_fp32_int8,
        "int8_onnx_size_mb": round(int8_path.stat().st_size / (1024 * 1024), 2),
        "cpu_int8_ms_per_query": round(cpu_ms, 2),
        "onnx_rel_path": "onnx/nusarag-mmbert-embed-v1-int8.onnx",
    }


def save_sentence_transformer_bundle(model: nn.Module, tokenizer: Any, out_dir: Path) -> None:
    """Save standard SentenceTransformers format (Transformer -> 1_Pooling Mean -> 2_Normalize), 8K context."""
    out_dir.mkdir(parents=True, exist_ok=True)
    # Save base weights in clean FP16 safetensors
    model_fp16 = model.half().cpu().eval()
    if hasattr(model_fp16.config, "reference_compile"):
        model_fp16.config.reference_compile = False
    model_fp16.config.max_position_embeddings = 8192
    model_fp16.save_pretrained(str(out_dir), safe_serialization=True)
    tokenizer.save_pretrained(str(out_dir))

    (out_dir / "modules.json").write_text(
        json.dumps(
            [
                {"idx": 0, "name": "0", "path": "", "type": "sentence_transformers.models.Transformer"},
                {"idx": 1, "name": "1", "path": "1_Pooling", "type": "sentence_transformers.models.Pooling"},
                {"idx": 2, "name": "2", "path": "2_Normalize", "type": "sentence_transformers.models.Normalize"},
            ],
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )
    (out_dir / "1_Pooling").mkdir(exist_ok=True)
    (out_dir / "1_Pooling" / "config.json").write_text(
        json.dumps(
            {
                "word_embedding_dimension": 384,
                "pooling_mode_cls_token": False,
                "pooling_mode_mean_tokens": True,
                "pooling_mode_max_tokens": False,
                "pooling_mode_mean_sqrt_len_tokens": False,
                "pooling_mode_weightedmean_tokens": False,
                "pooling_mode_lasttoken": False,
                "include_prompt": True,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )
    (out_dir / "2_Normalize").mkdir(exist_ok=True)
    (out_dir / "sentence_bert_config.json").write_text(
        json.dumps({"max_seq_length": 8192, "do_lower_case": False}, indent=2) + "\n",
        encoding="utf-8",
    )
    (out_dir / "config_sentence_transformers.json").write_text(
        json.dumps(
            {
                "prompts": {"query": "query: ", "document": "passage: "},
                "default_prompt_name": None,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    set_seed(42)
    data_dir = Path("/content/data/nusarag_bench")
    work_dir = Path("/content/work")
    out_dir = Path("/content/out_mmbert_embed")
    work_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    sm_major = torch.cuda.get_device_capability(0)[0] if device.type == "cuda" else 0
    use_bf16 = device.type == "cuda" and sm_major >= 8 and torch.cuda.is_bf16_supported()
    compute_dtype = torch.bfloat16 if use_bf16 else torch.float16
    use_scaler = device.type == "cuda" and compute_dtype == torch.float16
    vram_gb = (torch.cuda.get_device_properties(0).total_memory / (1024**3)) if device.type == "cuda" else 0.0
    print(f"=== Running NusaRAG Phase 1 on {device} (SM={sm_major}.x, VRAM={vram_gb:.1f}GB, dtype={compute_dtype}) ===", flush=True)

    train_nusa = load_jsonl(data_dir / "train.jsonl")
    val_nusa = load_jsonl(data_dir / "validation.jsonl")
    test_slang = load_jsonl(data_dir / "test_asymmetric_slang.jsonl")
    test_regional = load_jsonl(data_dir / "test_regional_codemix.jsonl")
    test_long = load_jsonl(data_dir / "test_long_context_traps.jsonl")
    corpus_test = load_jsonl(data_dir / "corpus_test.jsonl")
    demo_kb = json.loads((data_dir / "demo_kb.json").read_text(encoding="utf-8"))

    tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_ID, use_fast=True)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token

    # =========================================================================
    # Step 1A: 60s Smoke Test (3 Matryoshka InfoNCE steps + Mini ONNX Roundtrip)
    # =========================================================================
    print("\n=== [Step 1A] 60s Smoke Test ===", flush=True)
    smoke_cfg = AutoConfig.from_pretrained(BASE_MODEL_ID)
    smoke_cfg.reference_compile = False
    smoke_model = AutoModel.from_pretrained(BASE_MODEL_ID, config=smoke_cfg).to(device)
    collate_fn = make_triplet_collator(tokenizer.pad_token_id)
    smoke_ds = TripletDataset(train_nusa[:12], tokenizer, max_length=512)
    smoke_loader = DataLoader(smoke_ds, batch_size=4, shuffle=False, collate_fn=collate_fn)
    opt_s = torch.optim.AdamW(smoke_model.parameters(), lr=2e-5)
    scaler_s = torch.amp.GradScaler("cuda", enabled=use_scaler)
    smoke_model.train()
    for st, batch in enumerate(smoke_loader):
        opt_s.zero_grad(set_to_none=True)
        with torch.amp.autocast("cuda", dtype=compute_dtype, enabled=(device.type == "cuda")):
            qe = mean_pool_norm(smoke_model(input_ids=batch["q_ids"].to(device), attention_mask=batch["q_mask"].to(device)).last_hidden_state, batch["q_mask"].to(device))
            pe = mean_pool_norm(smoke_model(input_ids=batch["p_ids"].to(device), attention_mask=batch["p_mask"].to(device)).last_hidden_state, batch["p_mask"].to(device))
            ne = mean_pool_norm(smoke_model(input_ids=batch["n_ids"].to(device), attention_mask=batch["n_mask"].to(device)).last_hidden_state, batch["n_mask"].to(device))
            loss = matryoshka_infonce_loss(qe, pe, ne, batch["pos_ids"])
        assert torch.isfinite(loss), f"Non-finite smoke loss: {loss}"
        if use_scaler:
            scaler_s.scale(loss).backward()
            scaler_s.step(opt_s)
            scaler_s.update()
        else:
            loss.backward()
            opt_s.step()
        print(f"  smoke step {st+1}/3 loss={loss.item():.4f}", flush=True)

    # Save & quick ONNX parity smoke check
    tmp_smoke_dir = Path("/content/work/smoke_st")
    save_sentence_transformer_bundle(smoke_model, tokenizer, tmp_smoke_dir)
    smoke_audit = export_and_quantize_onnx(
        tmp_smoke_dir,
        tmp_smoke_dir / "onnx",
        tokenizer,
        [f"query: {r['query']}" for r in train_nusa[:12]],
    )
    print("  [Smoke ONNX Parity]", json.dumps(smoke_audit, indent=2), flush=True)
    assert smoke_audit["fp32_vs_pytorch_max_abs_diff"] < 1e-3, f"Smoke FP32 parity failed: {smoke_audit}"
    assert smoke_audit["fp32_padding_invariance_max_diff"] < 1e-5, f"Smoke padding diff: {smoke_audit}"
    assert smoke_audit["fp32_vs_quint8_cosine_sim"] >= 0.96, f"Smoke QUInt8 cos low: {smoke_audit}"
    del smoke_model, opt_s
    shutil.rmtree(tmp_smoke_dir, ignore_errors=True)
    if device.type == "cuda":
        torch.cuda.empty_cache()

    # =========================================================================
    # Step 1B: External TyDiQA-ID & Full Suite Corpora Preparation
    # =========================================================================
    print("\n=== [Step 1B] Preparing TyDiQA-ID (Zero-Leakage) & Evaluation Corpora ===", flush=True)
    tydi_train, tydi_val_bundle = prepare_tydiqa_indonesian(work_dir)

    # Validation corpus = all unique positive + hard negative docs in val_nusa
    val_doc_map: dict[str, str] = {}
    for r in val_nusa:
        val_doc_map.setdefault(str(r["pos_id"]), str(r["pos_text"]))
        val_doc_map.setdefault(str(r["hard_neg_id"]), str(r["hard_neg_text"]))
    val_corpus_ids = list(val_doc_map.keys())
    val_corpus_texts = [val_doc_map[did] for did in val_corpus_ids]
    val_id2idx = {did: i for i, did in enumerate(val_corpus_ids)}
    val_gold_indices = [val_id2idx[str(r["pos_id"])] for r in val_nusa]
    val_queries_raw = [str(r["query"]) for r in val_nusa]

    # Unified test corpus (200 docs)
    test_corpus_ids = [str(d["doc_id"]) for d in corpus_test]
    test_corpus_texts = [str(d["text"]) for d in corpus_test]
    test_id2idx = {did: i for i, did in enumerate(test_corpus_ids)}

    # TyDiQA-ID validation corpus
    tydi_corpus_ids = [str(d["doc_id"]) for d in tydi_val_bundle["corpus"]]
    tydi_corpus_texts = [str(d["text"]) for d in tydi_val_bundle["corpus"]]
    tydi_id2idx = {did: i for i, did in enumerate(tydi_corpus_ids)}
    tydi_queries_raw = [str(r["query"]) for r in tydi_val_bundle["queries"]]
    tydi_gold_indices = [tydi_id2idx[str(r["pos_id"])] for r in tydi_val_bundle["queries"]]

    # =========================================================================
    # Step 1C: Evaluate Baselines First (BM25Okapi, Untuned mmBERT-small, all-indo-e5-small-v4)
    # =========================================================================
    print("\n=== [Step 1C] Evaluating Baselines Across All 4 Test Suites ===", flush=True)
    suites = {
        "test_asymmetric_slang": {
            "queries": [str(r["query"]) for r in test_slang],
            "gold": [test_id2idx[str(r["pos_id"])] for r in test_slang],
            "corpus_texts": test_corpus_texts,
            "corpus_ids": test_corpus_ids,
        },
        "test_regional_codemix": {
            "queries": [str(r["query"]) for r in test_regional],
            "gold": [test_id2idx[str(r["pos_id"])] for r in test_regional],
            "corpus_texts": test_corpus_texts,
            "corpus_ids": test_corpus_ids,
        },
        "test_long_context_traps": {
            "queries": [str(r["query"]) for r in test_long],
            "gold": [test_id2idx[str(r["pos_id"])] for r in test_long],
            "corpus_texts": test_corpus_texts,
            "corpus_ids": test_corpus_ids,
        },
        "tydiqa_id_validation": {
            "queries": tydi_queries_raw,
            "gold": tydi_gold_indices,
            "corpus_texts": tydi_corpus_texts,
            "corpus_ids": tydi_corpus_ids,
        },
    }

    bm25_results = {
        sname: eval_bm25_suite(s["queries"], s["corpus_texts"], s["gold"], s["corpus_ids"])
        for sname, s in suites.items()
    }
    print("[Baseline BM25]", json.dumps(bm25_results, indent=2), flush=True)

    # Untuned jhu-clsp/mmBERT-small baseline
    untuned_cfg = AutoConfig.from_pretrained(BASE_MODEL_ID)
    untuned_cfg.reference_compile = False
    untuned_model = AutoModel.from_pretrained(BASE_MODEL_ID, config=untuned_cfg, torch_dtype=compute_dtype).to(device).eval()
    unt_d_test = encode_pytorch_texts(untuned_model, tokenizer, [f"passage: {t}" for t in test_corpus_texts], device, max_length=1536, batch_size=16, compute_dtype=compute_dtype)
    unt_d_tydi = encode_pytorch_texts(untuned_model, tokenizer, [f"passage: {t}" for t in tydi_corpus_texts], device, max_length=1536, batch_size=24, compute_dtype=compute_dtype)
    untuned_results = {}
    for sname, s in suites.items():
        qv = encode_pytorch_texts(untuned_model, tokenizer, [f"query: {q}" for q in s["queries"]], device, max_length=256, batch_size=32, compute_dtype=compute_dtype)
        dv = unt_d_tydi if sname == "tydiqa_id_validation" else unt_d_test
        untuned_results[sname] = eval_mrl_dims(qv, dv, s["gold"], s["corpus_ids"], dims=[384])["d384"]
    del untuned_model, unt_d_test, unt_d_tydi
    if device.type == "cuda":
        torch.cuda.empty_cache()
    print("[Baseline Untuned mmBERT-small]", json.dumps(untuned_results, indent=2), flush=True)

    # Fair check on LazarusNLP/all-indo-e5-small-v4: test prefixed vs unprefixed on validation.jsonl first
    e5_st = SentenceTransformer(INDO_E5_BASELINE_ID, device=str(device))
    e5_val_raw_q = e5_st.encode(val_queries_raw, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False)
    e5_val_raw_d = e5_st.encode(val_corpus_texts, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False)
    e5_raw_score = compute_retrieval_metrics(e5_val_raw_q @ e5_val_raw_d.T, val_gold_indices, val_corpus_ids)["ndcg@10"]

    e5_val_pfx_q = e5_st.encode([f"query: {q}" for q in val_queries_raw], normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False)
    e5_val_pfx_d = e5_st.encode([f"passage: {t}" for t in val_corpus_texts], normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False)
    e5_pfx_score = compute_retrieval_metrics(e5_val_pfx_q @ e5_val_pfx_d.T, val_gold_indices, val_corpus_ids)["ndcg@10"]

    use_e5_prefix = e5_pfx_score > e5_raw_score
    print(f"[all-indo-e5-small-v4 Val Probe] raw_ndcg@10={e5_raw_score} prefixed_ndcg@10={e5_pfx_score} -> using prefix={use_e5_prefix}", flush=True)

    fmt_e5_q = (lambda arr: [f"query: {x}" for x in arr]) if use_e5_prefix else (lambda arr: arr)
    fmt_e5_d = (lambda arr: [f"passage: {x}" for x in arr]) if use_e5_prefix else (lambda arr: arr)
    e5_d_test = e5_st.encode(fmt_e5_d(test_corpus_texts), normalize_embeddings=True, batch_size=32, convert_to_numpy=True, show_progress_bar=False)
    e5_d_tydi = e5_st.encode(fmt_e5_d(tydi_corpus_texts), normalize_embeddings=True, batch_size=32, convert_to_numpy=True, show_progress_bar=False)
    e5_results = {}
    for sname, s in suites.items():
        qv = e5_st.encode(fmt_e5_q(s["queries"]), normalize_embeddings=True, batch_size=64, convert_to_numpy=True, show_progress_bar=False)
        dv = e5_d_tydi if sname == "tydiqa_id_validation" else e5_d_test
        m = compute_retrieval_metrics(qv @ dv.T, s["gold"], s["corpus_ids"])
        m.pop("_top20", None)
        e5_results[sname] = m
    del e5_st, e5_d_test, e5_d_tydi
    gc.collect()
    if device.type == "cuda":
        torch.cuda.empty_cache()
    print("[Baseline LazarusNLP/all-indo-e5-small-v4]", json.dumps(e5_results, indent=2), flush=True)

    # =========================================================================
    # Step 1D: Full Matryoshka InfoNCE + Hard-Negative Training (3 Epochs)
    # =========================================================================
    print("\n=== [Step 1D] Fine-Tuning NusaRAG-mmBERT-Embed (3 epochs, MRL 384/256/128/64) ===", flush=True)
    combined_train_rows = list(train_nusa) + list(tydi_train)
    train_ds = TripletDataset(combined_train_rows, tokenizer, max_length=1280)
    print(f"[Train Dataset] nusa_rows={len(train_nusa)} tydi_rows={len(tydi_train)} total={len(train_ds)}", flush=True)

    tr_cfg = AutoConfig.from_pretrained(BASE_MODEL_ID)
    tr_cfg.reference_compile = False
    model = AutoModel.from_pretrained(BASE_MODEL_ID, config=tr_cfg).to(device)
    if vram_gb < 20.0 and hasattr(model, "gradient_checkpointing_enable"):
        model.gradient_checkpointing_enable()
        batch_size = 8
        grad_accum = 4
    else:
        batch_size = 16
        grad_accum = 2
    epochs = 3
    print(f"[Train Policy] batch_size={batch_size}, grad_accum={grad_accum} (eff=32), epochs={epochs}", flush=True)

    steps_per_epoch = (len(train_ds) + batch_size - 1) // batch_size
    total_opt_steps = max(1, (steps_per_epoch // grad_accum) * epochs)
    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-5, weight_decay=0.01)
    scheduler = get_cosine_schedule_with_warmup(optimizer, num_warmup_steps=max(10, int(0.08 * total_opt_steps)), num_training_steps=total_opt_steps)
    scaler = torch.amp.GradScaler("cuda", enabled=use_scaler)

    best_val_score = -1.0
    best_val_summary: dict[str, Any] = {}
    t0 = time.time()

    for epoch in range(1, epochs + 1):
        loader = build_bucketed_loader(train_ds, batch_size, collate_fn, seed=42 + epoch)
        model.train()
        running_loss = 0.0
        steps_ep = 0
        optimizer.zero_grad(set_to_none=True)

        for step, batch in enumerate(loader, start=1):
            with torch.amp.autocast("cuda", dtype=compute_dtype, enabled=(device.type == "cuda")):
                qe = mean_pool_norm(model(input_ids=batch["q_ids"].to(device), attention_mask=batch["q_mask"].to(device)).last_hidden_state, batch["q_mask"].to(device))
                pe = mean_pool_norm(model(input_ids=batch["p_ids"].to(device), attention_mask=batch["p_mask"].to(device)).last_hidden_state, batch["p_mask"].to(device))
                ne = mean_pool_norm(model(input_ids=batch["n_ids"].to(device), attention_mask=batch["n_mask"].to(device)).last_hidden_state, batch["n_mask"].to(device))
                loss = matryoshka_infonce_loss(qe, pe, ne, batch["pos_ids"]) / grad_accum
            if use_scaler:
                scaler.scale(loss).backward()
            else:
                loss.backward()
            running_loss += float(loss.item() * grad_accum)
            steps_ep += 1

            if step % grad_accum == 0 or step == len(loader):
                if use_scaler:
                    scaler.unscale_(optimizer)
                    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                    scaler.step(optimizer)
                    scaler.update()
                else:
                    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                    optimizer.step()
                scheduler.step()
                optimizer.zero_grad(set_to_none=True)

            if step % 150 == 0 or step == len(loader):
                print(
                    f"  [NusaRAG-mmBERT] epoch {epoch}/{epochs} step {step}/{len(loader)} "
                    f"avg_loss={running_loss/steps_ep:.4f} elapsed={time.time()-t0:.1f}s",
                    flush=True,
                )

        # Validation evaluation
        val_qv = encode_pytorch_texts(model, tokenizer, [f"query: {q}" for q in val_queries_raw], device, max_length=256, batch_size=32, compute_dtype=compute_dtype)
        val_dv = encode_pytorch_texts(model, tokenizer, [f"passage: {t}" for t in val_corpus_texts], device, max_length=1536, batch_size=16, compute_dtype=compute_dtype)
        val_m = eval_mrl_dims(val_qv, val_dv, val_gold_indices, val_corpus_ids)
        score = 0.7 * val_m["d384"]["ndcg@10"] + 0.3 * val_m["d128"]["ndcg@10"]
        print(f"  [Validation Epoch {epoch}] d384_nDCG@10={val_m['d384']['ndcg@10']} d128_nDCG@10={val_m['d128']['ndcg@10']} score={score:.4f}", flush=True)
        if score > best_val_score:
            best_val_score = score
            best_val_summary = val_m
            # Save best checkpoint on a clone to keep training model dtype clean
            model_copy = AutoModel.from_config(tr_cfg)
            model_copy.load_state_dict({k: v.detach().cpu() for k, v in model.state_dict().items()})
            save_sentence_transformer_bundle(model_copy, tokenizer, out_dir)
            del model_copy

    train_seconds = round(time.time() - t0, 1)
    del model, optimizer, scheduler
    gc.collect()
    if device.type == "cuda":
        torch.cuda.empty_cache()

    # =========================================================================
    # Step 1E: SentenceTransformers Roundtrip + ONNX Export + Full Evaluations
    # =========================================================================
    print("\n=== [Step 1E] SentenceTransformers Verification & Per-Channel QUInt8 ONNX Export ===", flush=True)
    # Test standard SentenceTransformer loading + truncate_dim support
    st_check = SentenceTransformer(str(out_dir), device=str(device), truncate_dim=128)
    probe_vec = st_check.encode(["Cek bpjs igd", "Cek saldo"], prompt_name="query", normalize_embeddings=True, convert_to_numpy=True)
    assert probe_vec.shape == (2, 128), f"Unexpected ST shape: {probe_vec.shape}"
    st_full = SentenceTransformer(str(out_dir), device=str(device))

    st_d_test = st_full.encode([f"passage: {t}" for t in test_corpus_texts], batch_size=16, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False)
    st_d_tydi = st_full.encode([f"passage: {t}" for t in tydi_corpus_texts], batch_size=24, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False)
    pt_results = {}
    for sname, s in suites.items():
        qv = st_full.encode([f"query: {q}" for q in s["queries"]], batch_size=32, normalize_embeddings=True, convert_to_numpy=True, show_progress_bar=False)
        dv = st_d_tydi if sname == "tydiqa_id_validation" else st_d_test
        pt_results[sname] = eval_mrl_dims(qv, dv, s["gold"], s["corpus_ids"])
    del st_check, st_full, st_d_test, st_d_tydi
    gc.collect()
    if device.type == "cuda":
        torch.cuda.empty_cache()
    print("[NusaRAG-mmBERT PyTorch FP16 MRL Eval]", json.dumps(pt_results, indent=2), flush=True)

    # Export QUInt8 ONNX
    onnx_audit = export_and_quantize_onnx(
        out_dir,
        out_dir / "onnx",
        tokenizer,
        [f"query: {r['query']}" for r in test_slang[:12]],
    )
    print("[ONNX Parity & Quantization Audit]", json.dumps(onnx_audit, indent=2), flush=True)

    # Evaluate QUInt8 ONNX across all 4 suites + build demo_kb_index.json + Stage-1 Top-20 Pools
    sess_int8 = ort.InferenceSession(str(out_dir / "onnx" / "nusarag-mmbert-embed-v1-int8.onnx"), providers=["CPUExecutionProvider"])
    onnx_d_test = encode_onnx_texts(sess_int8, tokenizer, [f"passage: {t}" for t in test_corpus_texts], max_length=1536, batch_size=8, log_tag="test_corpus")
    onnx_d_tydi = encode_onnx_texts(sess_int8, tokenizer, [f"passage: {t}" for t in tydi_corpus_texts], max_length=1536, batch_size=16, log_tag="tydi_corpus")

    onnx_results = {}
    top20_pools: dict[str, Any] = {}
    for sname, s in suites.items():
        qv = encode_onnx_texts(sess_int8, tokenizer, [f"query: {q}" for q in s["queries"]], max_length=256, batch_size=24, log_tag=sname)
        dv = onnx_d_tydi if sname == "tydiqa_id_validation" else onnx_d_test
        onnx_results[sname] = eval_mrl_dims(qv, dv, s["gold"], s["corpus_ids"])

        # Export exact Stage-1 Top-20 candidates (from 384d QUInt8 ONNX) for Phase 2 Reranker
        sims = qv @ dv.T
        m384 = compute_retrieval_metrics(sims, s["gold"], s["corpus_ids"])
        suite_rows = tydi_val_bundle["queries"] if sname == "tydiqa_id_validation" else {"test_asymmetric_slang": test_slang, "test_regional_codemix": test_regional, "test_long_context_traps": test_long}[sname]
        suite_pool = []
        for idx, top_list in enumerate(m384["_top20"]):
            row_meta = suite_rows[idx]
            cands = []
            for doc_idx, sc in top_list:
                c_doc_id = s["corpus_ids"][doc_idx]
                c_text = s["corpus_texts"][doc_idx]
                cands.append({"doc_id": c_doc_id, "text": c_text, "stage1_score": round(sc, 5)})
            suite_pool.append({
                "id": str(row_meta["id"]),
                "query": s["queries"][idx],
                "gold_doc_id": s["corpus_ids"][s["gold"][idx]],
                "candidates": cands,
            })
        top20_pools[sname] = suite_pool

    (work_dir / "stage1_top20_pools.json").write_text(json.dumps(top20_pools, ensure_ascii=False), encoding="utf-8")
    print("[NusaRAG-mmBERT QUInt8 ONNX MRL Eval]", json.dumps(onnx_results, indent=2), flush=True)

    # Pre-encode Browser Playground 120-document KB using exact QUInt8 ONNX weights
    kb_vecs = encode_onnx_texts(sess_int8, tokenizer, [f"passage: {d['text']}" for d in demo_kb], max_length=1536, batch_size=16)
    kb_index = [
        {
            "doc_id": d["doc_id"],
            "domain": d["domain"],
            "title": d["title"],
            "text": d["text"],
            "is_long_context": d["is_long_context"],
            "word_count": d["word_count"],
            "vec_384": [round(float(x), 5) for x in kb_vecs[i].tolist()],
        }
        for i, d in enumerate(demo_kb)
    ]
    (out_dir / "demo_kb_index.json").write_text(json.dumps(kb_index, ensure_ascii=False), encoding="utf-8")

    # Save eval_metrics.json and checksums
    eval_summary = {
        "model_id": "ridloabelian/nusarag-mmbert-embed-onnx",
        "base_model": BASE_MODEL_ID,
        "training": {
            "method": "Matryoshka InfoNCE (dims=[384,256,128,64], scale=20.0) + BM25/Same-Cluster Hard Negatives",
            "nusa_train_rows": len(train_nusa),
            "tydiqa_id_train_rows": len(tydi_train),
            "epochs": epochs,
            "train_seconds": train_seconds,
            "best_val_score": round(best_val_score, 4),
            "best_val_metrics": best_val_summary,
        },
        "onnx_parity_audit": onnx_audit,
        "baselines": {
            "bm25_okapi": bm25_results,
            "untuned_mmbert_small": untuned_results,
            "all_indo_e5_small_v4": {
                "model_id": INDO_E5_BASELINE_ID,
                "max_seq_length": 128,
                "prefix_used": use_e5_prefix,
                "results": e5_results,
            },
        },
        "nusarag_mmbert_pytorch_fp16": pt_results,
        "nusarag_mmbert_int8_onnx": onnx_results,
    }
    (out_dir / "eval_metrics.json").write_text(json.dumps(eval_summary, indent=2) + "\n", encoding="utf-8")

    checksums = []
    for p in sorted(out_dir.rglob("*")):
        if p.is_file() and p.name != "checksums.sha256":
            rel = p.relative_to(out_dir).as_posix()
            checksums.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}")
    (out_dir / "checksums.sha256").write_text("\n".join(checksums) + "\n", encoding="utf-8")
    print("\n=== Phase 1 COMPLETE ===", flush=True)


if __name__ == "__main__":
    main()
