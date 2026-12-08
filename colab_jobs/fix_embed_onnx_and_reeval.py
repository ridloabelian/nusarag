#!/usr/bin/env python3
"""Zero-retrain selective QUInt8 ONNX quantization search & 4-suite re-evaluation.

Searches 5 dynamic QUInt8 recipes on the already-trained /content/out_mmbert_embed
FP16 SentenceTransformer checkpoint against a 24-item mixed probe (8 slang queries,
8 short passages, 8 long-context >=700-word passages up to max_length=1536), picks
the smallest ONNX achieving min_cos >= 0.975 (else highest min_cos), re-runs all
4 evaluation suites, and regenerates stage1_top20_pools.json + demo_kb_index.json.
"""

from __future__ import annotations

import json
import math
import os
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

import numpy as np
import onnx
import onnxruntime as ort
import torch
import torch._dynamo
import torch.nn as nn
import torch.nn.functional as F
from onnxruntime.quantization import QuantType, quantize_dynamic
from transformers import AutoConfig, AutoModel, AutoTokenizer

torch._dynamo.config.disable = True

MRL_DIMS = [384, 256, 128, 64]
MODEL_DIR = Path("/content/out_mmbert_embed")
DATA_DIR = Path("/content/data/nusarag_bench")
WORK_DIR = Path("/content/work")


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


def make_cpu_session(onnx_path: Path) -> ort.InferenceSession:
    opts = ort.SessionOptions()
    opts.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
    return ort.InferenceSession(str(onnx_path), opts, providers=["CPUExecutionProvider"])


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
    t0 = time.time()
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
            print(f"    [ONNX {log_tag}] encoded {done_n}/{len(order)} ({time.time() - t0:.1f}s)", flush=True)
    return np.stack([v for v in vecs if v is not None], axis=0)


def compute_retrieval_metrics(scores_matrix: np.ndarray, gold_doc_indices: list[int]) -> dict[str, Any]:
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
        top20_lists.append([(int(idx), float(row[idx])) for idx in sorted_idx])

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
    dims: list[int] = MRL_DIMS,
) -> tuple[dict[str, dict[str, Any]], list[list[tuple[int, float]]]]:
    res: dict[str, dict[str, Any]] = {}
    top20_d384: list[list[tuple[int, float]]] = []
    for d in dims:
        qd = q_vecs_384[:, :d].copy()
        dd = d_vecs_384[:, :d].copy()
        qd /= np.maximum(np.linalg.norm(qd, axis=1, keepdims=True), 1e-12)
        dd /= np.maximum(np.linalg.norm(dd, axis=1, keepdims=True), 1e-12)
        m = compute_retrieval_metrics(qd @ dd.T, gold_indices)
        top20 = m.pop("_top20")
        if d == 384:
            top20_d384 = top20
        res[f"d{d}"] = m
    return res, top20_d384


def extract_layer_index(node_name: str) -> int | None:
    m = re.search(r"(?:^|[./])layers[./](\d+)(?:[./]|$)", node_name)
    return int(m.group(1)) if m else None


