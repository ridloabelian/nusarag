---
title: NusaRAG Semantic Search Playground
emoji: 🔍
colorFrom: indigo
colorTo: blue
sdk: static
pinned: false
license: apache-2.0
---

# 🔍 NusaRAG Playground · Client-Side 8K Indonesian Asymmetric RAG Search

100% client-side semantic search engine powered by **ONNX Runtime Web (`QUInt8` `mmBERT-small`)**, **Matryoshka `384d → 64d` dimension truncation**, **Web Crypto SHA-256 verification**, and the **Browser Cache API**. Queries stay strictly in your browser with zero server inference cost.

- **Stage-1 Matryoshka ONNX Embedder:** [`ridloabelian/nusarag-mmbert-embed-onnx`](https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx) (`MIT`)
- **Stage-2 Cross-Encoder Reranker:** [`ridloabelian/nusarag-qwen3-reranker-0.6b`](https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b) (`Apache-2.0`)
- **Clean-Room Multi-Register Benchmark:** [`ridloabelian/nusarag-bench`](https://huggingface.co/datasets/ridloabelian/nusarag-bench) (`Apache-2.0`)
