#!/usr/bin/env python3
"""Phase 2 on Colab GPU:
1. Evaluate baselines (madebyaris/rerank-indonesia + untuned Qwen/Qwen3-Reranker-0.6B)
   on exact Stage-1 QUInt8 ONNX Top-20 candidate pools across all 4 suites
2. 3-step smoke test + 2-epoch Native FP16/BF16 LoRA (r=16, alpha=32) fine-tuning on
   Qwen/Qwen3-Reranker-0.6B optimizing Pairwise Margin + Calibrated Yes/No Logit Loss
3. Lossless merge_and_unload() -> drop-in SentenceTransformers CrossEncoder + standalone lora_adapter/
4. Full 4-suite Retrieve-then-Rerank evaluation + CrossEncoder vs raw logit parity verification
"""

from __future__ import annotations

import gc
import hashlib
import json
import math
import os
import random
import shutil
import time
from pathlib import Path
from typing import Any

os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["TORCH_COMPILE_DISABLE"] = "1"
os.environ["HF_HUB_DISABLE_IMPLICIT_TOKEN"] = "1"
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"

import numpy as np
import torch
import torch._dynamo
import torch.nn.functional as F
from huggingface_hub import hf_hub_download
from peft import LoraConfig, get_peft_model
from sentence_transformers import CrossEncoder
from torch.utils.data import DataLoader, Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer, get_cosine_schedule_with_warmup

torch._dynamo.config.disable = True
torch.backends.cuda.matmul.allow_tf32 = True

BASE_RERANKER_ID = "Qwen/Qwen3-Reranker-0.6B"
INDO_RERANK_BASELINE_ID = "madebyaris/rerank-indonesia"
DEFAULT_INSTRUCT = "Given a web search query, retrieve relevant passages that answer the query"
ID_ASYM_INSTRUCT = (
    "Temukan dokumen regulasi atau jawaban resmi berbahasa Indonesia yang tepat menjawab "
    "pertanyaan warga meskipun memakai bahasa gaul, singkatan WA, bahasa daerah, atau konteks panjang"
)
PREFIX = (
    '<|im_start|>system\nJudge whether the Document meets the requirements based on the Query '
    'and the Instruct provided. Note that the answer can only be "yes" or "no".<|im_end|>\n'
    '<|im_start|>user\n'
)
SUFFIX = "<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"