def classify_quant_nodes(onnx_path: Path, num_layers: int) -> dict[str, list[str]]:
    model_proto = onnx.load(str(onnx_path), load_external_data=False)
    init_names = {init.name for init in model_proto.graph.initializer}

    dyn_attn_matmuls: list[str] = []
    mlp_wo_nodes: list[str] = []
    mlp_all_nodes: list[str] = []
    top4_nodes: list[str] = []
    top6_nodes: list[str] = []

    top4_cutoff = max(0, num_layers - 4)
    top6_cutoff = max(0, num_layers - 6)

    for node in model_proto.graph.node:
        if node.op_type not in {"MatMul", "Gemm"} or not node.name:
            continue
        lname = node.name.lower()
        has_weight_init = any(inp in init_names for inp in node.input)

        # Activation x activation attention matmuls have no initializer inputs.
        if node.op_type == "MatMul" and not has_weight_init:
            dyn_attn_matmuls.append(node.name)

        if "/mlp/" in lname or ".mlp." in lname or "_mlp_" in lname:
            mlp_all_nodes.append(node.name)
            if "/wo/" in lname or ".wo." in lname or lname.endswith("/wo") or "/wo_" in lname:
                mlp_wo_nodes.append(node.name)

        layer_idx = extract_layer_index(node.name)
        if layer_idx is not None:
            if layer_idx >= top4_cutoff:
                top4_nodes.append(node.name)
            if layer_idx >= top6_cutoff:
                top6_nodes.append(node.name)

    return {
        "dyn_attn_matmuls": sorted(set(dyn_attn_matmuls)),
        "mlp_wo_nodes": sorted(set(mlp_wo_nodes)),
        "mlp_all_nodes": sorted(set(mlp_all_nodes)),
        "top4_nodes": sorted(set(top4_nodes)),
        "top6_nodes": sorted(set(top6_nodes)),
    }


def build_mixed_probe(
    test_slang: list[dict[str, Any]],
    corpus_test: list[dict[str, Any]],
) -> tuple[list[str], list[int]]:
    """Build deterministic 24-item mixed probe: 8 slang queries + 8 short docs + 8 long docs."""
    slang_q = [f"query: {r['query']}" for r in test_slang[:8]]
    short_d = [
        f"passage: {d['text']}"
        for d in corpus_test
        if len(str(d["text"]).split()) < 250
    ][:8]
    long_d = [
        f"passage: {d['text']}"
        for d in corpus_test
        if len(str(d["text"]).split()) >= 700
    ][:8]
    assert len(slang_q) == 8 and len(short_d) == 8 and len(long_d) == 8, (
        f"Unexpected probe counts: slang={len(slang_q)}, short={len(short_d)}, long={len(long_d)}"
    )
    texts = slang_q + short_d + long_d
    # Segment labels: 0=slang_q, 1=short_d, 2=long_d
    groups = [0] * 8 + [1] * 8 + [2] * 8
    return texts, groups


def verify_fp32_parity(
    pt_wrapper: EmbedExportWrapper,
    fp32_sess: ort.InferenceSession,
    tokenizer: Any,
    probe_texts: list[str],
) -> tuple[float, float, np.ndarray]:
    fp32_vecs = encode_onnx_texts(fp32_sess, tokenizer, probe_texts, max_length=1536, batch_size=4, log_tag="FP32-probe")

    pt_vecs_list: list[np.ndarray] = []
    with torch.no_grad():
        for start in range(0, len(probe_texts), 4):
            enc = tokenizer(
                probe_texts[start : start + 4],
                padding=True,
                truncation=True,
                max_length=1536,
                return_tensors="pt",
            )
            emb = pt_wrapper(enc["input_ids"], enc["attention_mask"]).numpy().astype(np.float32)
            pt_vecs_list.append(emb)
    pt_vecs = np.concatenate(pt_vecs_list, axis=0)
    pt_vs_fp32_diff = float(np.max(np.abs(pt_vecs - fp32_vecs)))

    # Padding invariance check on sample queries
    pad_sample = probe_texts[:4]
    enc_tight = tokenizer(pad_sample, padding=True, truncation=True, max_length=256, return_tensors="np")
    enc_wide = tokenizer(pad_sample, padding="max_length", truncation=True, max_length=320, return_tensors="np")
    out_tight = fp32_sess.run(
        ["sentence_embedding"],
        {"input_ids": enc_tight["input_ids"].astype(np.int64), "attention_mask": enc_tight["attention_mask"].astype(np.int64)},
    )[0]
    out_wide = fp32_sess.run(
        ["sentence_embedding"],
        {"input_ids": enc_wide["input_ids"].astype(np.int64), "attention_mask": enc_wide["attention_mask"].astype(np.int64)},
    )[0]
    pad_diff = float(np.max(np.abs(out_tight - out_wide)))
    return pt_vs_fp32_diff, pad_diff, fp32_vecs


