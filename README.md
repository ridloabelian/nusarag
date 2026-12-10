# NusaRAG v1.0 — Frontier 8K-Context Matryoshka Embedder & Instruction-Aware Reranker Suite for Asymmetric Indonesian RAG

[![Dataset](https://img.shields.io/badge/HF%20Dataset-ridloabelian%2Fnusarag--bench-yellow)](https://huggingface.co/datasets/ridloabelian/nusarag-bench)
[![Stage-1 ONNX](https://img.shields.io/badge/Stage--1%20ONNX-nusarag--mmbert--embed--onnx-blue)](https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx)
[![Stage-2 Reranker](https://img.shields.io/badge/Stage--2%20Reranker-nusarag--qwen3--reranker--0.6b-indigo)](https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b)
[![Live Browser Demo](https://img.shields.io/badge/HF%20Space-nusarag--playground-brightgreen)](https://huggingface.co/spaces/ridloabelian/nusarag-playground)

**NusaRAG v1.0** is an open, end-to-end two-stage neural retrieval suite purpose-built for **asymmetric, multi-register, long-context Indonesian RAG**: everyday citizens write queries in casual WhatsApp slang/abbreviations, regional dialects (Jawa, Sunda, Minang, Batak, Makassar) mixed with English terms, or ASR phonetic typos, while authoritative policies (BPJS, Tax/Coretax, Banking, Ketenagakerjaan, LPDP, Dukcapil, Consumer Protection, E-Commerce) live inside 800+ word documents whose critical answers sit past token 512.

## Ecosystem Releases

| Artifact | License | Role | Specs |
| :--- | :--- | :--- | :--- |
| [`ridloabelian/nusarag-bench`](https://huggingface.co/datasets/ridloabelian/nusarag-bench) | Apache-2.0 | Strictly disjoint benchmark & hard-negative dataset | 96 clusters (56 train / 16 val / 24 test), 6,700 triplets, 0 leak |
| [`ridloabelian/nusarag-mmbert-embed-onnx`](https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx) | MIT | Stage-1 8,192-token Matryoshka Retriever | `SentenceTransformers` FP16 + `162.85 MB` Selective `QUInt8` ONNX (`0.9946` cos parity), `384→64d` |
| [`ridloabelian/nusarag-qwen3-reranker-0.6b`](https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b) | Apache-2.0 | Stage-2 Instruction-Aware 32K Reranker | Merged FP16 (`CrossEncoder` drop-in) + standalone PEFT `lora_adapter/` (`r=16, alpha=32`) |
| [`ridloabelian/nusarag-playground`](https://huggingface.co/spaces/ridloabelian/nusarag-playground) | Apache-2.0 | 100% Client-Side Browser Demo | ONNX Runtime Web WASM, Web Crypto SHA-256 verification, Neural vs. BM25 |

## Honest 4-Suite Evaluation Results

All `nusarag-bench` splits enforce `0` topic-cluster overlap, `0` exact/normalized query overlap, and `0` passage overlap (`corpus_test = 200` unified docs including 800-word traps with the answer strictly at word `>= 660`). External `TyDiQA-ID` (`5,653` train / `565` val) also enforces `0` leakage after removing `49` overlapping training questions. For fairness, `LazarusNLP/all-indo-e5-small-v4` was probed on `validation.jsonl` first (`raw=0.7409` vs `prefixed=0.7180` nDCG@10) and evaluated in unprefixed mode.

### Stage-1 Retrievers (`nDCG@10`, full corpus)

| Model | `test_asymmetric_slang` (n=500) | `test_regional_codemix` (n=500) | `test_long_context_traps` (n=300, >=660w) | `tydiqa_id_validation` (n=565) |
| :--- | :---: | :---: | :---: | :---: |
| Untuned `jhu-clsp/mmBERT-small` | 0.2947 (0.5060 R@10) | 0.2334 (0.4600 R@10) | 0.0000 (0.0000 R@10) | 0.2066 (0.3097 R@10) |
| `BM25Okapi` | **0.8791** (0.9440 R@10) | **0.8734** (0.9460 R@10) | **0.8890** (0.9433 R@10) | 0.9166 (0.9646 R@10) |
| `LazarusNLP/all-indo-e5-small-v4` (128 tok) | 0.8266 (0.9560 R@10) | 0.8100 (0.9540 R@10) | **0.0488** (0.0000 R@1 / 0.1367 R@10) | **0.9747** (0.9965 R@10) |
| **NusaRAG-mmBERT (PyTorch FP16, 384d)** | **0.8368** (0.9560 R@10) | **0.8352** (0.9520 R@10) | 0.7078 (0.8200 R@10) | 0.9416 (0.9805 R@10) |
| **NusaRAG-mmBERT (PyTorch FP16, 256d)** | 0.8204 (0.9520 R@10) | 0.8208 (0.9640 R@10) | **0.7378** (0.8433 R@10) | 0.9401 (0.9788 R@10) |
| **NusaRAG-mmBERT (INT8 ONNX, 384d)** | 0.8190 (0.9480 R@10) | 0.8240 (0.9500 R@10) | 0.6952 (0.8167 R@10) | 0.9396 (0.9770 R@10) |
| **NusaRAG-mmBERT (INT8 ONNX, 256d)** | 0.8058 (0.9420 R@10) | 0.8144 (0.9520 R@10) | **0.7163** (0.8367 R@10) | 0.9381 (0.9805 R@10) |
| **NusaRAG-mmBERT (INT8 ONNX, 128d)** | 0.7990 (0.9200 R@10) | 0.8108 (0.9320 R@10) | 0.6703 (0.8000 R@10) | 0.9298 (0.9752 R@10) |
| **NusaRAG-mmBERT (INT8 ONNX, 64d)** | 0.7352 (0.8760 R@10) | 0.7461 (0.8840 R@10) | 0.5804 (0.7133 R@10) | 0.8949 (0.9611 R@10) |

### Stage-2 Rerankers (Over Exact Stage-1 INT8 ONNX Top-20 Candidate Pools)

| Reranker | `test_asymmetric_slang` (ceil 0.9680) | `test_regional_codemix` (ceil 0.9680) | `test_long_context_traps` (ceil 0.8667) | `tydiqa_id_validation` (ceil 0.9841) |
| :--- | :---: | :---: | :---: | :---: |
| `madebyaris/rerank-indonesia` (512 cap) | 0.5774 (0.4220 R@1) | 0.3599 (0.2000 R@1) | **0.4465** (0.1600 R@1 / 0.8000 R@10) | 0.9703 (0.9522 R@1) |
| Untuned `Qwen/Qwen3-Reranker-0.6B` | **0.9039** (**0.8420** R@1) | **0.8921** (**0.8180** R@1) | 0.3644 (0.0833 R@1 / 0.7367 R@10) | 0.9757 (**0.9664** R@1) |
| **NusaRAG-Qwen3-Reranker-0.6B (Merged FP16)** | 0.8534 (0.7980 R@1) | 0.8553 (0.8000 R@1) | 0.4433 (+0.0789 vs untuned, **0.8433 R@10**) | **0.9759** (**0.9841 R@10 = 100% ceil**) |

## Selective ONNX Quantization Discovery

ModernBERT GeGLU down-projections (`mlp.Wo`) combined with dynamic attention activation `MatMul`s cause `QUInt8 (reduce_range=True)` to degrade contrastive embeddings (`0.8876` cosine similarity). Using a 5-candidate search across 24 mixed probes up to 1,536 tokens, keeping only `66` FP32 nodes (`44` dynamic attention `MatMul`s + `22` `mlp.Wo` nodes) with `reduce_range=False` (**`C2_no_reduce_fp32_attn_mlp_wo`**) recovers **`0.994570` mean cosine parity (`0.987048` min)** at **`162.85 MB`** (`26.4 ms/query` on CPU, `0.0` padding invariance diff).

## Quickstart

```python
import torch
from sentence_transformers import CrossEncoder, SentenceTransformer

# Stage-1: 8K-Context Matryoshka Retriever (truncate_dim=128 saves 3x vector memory)
retriever = SentenceTransformer("ridloabelian/nusarag-mmbert-embed-onnx", truncate_dim=128)
q_vec = retriever.encode(["Punten kang, ambil JHT 30% DP rumah bisa teu?"], prompt_name="query", normalize_embeddings=True)
d_vec = retriever.encode(["Peserta aktif minimal 10 tahun kepesertaan berhak mengambil JHT 30%..."], prompt_name="document", normalize_embeddings=True)

# Stage-2: Precision Cross-Encoder Reranking
reranker = CrossEncoder("ridloabelian/nusarag-qwen3-reranker-0.6b")
scores = reranker.predict([[
    "Punten kang, ambil JHT 30% DP rumah bisa teu?",
    "Peserta aktif minimal 10 tahun kepesertaan berhak mengambil JHT 30%...",
]], activation_fn=torch.nn.Sigmoid())
```

Zero-PyTorch CPU/Edge ONNX inference (even on minimal Alpine/musl containers) is provided in `inference_example.py` inside [`ridloabelian/nusarag-mmbert-embed-onnx`](https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx).

## Repository Layout & Reproducibility

```text
nusarag/
├── src/nusarag/
│   ├── domains.py          # 8 Indonesian domains, 96 disjoint topic clusters, 800-word trap builder
│   ├── data_public.py      # Public formal Indonesian & TyDiQA-ID helpers
│   └── data_citizen.py     # Multi-register citizen query augmentation (WA slang, Jawa/Sunda/Minang/Batak/Makassar, ASR)
├── scripts/
│   └── build_dataset.py    # Deterministic dataset generator + 0-leakage & 0-PII auditor
├── colab_jobs/
│   ├── phase1_mmbert_embed.py          # Stage-1 Matryoshka InfoNCE training
│   ├── fix_embed_onnx_and_reeval.py    # 5-candidate selective QUInt8 ONNX search & 4-suite re-eval
│   └── phase2_qwen3_reranker.py        # Stage-2 LoRA training, FP32 merge, & CrossEncoder parity verification
├── space_playground/       # Static HTML/JS client-side ONNX Runtime Web WASM RAG playground
├── logs/
│   └── nusarag_training.ipynb          # Reproducible end-to-end training & benchmark notebook
└── LICENSE                 # Apache-2.0
```

## Local Packaging & Unit Tests

```bash
pip install -e ".[dev]"
python -m compileall -q src scripts tests
pytest -v
```

## License & Ecosystem Links

- **Unified SDK & Starter Kit:** [`ridloabelian/nusastack`](https://github.com/ridloabelian/nusastack) · [`ridloabelian/nusastack-starter-kit`](https://github.com/ridloabelian/nusastack-starter-kit)
- Codebase, benchmark dataset (`ridloabelian/nusarag-bench`), reranker (`ridloabelian/nusarag-qwen3-reranker-0.6b`), and Playground (`ridloabelian/nusarag-playground`): **Apache-2.0**.
- Stage-1 embedder (`ridloabelian/nusarag-mmbert-embed-onnx`): **MIT** (following [`jhu-clsp/mmBERT-small`](https://huggingface.co/jhu-clsp/mmBERT-small)).
- Baselines evaluated faithfully from [`LazarusNLP/all-indo-e5-small-v4`](https://huggingface.co/LazarusNLP/all-indo-e5-small-v4), [`madebyaris/rerank-indonesia`](https://huggingface.co/madebyaris/rerank-indonesia), [`Qwen/Qwen3-Reranker-0.6B`](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B), and [`google-research-datasets/tydiqa`](https://huggingface.co/datasets/google-research-datasets/tydiqa).