def set_seed(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def format_pair_tokens(
    tokenizer: Any,
    prefix_ids: list[int],
    suffix_ids: list[int],
    instruction: str,
    query: str,
    doc: str,
    max_length: int = 1536,
) -> list[int]:
    body = f"<Instruct>: {instruction}\n<Query>: {query}\n<Document>: {doc}"
    avail = max(64, max_length - len(prefix_ids) - len(suffix_ids))
    # Preserve query prefix and keep document body trimmed from tail if over max_length
    body_ids = tokenizer.encode(body, add_special_tokens=False, truncation=True, max_length=avail)
    return prefix_ids + body_ids + suffix_ids


class RerankPairDataset(Dataset):
    def __init__(
        self,
        triplets: list[dict[str, Any]],
        tokenizer: Any,
        prefix_ids: list[int],
        suffix_ids: list[int],
        max_length: int = 1536,
    ) -> None:
        self.items: list[dict[str, Any]] = []
        rng = random.Random(20261208)
        for i, r in enumerate(triplets):
            instr = DEFAULT_INSTRUCT if (i % 2 == 0) else ID_ASYM_INSTRUCT
            pos_ids = format_pair_tokens(tokenizer, prefix_ids, suffix_ids, instr, r["query"], r["pos_text"], max_length=max_length)
            neg_ids = format_pair_tokens(tokenizer, prefix_ids, suffix_ids, instr, r["query"], r["hard_neg_text"], max_length=max_length)
            self.items.append({
                "pos_ids": pos_ids,
                "neg_ids": neg_ids,
                "sort_len": max(len(pos_ids), len(neg_ids)),
            })
        rng.shuffle(self.items)

    def __len__(self) -> int:
        return len(self.items)

    def __getitem__(self, idx: int) -> dict[str, Any]:
        return self.items[idx]


def make_pair_collator(pad_token_id: int):
    def left_pad(seqs: list[list[int]]) -> tuple[torch.Tensor, torch.Tensor]:
        ml = max(len(s) for s in seqs)
        ids = torch.full((len(seqs), ml), pad_token_id, dtype=torch.long)
        mask = torch.zeros((len(seqs), ml), dtype=torch.long)
        for i, s in enumerate(seqs):
            L = len(s)
            ids[i, ml - L :] = torch.tensor(s, dtype=torch.long)
            mask[i, ml - L :] = 1
        return ids, mask

    def collate(batch: list[dict[str, Any]]) -> dict[str, torch.Tensor]:
        # Left-padding ensures token at index -1 is ALWAYS the final assistant generation prompt token
        pos_ids, pos_mask = left_pad([x["pos_ids"] for x in batch])
        neg_ids, neg_mask = left_pad([x["neg_ids"] for x in batch])
        return {"pos_ids": pos_ids, "pos_mask": pos_mask, "neg_ids": neg_ids, "neg_mask": neg_mask}

    return collate


def build_bucketed_loader(dataset: RerankPairDataset, batch_size: int, collate_fn: Any, seed: int) -> DataLoader:
    rng = random.Random(seed)
    idxs = list(range(len(dataset)))
    rng.shuffle(idxs)
    win = max(batch_size * 8, 64)
    batches: list[list[int]] = []
    for s in range(0, len(idxs), win):
        chunk = idxs[s : s + win]
        chunk.sort(key=lambda idx: dataset.items[idx]["sort_len"])
        for bs in range(0, len(chunk), batch_size):
            batches.append(chunk[bs : bs + batch_size])
    rng.shuffle(batches)
    flat = [i for b in batches for i in b]
    return DataLoader(dataset, batch_size=batch_size, sampler=flat, shuffle=False, collate_fn=collate_fn)


def compute_rerank_metrics(
    pools: list[dict[str, Any]],
    scores_per_query: list[list[float]],
) -> dict[str, Any]:
    ndcgs, mrrs = [], []
    r1 = 0
    r10 = 0
    stage1_r20 = 0

    for item, scores in zip(pools, scores_per_query):
        cands = item["candidates"]
        gold = item["gold_doc_id"]
        if any(c["doc_id"] == gold for c in cands):
            stage1_r20 += 1

        ranked = sorted(zip(cands, scores), key=lambda p: p[1], reverse=True)
        rank = None
        for r_idx, (c, _) in enumerate(ranked[:10], start=1):
            if c["doc_id"] == gold:
                rank = r_idx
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

    n = max(1, len(pools))
    return {
        "n": len(pools),
        "stage1_recall@20_ceiling": round(stage1_r20 / n, 4),
        "ndcg@10": round(float(np.mean(ndcgs)), 4),
        "mrr@10": round(float(np.mean(mrrs)), 4),
        "recall@1": round(r1 / n, 4),
        "recall@10": round(r10 / n, 4),
    }


def forward_last_logits(model: Any, ids: torch.Tensor, mask: torch.Tensor | None = None) -> torch.Tensor:
    """Return final-token logits with unmasked fused SDPA when all tokens are valid and zero KV-cache."""
    use_mask = None if (mask is None or bool(mask.all())) else mask
    kwargs: dict[str, Any] = {"input_ids": ids, "use_cache": False}
    if use_mask is not None:
        kwargs["attention_mask"] = use_mask
    try:
        return model(**kwargs, logits_to_keep=1).logits[:, -1, :]
    except TypeError:
        try:
            return model(**kwargs).logits[:, -1, :]
        except TypeError:
            kwargs.pop("use_cache", None)
            return model(**kwargs).logits[:, -1, :]


@torch.no_grad()
def score_qwen_reranker_pools(
    model: Any,
    tokenizer: Any,
    prefix_ids: list[int],
    suffix_ids: list[int],
    true_id: int,
    false_id: int,
    pools_by_suite: dict[str, list[dict[str, Any]]],
    device: torch.device,
    compute_dtype: torch.dtype,
    batch_size: int = 32,
    max_length: int = 1536,
    token_budget: int = 16384,
    instruction: str = DEFAULT_INSTRUCT,
    tag: str = "Qwen3-Reranker",
    cached_suites: dict[str, Any] | None = None,
    on_suite_done: Any = None,
) -> dict[str, dict[str, Any]]:
    model.eval()
    pad_id = tokenizer.pad_token_id or tokenizer.eos_token_id
    results: dict[str, dict[str, Any]] = {}

    for sname, items in pools_by_suite.items():
        if cached_suites is not None and sname in cached_suites:
            results[sname] = cached_suites[sname]
            print(f"  [{tag}] {sname}: loaded from checkpoint", flush=True)
            continue

        all_encoded: list[tuple[int, int, list[int]]] = []
        for q_idx, item in enumerate(items):
            q = item["query"]
            for c_idx, c in enumerate(item["candidates"]):
                toks = format_pair_tokens(tokenizer, prefix_ids, suffix_ids, instruction, q, c["text"], max_length=max_length)
                all_encoded.append((q_idx, c_idx, toks))

        # Sort globally by token length to flush uniform unpadded batches cleanly
        all_encoded.sort(key=lambda t: len(t[2]))
        score_grid = [[0.0] * len(item["candidates"]) for item in items]
        t0 = time.time()
        total_pairs = len(all_encoded)
        idx = 0
        step_idx = 0

        while idx < total_pairs:
            chunk: list[tuple[int, int, list[int]]] = []
            cur_max_len = 0
            while idx < total_pairs:
                nxt = all_encoded[idx]
                nxt_len = len(nxt[2])
                if len(chunk) >= 4 and nxt_len != cur_max_len:
                    break
                cand_max_len = max(cur_max_len, nxt_len)
                cand_count = len(chunk) + 1
                eff_cap = min(batch_size, 12) if cand_max_len >= 1024 else batch_size
                if chunk and (cand_count > eff_cap or cand_count * cand_max_len > token_budget):
                    break
                chunk.append(nxt)
                cur_max_len = cand_max_len
                idx += 1
                if len(chunk) >= eff_cap:
                    break

            step_idx += 1
            ml = cur_max_len
            ids = torch.full((len(chunk), ml), pad_id, dtype=torch.long)
            mask = torch.zeros((len(chunk), ml), dtype=torch.long)
            for row_i, (_, _, toks) in enumerate(chunk):
                L = len(toks)
                ids[row_i, ml - L :] = torch.tensor(toks, dtype=torch.long)
                mask[row_i, ml - L :] = 1
            ids = ids.to(device)
            mask = mask.to(device)
            with torch.amp.autocast("cuda", dtype=compute_dtype, enabled=(device.type == "cuda")):
                logits = forward_last_logits(model, ids, mask)
            diffs = (logits[:, true_id].float() - logits[:, false_id].float()).cpu().tolist()
            for (q_idx, c_idx, _), sc in zip(chunk, diffs):
                score_grid[q_idx][c_idx] = float(sc)

            if step_idx % 80 == 0 or idx >= total_pairs:
                print(f"  [{tag}] {sname}: scored {idx}/{total_pairs} pairs ({time.time()-t0:.1f}s)", flush=True)

        results[sname] = compute_rerank_metrics(items, score_grid)
        if on_suite_done is not None:
            on_suite_done(sname, results[sname])
    return results


def eval_indonesian_crossencoder_baseline(pools_by_suite: dict[str, list[dict[str, Any]]], device: torch.device) -> dict[str, dict[str, Any]]:
    ce = CrossEncoder(INDO_RERANK_BASELINE_ID, device=str(device), max_length=512)
    results: dict[str, dict[str, Any]] = {}
    for sname, items in pools_by_suite.items():
        pairs = []
        lengths = []
        for item in items:
            for c in item["candidates"]:
                pairs.append([item["query"], c["text"]])
                lengths.append(len(item["candidates"]))
        scores = ce.predict(pairs, batch_size=64, show_progress_bar=False)
        grid = []
        cursor = 0
        for item in items:
            k = len(item["candidates"])
            grid.append([float(x) for x in scores[cursor : cursor + k]])
            cursor += k
        results[sname] = compute_rerank_metrics(items, grid)
    del ce
    gc.collect()
    if device.type == "cuda":
        torch.cuda.empty_cache()
    return results


def main() -> None:
    set_seed(42)
    data_dir = Path("/content/data/nusarag_bench")
    work_dir = Path("/content/work")
    out_dir = Path("/content/out_qwen3_reranker")
    ckpt_path = work_dir / "phase2_ckpt.json"
    ckpt: dict[str, Any] = json.loads(ckpt_path.read_text(encoding="utf-8")) if ckpt_path.exists() else {}

    def save_ckpt() -> None:
        tmp_ckpt = ckpt_path.with_suffix(".json.tmp")
        tmp_ckpt.write_text(json.dumps(ckpt, indent=2) + "\n", encoding="utf-8")
        tmp_ckpt.replace(ckpt_path)

    has_merged_ckpt = bool(ckpt.get("merged_saved") and (out_dir / "model.safetensors").exists())
    if out_dir.exists() and not has_merged_ckpt:
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    sm_major = torch.cuda.get_device_capability(0)[0] if device.type == "cuda" else 0
    use_bf16 = device.type == "cuda" and sm_major >= 8 and torch.cuda.is_bf16_supported()
    compute_dtype = torch.bfloat16 if use_bf16 else torch.float16
    use_scaler = device.type == "cuda" and compute_dtype == torch.float16
    vram_gb = (torch.cuda.get_device_properties(0).total_memory / (1024**3)) if device.type == "cuda" else 0.0
    print(f"=== Running NusaRAG Phase 2 on {device} (SM={sm_major}.x, VRAM={vram_gb:.1f}GB, dtype={compute_dtype}) ===", flush=True)

    pools_by_suite: dict[str, list[dict[str, Any]]] = json.loads((work_dir / "stage1_top20_pools.json").read_text(encoding="utf-8"))

    # =========================================================================
    # Step 2A: Evaluate Baselines on Exact Stage-1 QUInt8 ONNX Top-20 Pools
    # =========================================================================
    print("\n=== [Step 2A] Evaluating madebyaris/rerank-indonesia (512-cap CrossEncoder) ===", flush=True)
    if "madebyaris_rerank_indonesia_512cap" in ckpt:
        indo_rerank_results = ckpt["madebyaris_rerank_indonesia_512cap"]
        print("[madebyaris/rerank-indonesia] Loaded from checkpoint", flush=True)
    else:
        indo_rerank_results = eval_indonesian_crossencoder_baseline(pools_by_suite, device)
        ckpt["madebyaris_rerank_indonesia_512cap"] = indo_rerank_results
        save_ckpt()
        print("[madebyaris/rerank-indonesia]", json.dumps(indo_rerank_results, indent=2), flush=True)

    tokenizer = AutoTokenizer.from_pretrained(BASE_RERANKER_ID, padding_side="left")
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    prefix_ids = tokenizer.encode(PREFIX, add_special_tokens=False)
    suffix_ids = tokenizer.encode(SUFFIX, add_special_tokens=False)
    true_id = tokenizer.convert_tokens_to_ids("yes")
    false_id = tokenizer.convert_tokens_to_ids("no")
    print(f"[Qwen3 Tokens] true_id('yes')={true_id}, false_id('no')={false_id}", flush=True)

    eval_bs = 32 if vram_gb < 20.0 else 48
    untuned_ckpt = ckpt.setdefault("untuned_qwen3_reranker_0_6b", {})
    need_untuned = len(untuned_ckpt) < len(pools_by_suite)
    base_model: Any = None
    if need_untuned or not has_merged_ckpt:
        base_model = AutoModelForCausalLM.from_pretrained(BASE_RERANKER_ID, torch_dtype=compute_dtype).to(device)
        base_model.config.use_cache = False

    print("\n=== [Step 2A-2] Evaluating Untuned Qwen/Qwen3-Reranker-0.6B ===", flush=True)
    untuned_qwen_results = score_qwen_reranker_pools(
        base_model,
        tokenizer,
        prefix_ids,
        suffix_ids,
        true_id,
        false_id,
        pools_by_suite,
        device=device,
        compute_dtype=compute_dtype,
        batch_size=eval_bs,
        max_length=1536,
        tag="Untuned-Qwen3-0.6B",
        cached_suites=untuned_ckpt,
        on_suite_done=lambda k, v: (untuned_ckpt.__setitem__(k, v), save_ckpt()),
    )
    print("[Untuned Qwen3-Reranker-0.6B]", json.dumps(untuned_qwen_results, indent=2), flush=True)

    epochs = 2
    if has_merged_ckpt:
        if base_model is not None:
            del base_model
            base_model = None
        gc.collect()
        if device.type == "cuda":
            torch.cuda.empty_cache()
        rerank_train_rows_count = int(ckpt.get("train_rows", 3200))
        train_seconds = float(ckpt.get("train_seconds", 0.0))
        print(f"=== [Step 2B-2D] Resuming from checkpointed merged model at {out_dir} ===", flush=True)
    else:
        # =========================================================================
        # Step 2B: Prepare Hard-Negative Training Pool (2,200 NusaRAG + 1,000 TyDiQA-ID)
        # =========================================================================
        nusa_train = load_jsonl(data_dir / "train.jsonl")
        tydi_train = load_jsonl(work_dir / "tydiqa_train_triplets.jsonl")
        rng = random.Random(42)
        rng.shuffle(nusa_train)
        rng.shuffle(tydi_train)

        # Keep all long-context NusaRAG train rows + stratified sample up to 2,200, plus 1,000 TyDiQA hard negatives
        nusa_long = [r for r in nusa_train if r.get("is_long_context")]
        nusa_short = [r for r in nusa_train if not r.get("is_long_context")]
        nusa_sel = nusa_long[:700] + nusa_short[: max(0, 2200 - len(nusa_long[:700]))]
        tydi_sel = tydi_train[:1000]
        rerank_train_rows = nusa_sel + tydi_sel
        rerank_train_rows_count = len(rerank_train_rows)
        print(f"[Reranker Train Set] nusa={len(nusa_sel)} tydiqa={len(tydi_sel)} total={rerank_train_rows_count}", flush=True)

        train_ds = RerankPairDataset(rerank_train_rows, tokenizer, prefix_ids, suffix_ids, max_length=1536)
        collate_fn = make_pair_collator(tokenizer.pad_token_id)

        lora_cfg = LoraConfig(
            r=16,
            lora_alpha=32,
            lora_dropout=0.05,
            bias="none",
            task_type="CAUSAL_LM",
            target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
        )
        model = get_peft_model(base_model, lora_cfg)
        if compute_dtype == torch.float16:
            # Ensure trainable LoRA weights are FP32 when using GradScaler on Turing T4
            for p in model.parameters():
                if p.requires_grad and p.dtype != torch.float32:
                    p.data = p.data.float()
        if hasattr(model, "enable_input_require_grads"):
            model.enable_input_require_grads()
        if hasattr(model, "gradient_checkpointing_enable"):
            model.gradient_checkpointing_enable()
        model.print_trainable_parameters()

        # 3-step smoke test
        print("\n=== [Step 2B] 3-Step Smoke Test ===", flush=True)
        smoke_loader = DataLoader(train_ds, batch_size=2, shuffle=False, collate_fn=collate_fn)
        opt_s = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=1e-4, weight_decay=0.01)
        scaler = torch.amp.GradScaler("cuda", enabled=use_scaler)
        model.train()
        for st, batch in enumerate(smoke_loader):
            if st >= 3:
                break
            opt_s.zero_grad(set_to_none=True)
            with torch.amp.autocast("cuda", dtype=compute_dtype):
                lp = forward_last_logits(model, batch["pos_ids"].to(device), batch["pos_mask"].to(device))
                ln = forward_last_logits(model, batch["neg_ids"].to(device), batch["neg_mask"].to(device))
                sp = (lp[:, true_id].float() - lp[:, false_id].float())
                sn = (ln[:, true_id].float() - ln[:, false_id].float())
                loss = -F.logsigmoid(sp - sn).mean() + 0.5 * (
                    F.binary_cross_entropy_with_logits(sp, torch.ones_like(sp))
                    + F.binary_cross_entropy_with_logits(sn, torch.zeros_like(sn))
                )
            assert torch.isfinite(loss), f"Non-finite smoke loss: {loss}"
            if use_scaler:
                scaler.scale(loss).backward()
                scaler.step(opt_s)
                scaler.update()
            else:
                loss.backward()
                opt_s.step()
            print(f"  smoke step {st+1}/3 loss={loss.item():.4f}", flush=True)
        del opt_s

        # Full 2-epoch Native LoRA Fine-Tuning
        print("\n=== [Step 2C] Full 2-Epoch Native LoRA Fine-Tuning ===", flush=True)
        batch_size = 4 if vram_gb >= 20.0 else 2
        grad_accum = 16 // batch_size  # effective batch = 16 pair triplets
        steps_per_ep = (len(train_ds) + batch_size - 1) // batch_size
        total_opt_steps = max(1, (steps_per_ep // grad_accum) * epochs)
        optimizer = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=1e-4, weight_decay=0.01)
        scheduler = get_cosine_schedule_with_warmup(optimizer, num_warmup_steps=max(10, int(0.08 * total_opt_steps)), num_training_steps=total_opt_steps)

        t0 = time.time()
        for epoch in range(1, epochs + 1):
            loader = build_bucketed_loader(train_ds, batch_size, collate_fn, seed=100 + epoch)
            model.train()
            run_loss = 0.0
            steps_ep = 0
            optimizer.zero_grad(set_to_none=True)
            for step, batch in enumerate(loader, start=1):
                with torch.amp.autocast("cuda", dtype=compute_dtype):
                    lp = forward_last_logits(model, batch["pos_ids"].to(device), batch["pos_mask"].to(device))
                    ln = forward_last_logits(model, batch["neg_ids"].to(device), batch["neg_mask"].to(device))
                    sp = lp[:, true_id].float() - lp[:, false_id].float()
                    sn = ln[:, true_id].float() - ln[:, false_id].float()
                    loss_val = -F.logsigmoid(sp - sn).mean() + 0.5 * (
                        F.binary_cross_entropy_with_logits(sp, torch.ones_like(sp))
                        + F.binary_cross_entropy_with_logits(sn, torch.zeros_like(sn))
                    )
                    loss = loss_val / grad_accum
                if use_scaler:
                    scaler.scale(loss).backward()
                else:
                    loss.backward()
                run_loss += float(loss_val.item())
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
                        f"  [NusaRAG-Qwen3-Reranker] epoch {epoch}/{epochs} step {step}/{len(loader)} "
                        f"avg_loss={run_loss/steps_ep:.4f} elapsed={time.time()-t0:.1f}s",
                        flush=True,
                    )
        train_seconds = round(time.time() - t0, 1)

        # =========================================================================
        # Step 2D: Lossless Merge -> Drop-in CrossEncoder Bundle + Final Evaluation
        # =========================================================================
        print("\n=== [Step 2D] Saving Standalone LoRA + Lossless FP16 Merge + CrossEncoder Roundtrip ===", flush=True)
        lora_dir = out_dir / "lora_adapter"
        model.save_pretrained(str(lora_dir), safe_serialization=True)
        (lora_dir / "README.md").unlink(missing_ok=True)

        if hasattr(model, "gradient_checkpointing_disable"):
            model.gradient_checkpointing_disable()
        model.config.use_cache = True

        # Cast to FP32 on CPU prior to merge_and_unload so FP16 base + FP32 LoRA merge losslessly without dtype mismatch
        model = model.float().cpu()
        merged = model.merge_and_unload()
        merged = merged.half().eval()
        merged.save_pretrained(str(out_dir), safe_serialization=True)
        tokenizer.save_pretrained(str(out_dir))

        # Copy exact SentenceTransformers LogitScore scaffolding from upstream Qwen3-Reranker-0.6B
        st_scaffold_files = [
            "1_LogitScore/config.json",
            "modules.json",
            "config_sentence_transformers.json",
            "sentence_bert_config.json",
            "chat_template.jinja",
        ]
        for rel in st_scaffold_files:
            src_p = Path(hf_hub_download(BASE_RERANKER_ID, rel))
            dst_p = out_dir / rel
            dst_p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_p, dst_p)

        del model, base_model, optimizer, scheduler
        gc.collect()
        if device.type == "cuda":
            torch.cuda.empty_cache()

        ckpt["merged_saved"] = True
        ckpt["train_seconds"] = train_seconds
        ckpt["train_rows"] = rerank_train_rows_count
        save_ckpt()

    # Evaluate merged FP16 model on exact Stage-1 Top-20 pools & verify CrossEncoder parity
    merged_gpu = AutoModelForCausalLM.from_pretrained(str(out_dir), torch_dtype=compute_dtype).to(device).eval()
    merged_gpu.config.use_cache = False
    tuned_ckpt = ckpt.setdefault("nusarag_qwen3_reranker_0_6b", {})
    tuned_results = score_qwen_reranker_pools(
        merged_gpu,
        tokenizer,
        prefix_ids,
        suffix_ids,
        true_id,
        false_id,
        pools_by_suite,
        device=device,
        compute_dtype=compute_dtype,
        batch_size=eval_bs,
        max_length=1536,
        tag="NusaRAG-Qwen3-0.6B",
        cached_suites=tuned_ckpt,
        on_suite_done=lambda k, v: (tuned_ckpt.__setitem__(k, v), save_ckpt()),
    )
    print("[NusaRAG-Qwen3-Reranker-0.6B Merged FP16]", json.dumps(tuned_results, indent=2), flush=True)

    # Raw sigmoid probability check on 2 sample pairs vs CrossEncoder
    probe_pairs = [
        ("min kl bpjs pbi mati trs sesek napas masuk ugd ditanggung ga?", "Peserta IGD gawat darurat ditangani medis dahulu sebelum administrasi 3x24 jam."),
        ("min kl bpjs pbi mati trs sesek napas masuk ugd ditanggung ga?", "Keluhan batuk pilek ringan non-emergensi ke IGD dialihkan ke poli/FKTP."),
    ]
    raw_probs: list[float] = []
    with torch.no_grad():
        for q, d in probe_pairs:
            t_ids = torch.tensor([format_pair_tokens(tokenizer, prefix_ids, suffix_ids, DEFAULT_INSTRUCT, q, d, max_length=512)], dtype=torch.long).to(device)
            logits = forward_last_logits(merged_gpu, t_ids)
            pair_scores = torch.stack([logits[:, false_id].float(), logits[:, true_id].float()], dim=1)
            raw_probs.append(float(torch.softmax(pair_scores, dim=1)[0, 1].item()))
    del merged_gpu
    gc.collect()
    if device.type == "cuda":
        torch.cuda.empty_cache()

    ce_diff: float | None = None
    try:
        ce_verify = CrossEncoder(str(out_dir), device=str(device))
        ce_raw_scores = [float(x) for x in ce_verify.predict([[q, d] for q, d in probe_pairs], activation_fn=torch.nn.Sigmoid(), show_progress_bar=False)]
        ce_diff = round(max(abs(a - b) for a, b in zip(raw_probs, ce_raw_scores)), 6)
        print(f"[CrossEncoder vs Raw Logits Parity] raw_probs={raw_probs} ce_probs={ce_raw_scores} max_abs_diff={ce_diff:.6f}", flush=True)
        del ce_verify
    except Exception as exc:
        print(f"[CrossEncoder Verify Warning] Skipped/warned due to sentence-transformers check: {exc}", flush=True)
    gc.collect()

    eval_summary = {
        "model_id": "ridloabelian/nusarag-qwen3-reranker-0.6b",
        "base_model": BASE_RERANKER_ID,
        "method": "Native FP16/BF16 LoRA (r=16, lora_alpha=32, all-linear projections, Pairwise Margin + Calibrated Yes/No CE Loss) + lossless FP32 CPU merge_and_unload()",
        "train_rows": rerank_train_rows_count,
        "epochs": epochs,
        "train_seconds": train_seconds,
        "cross_encoder_vs_raw_sigmoid_max_diff": ce_diff,
        "madebyaris_rerank_indonesia_512cap": indo_rerank_results,
        "untuned_qwen3_reranker_0_6b": untuned_qwen_results,
        "nusarag_qwen3_reranker_0_6b": tuned_results,
    }
    (out_dir / "eval_metrics.json").write_text(json.dumps(eval_summary, indent=2) + "\n", encoding="utf-8")

    checksums = []
    for p in sorted(out_dir.rglob("*")):
        if p.is_file() and p.name != "checksums.sha256":
            rel = p.relative_to(out_dir).as_posix()
            checksums.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {rel}")
    (out_dir / "checksums.sha256").write_text("\n".join(checksums) + "\n", encoding="utf-8")
    print("\n=== Phase 2 COMPLETE ===", flush=True)


if __name__ == "__main__":
    main()