def benchmark_latency_ms(sess: ort.InferenceSession, tokenizer: Any, sample_query: str) -> float:
    enc = tokenizer([f"query: {sample_query}"], padding=True, truncation=True, max_length=256, return_tensors="np")
    feeds = {
        "input_ids": enc["input_ids"].astype(np.int64),
        "attention_mask": enc["attention_mask"].astype(np.int64),
    }
    for _ in range(5):
        sess.run(["sentence_embedding"], feeds)
    t0 = time.perf_counter()
    iters = 30
    for _ in range(iters):
        sess.run(["sentence_embedding"], feeds)
    return round(((time.perf_counter() - t0) / iters) * 1000.0, 2)


def main() -> int:
    import inspect

    assert MODEL_DIR.exists(), f"Missing {MODEL_DIR}"
    corpus_test = load_jsonl(DATA_DIR / "corpus_test.jsonl")
    test_slang = load_jsonl(DATA_DIR / "test_asymmetric_slang.jsonl")
    test_regional = load_jsonl(DATA_DIR / "test_regional_codemix.jsonl")
    test_long = load_jsonl(DATA_DIR / "test_long_context_traps.jsonl")
    demo_kb = json.loads((DATA_DIR / "demo_kb.json").read_text(encoding="utf-8"))
    tydi_val_bundle = json.loads((WORK_DIR / "tydiqa_val_eval.json").read_text(encoding="utf-8"))

    tokenizer = AutoTokenizer.from_pretrained(str(MODEL_DIR))
    cfg = AutoConfig.from_pretrained(str(MODEL_DIR))
    cfg.reference_compile = False
    cfg._attn_implementation = "eager"
    num_layers = int(getattr(cfg, "num_hidden_layers", 22))

    print(f"=== Loading PyTorch checkpoint from {MODEL_DIR} (layers={num_layers}) ===", flush=True)
    pt_model = AutoModel.from_pretrained(str(MODEL_DIR), config=cfg, torch_dtype=torch.float32).cpu().eval()
    pt_model.config.reference_compile = False
    pt_model.config._attn_implementation = "eager"
    wrapper = EmbedExportWrapper(pt_model).eval()

    tmp_dir = Path(tempfile.mkdtemp(prefix="nusarag_fix_onnx_"))
    try:
        fp32_path = tmp_dir / "fp32.onnx"
        prep_path = tmp_dir / "prep.onnx"

        cls_id = int(tokenizer.cls_token_id if tokenizer.cls_token_id is not None else 1)
        sep_id = int(tokenizer.sep_token_id if tokenizer.sep_token_id is not None else 1)
        pad_id = int(tokenizer.pad_token_id if tokenizer.pad_token_id is not None else 0)
        dummy_ids = torch.tensor([[cls_id, 100, 101, 102, sep_id, pad_id]], dtype=torch.long)
        dummy_mask = torch.tensor([[1, 1, 1, 1, 1, 0]], dtype=torch.long)

        print("=== Exporting eager FP32 ONNX (opset 17) ===", flush=True)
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
            print(f"[warn] quant_pre_process skipped ({exc}); using raw fp32.onnx", flush=True)

        probe_texts, probe_groups = build_mixed_probe(test_slang, corpus_test)
        fp32_sess = make_cpu_session(fp32_path)
        pt_vs_fp32_diff, pad_diff, fp32_probe_vecs = verify_fp32_parity(wrapper, fp32_sess, tokenizer, probe_texts)
        del fp32_sess, wrapper, pt_model
        print(
            f"[FP32 ONNX Parity] max_abs_diff={pt_vs_fp32_diff:.2e}, padding_diff={pad_diff:.2e}, pre_process={used_preprocess}",
            flush=True,
        )
        assert pt_vs_fp32_diff < 1e-4, f"FP32 parity drift too large: {pt_vs_fp32_diff}"
        assert pad_diff < 1e-5, f"Padding invariance drift too large: {pad_diff}"

        node_groups = classify_quant_nodes(quant_src, num_layers=num_layers)
        print(
            "[Graph Node Classification]",
            json.dumps({k: len(v) for k, v in node_groups.items()}, indent=2),
            flush=True,
        )
        print("  sample mlp_wo_nodes:", node_groups["mlp_wo_nodes"][:4], flush=True)
        print("  sample top4_nodes:", node_groups["top4_nodes"][:4], flush=True)

        dyn_attn = node_groups["dyn_attn_matmuls"]
        mlp_wo = node_groups["mlp_wo_nodes"]
        mlp_all = node_groups["mlp_all_nodes"]
        top4 = node_groups["top4_nodes"]
        top6 = node_groups["top6_nodes"]

        candidates: list[dict[str, Any]] = [
            {
                "name": "C1_no_reduce_fp32_attn",
                "op_types": ["MatMul", "Gemm", "Gather"],
                "exclude": dyn_attn,
            },
            {
                "name": "C2_no_reduce_fp32_attn_mlp_wo",
                "op_types": ["MatMul", "Gemm", "Gather"],
                "exclude": sorted(set(dyn_attn + mlp_wo)),
            },
            {
                "name": "C3_no_reduce_fp32_attn_mlp_wo_top4",
                "op_types": ["MatMul", "Gemm", "Gather"],
                "exclude": sorted(set(dyn_attn + mlp_wo + top4)),
            },
            {
                "name": "C4_no_reduce_fp32_attn_mlp_top6",
                "op_types": ["MatMul", "Gemm", "Gather"],
                "exclude": sorted(set(dyn_attn + mlp_all + top6)),
            },
            {
                "name": "C5_gather_only_int8",
                "op_types": ["Gather"],
                "exclude": [],
            },
        ]

        supports_reduce = "reduce_range" in inspect.signature(quantize_dynamic).parameters
        trials: list[dict[str, Any]] = []
        cand_paths: dict[str, Path] = {}

        print("\n=== Benchmarking 5 Selective QUInt8 Candidates on 24-Item Mixed Probe ===", flush=True)
        for cand in candidates:
            cname = cand["name"]
            out_cand = tmp_dir / f"{cname}.onnx"
            q_kwargs: dict[str, Any] = {
                "model_input": str(quant_src),
                "model_output": str(out_cand),
                "weight_type": QuantType.QUInt8,
                "per_channel": True,
                "op_types_to_quantize": cand["op_types"],
                "nodes_to_exclude": cand["exclude"],
                "extra_options": {"MatMulConstBOnly": True},
            }
            if supports_reduce:
                q_kwargs["reduce_range"] = False
            quantize_dynamic(**q_kwargs)

            size_mb = round(out_cand.stat().st_size / (1024 * 1024), 2)
            sess = make_cpu_session(out_cand)
            q_vecs = encode_onnx_texts(sess, tokenizer, probe_texts, max_length=1536, batch_size=4)
            del sess

            cos_per_item = np.sum(fp32_probe_vecs * q_vecs, axis=1).astype(np.float64)
            groups_arr = np.array(probe_groups)
            slang_cos = cos_per_item[groups_arr == 0]
            short_cos = cos_per_item[groups_arr == 1]
            long_cos = cos_per_item[groups_arr == 2]

            trial_rec = {
                "name": cname,
                "size_mb": size_mb,
                "excluded_node_count": len(cand["exclude"]),
                "op_types_to_quantize": cand["op_types"],
                "reduce_range": False,
                "mean_cos": round(float(np.mean(cos_per_item)), 6),
                "min_cos": round(float(np.min(cos_per_item)), 6),
                "mean_cos_slang_q": round(float(np.mean(slang_cos)), 6),
                "min_cos_slang_q": round(float(np.min(slang_cos)), 6),
                "mean_cos_short_d": round(float(np.mean(short_cos)), 6),
                "min_cos_short_d": round(float(np.min(short_cos)), 6),
                "mean_cos_long_d": round(float(np.mean(long_cos)), 6),
                "min_cos_long_d": round(float(np.min(long_cos)), 6),
            }
            trials.append(trial_rec)
            cand_paths[cname] = out_cand
            print(f"  [{cname}] {json.dumps(trial_rec)}", flush=True)

        passing = [t for t in trials if t["min_cos"] >= 0.975]
        if passing:
            winner = min(passing, key=lambda t: (t["size_mb"], -t["min_cos"]))
        else:
            winner = max(trials, key=lambda t: (t["min_cos"], -t["size_mb"]))

        print(f"\n=== Selected Winning ONNX Candidate: {winner['name']} ===", flush=True)
        print(json.dumps(winner, indent=2), flush=True)
        if winner["min_cos"] < 0.96:
            print(
                f"ERROR: Best candidate {winner['name']} achieved min_cos={winner['min_cos']} < 0.96!",
                file=sys.stderr,
                flush=True,
            )
            return 3

        final_onnx = MODEL_DIR / "onnx" / "nusarag-mmbert-embed-v1-int8.onnx"
        final_onnx.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(cand_paths[winner["name"]], final_onnx)
        for stale in final_onnx.parent.glob("*.onnx.data"):
            stale.unlink()

        win_sess = make_cpu_session(final_onnx)
        lat_ms = benchmark_latency_ms(win_sess, tokenizer, str(test_slang[0]["query"]))
        print(f"[CPU INT8 Latency] {lat_ms:.2f} ms/query (size={winner['size_mb']} MB)", flush=True)

        # Full 4-suite MRL evaluation + Stage-1 Top-20 pool generation
        test_corpus_ids = [str(d["doc_id"]) for d in corpus_test]
        test_corpus_texts = [str(d["text"]) for d in corpus_test]
        test_id2idx = {did: i for i, did in enumerate(test_corpus_ids)}

        tydi_corpus_ids = [str(d["doc_id"]) for d in tydi_val_bundle["corpus"]]
        tydi_corpus_texts = [str(d["text"]) for d in tydi_val_bundle["corpus"]]
        tydi_id2idx = {did: i for i, did in enumerate(tydi_corpus_ids)}

        print("\n=== Re-Evaluating All 4 Suites with Winning INT8 ONNX ===", flush=True)
        d_test_vecs = encode_onnx_texts(
            win_sess, tokenizer, [f"passage: {t}" for t in test_corpus_texts], max_length=1536, batch_size=16, log_tag="corpus_test"
        )
        d_tydi_vecs = encode_onnx_texts(
            win_sess, tokenizer, [f"passage: {t}" for t in tydi_corpus_texts], max_length=1536, batch_size=24, log_tag="tydiqa_corpus"
        )

        suite_defs = {
            "test_asymmetric_slang": {
                "rows": test_slang,
                "id2idx": test_id2idx,
                "corpus_ids": test_corpus_ids,
                "corpus_texts": test_corpus_texts,
                "d_vecs": d_test_vecs,
            },
            "test_regional_codemix": {
                "rows": test_regional,
                "id2idx": test_id2idx,
                "corpus_ids": test_corpus_ids,
                "corpus_texts": test_corpus_texts,
                "d_vecs": d_test_vecs,
            },
            "test_long_context_traps": {
                "rows": test_long,
                "id2idx": test_id2idx,
                "corpus_ids": test_corpus_ids,
                "corpus_texts": test_corpus_texts,
                "d_vecs": d_test_vecs,
            },
            "tydiqa_id_validation": {
                "rows": tydi_val_bundle["queries"],
                "id2idx": tydi_id2idx,
                "corpus_ids": tydi_corpus_ids,
                "corpus_texts": tydi_corpus_texts,
                "d_vecs": d_tydi_vecs,
            },
        }

        onnx_results: dict[str, Any] = {}
        stage1_pools: dict[str, list[dict[str, Any]]] = {}
        for sname, s in suite_defs.items():
            rows = s["rows"]
            gold = [s["id2idx"][str(r["pos_id"])] for r in rows]
            qv = encode_onnx_texts(
                win_sess,
                tokenizer,
                [f"query: {r['query']}" for r in rows],
                max_length=256,
                batch_size=32,
                log_tag=sname,
            )
            mrl_res, top20_list = eval_mrl_dims(qv, s["d_vecs"], gold, dims=MRL_DIMS)
            onnx_results[sname] = mrl_res
            pool_items: list[dict[str, Any]] = []
            for qi, r in enumerate(rows):
                pool_items.append({
                    "id": str(r["id"]),
                    "query": str(r["query"]),
                    "gold_doc_id": str(r["pos_id"]),
                    "candidates": [
                        {
                            "doc_id": s["corpus_ids"][doc_idx],
                            "text": s["corpus_texts"][doc_idx],
                            "stage1_score": round(score, 6),
                        }
                        for doc_idx, score in top20_list[qi]
                    ],
                })
            stage1_pools[sname] = pool_items

        print("[Winning INT8 ONNX 4-Suite Results]", json.dumps(onnx_results, indent=2), flush=True)

        # Regenerate browser Demo KB index (120 items)
        print("\n=== Regenerating demo_kb_index.json (120 items) ===", flush=True)
        kb_vecs = encode_onnx_texts(
            win_sess,
            tokenizer,
            [f"passage: {d['text']}" for d in demo_kb],
            max_length=1536,
            batch_size=16,
            log_tag="demo_kb",
        )
        demo_kb_index = []
        for idx, d in enumerate(demo_kb):
            demo_kb_index.append({
                "doc_id": d["doc_id"],
                "domain": d["domain"],
                "title": d["title"],
                "text": d["text"],
                "is_long_context": bool(d["is_long_context"]),
                "word_count": int(d["word_count"]),
                "vec_384": [round(float(x), 5) for x in kb_vecs[idx].tolist()],
            })
        (MODEL_DIR / "demo_kb_index.json").write_text(
            json.dumps(demo_kb_index, ensure_ascii=False), encoding="utf-8"
        )
        (WORK_DIR / "stage1_top20_pools.json").write_text(
            json.dumps(stage1_pools, ensure_ascii=False), encoding="utf-8"
        )

        # Update eval_metrics.json cleanly
        eval_path = MODEL_DIR / "eval_metrics.json"
        eval_data = json.loads(eval_path.read_text(encoding="utf-8"))
        eval_data["onnx_parity_audit"] = {
            "recipe": winner["name"],
            "quant_pre_process": used_preprocess,
            "excluded_fp32_nodes": winner["excluded_node_count"],
            "op_types_to_quantize": winner["op_types_to_quantize"],
            "reduce_range": False,
            "fp32_vs_pytorch_max_abs_diff": pt_vs_fp32_diff,
            "fp32_padding_invariance_max_diff": pad_diff,
            "fp32_vs_quint8_cosine_sim": winner["mean_cos"],
            "min_cos": winner["min_cos"],
            "int8_onnx_size_mb": winner["size_mb"],
            "cpu_int8_ms_per_query": lat_ms,
            "onnx_rel_path": "onnx/nusarag-mmbert-embed-v1-int8.onnx",
            "candidate_trials": trials,
        }
        eval_data["nusarag_mmbert_int8_onnx"] = onnx_results
        eval_path.write_text(json.dumps(eval_data, indent=2) + "\n", encoding="utf-8")

        import hashlib

        checksums = []
        for p in sorted(MODEL_DIR.rglob("*")):
            if p.is_file() and p.name != "checksums.sha256":
                rel = p.relative_to(MODEL_DIR).as_posix()
                checksums.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}")
        (MODEL_DIR / "checksums.sha256").write_text("\n".join(checksums) + "\n", encoding="utf-8")
        print("\n=== fix_embed_onnx_and_reeval COMPLETE ===", flush=True)
        return 0
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
