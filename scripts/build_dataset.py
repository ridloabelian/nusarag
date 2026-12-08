#!/usr/bin/env python3
"""Clean-room deterministic dataset builder for ridloabelian/nusarag-bench.

Generates strictly cluster-disjoint TRAIN / VALIDATION / TEST splits covering
Asymmetric Multi-Register Indonesian RAG across 8 public & enterprise domains:
- train.jsonl (4,800 triplets)
- validation.jsonl (600 triplets)
- test_asymmetric_slang.jsonl (500 triplets: WA slang + ASR voice-note noise)
- test_regional_codemix.jsonl (500 triplets: Jawa/Sunda/Minang/Batak/Makassar + Indo-English)
- test_long_context_traps.jsonl (300 triplets: 850-950 word docs with answer strictly past token 512)
- corpus_test.jsonl (200 unique test documents: 72 target test rules + 128 hard domain distractors)
- demo_kb.json (120 clean test/demo passages for the client-side browser Space)
- dataset_audit.json (proving zero cluster/query/passage leakage and 0 real citizen PII)
"""

from __future__ import annotations

import hashlib
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from nusarag.domains import (  # noqa: E402
    ALL_CLUSTERS,
    build_long_sop_document,
    format_standard_passage,
    synthesize_query,
)

DIALECTS = ["jawa", "sunda", "minang", "batak_medan", "makassar_bugis"]

# Purely administrative/archival domain distractors un-queried by any test case,
# sharing realistic institution terminology to serve as challenging retrieval distractors.
_DISTRACTOR_TOPICS = [
    (
        "Standar Jam Operasional Loket Layanan Tatap Muka dan Antrean Online",
        "Loket pelayanan administrasi tatap muka beroperasi pada hari Senin hingga Kamis pukul 08.00–15.00 waktu setempat dan Jumat hingga pukul 15.30 dengan istirahat tengah hari satu jam. Pemohon dianjurkan memesan nomor antrean elektronik sehari sebelumnya agar kepadatan ruang tunggu tetap terkendali.",
    ),
    (
        "Prosedur Arsip Berita Acara Serah Terima Dokumen Internal Unit Layanan",
        "Setiap unit layanan daerah wajib membukukan berita acara penyerahan arsip tahunan ke bagian tata usaha arsip pusat dalam format digital terindeks paling lambat minggu kedua bulan Januari tahun anggaran berikutnya guna mendukung audit keterbukaan informasi publik.",
    ),
    (
        "Pemeliharaan Berkala Server Aplikasi Publik dan Jadwal Sinkronisasi Akhir Pekan",
        "Tim teknologi informasi instansi melaksanakan pemeliharaan rutin basis data portal layanan setiap malam minggu pukul 23.00 hingga 02.00 WIB; selama jendela pemeliharaan singkat berlangsung, pengajuan baru otomatis antre pada sistem dan diproses segera setelah jaringan normal kembali.",
    ),
    (
        "Pedoman Tata Naskah Dinas Surat Edaran dan Penomoran Kode Wilayah Kantor Cabang",
        "Penomoran surat keluar resmi kantor wilayah menggunakan kode indeks klasifikasi kearsipan nasional diikuti kode dua digit provinsi, empat digit kode kantor pelayanan kabupaten/kota, serta tahun penerbitan untuk menjamin ketelusuran arsip korespondensi dinas.",
    ),
    (
        "Standar Kenyamanan Ruang Laktasi, Kursi Roda, dan Loket Prioritas Lansia Disabilitas",
        "Setiap gedung kantor pelayanan publik wajib menyediakan jalur landai ramah kursi roda, ruang laktasi tertutup yang higienis bagi ibu menyusui, serta loket prioritas khusus lansia di atas 60 tahun, ibu hamil, dan penyandang disabilitas agar tidak berdiri mengantre lama.",
    ),
    (
        "Mekanisme Survei Indeks Kepuasan Masyarakat Triwulanan Pada Kanal Layanan",
        "Setelah menyelesaikan layanan pada loket maupun portal daring, masyarakat dapat mengisi kuesioner Indeks Kepuasan Masyarakat (IKM) berbasis kode QR tanpa memengaruhi status layanan yang diterima sebagai bahan evaluasi mutu kinerja triwulanan instansi.",
    ),
    (
        "Ketentuan Penggunaan Kop Surat Resmi dan Pencegahan Surat Tugas Palsu Mengatasnamakan Instansi",
        "Seluruh surat panggilan klarifikasi maupun pemberitahuan resmi instansi hanya dikirim melalui alamat surel berdomain resmi pemerintah atau pos tercatat lengkap dengan tanda tangan elektronik QR Code tersertifikasi BSrE, dan tidak pernah meminta transfer uang ke rekening pribadi.",
    ),
    (
        "Koordinasi Layanan Terpadu Mal Pelayanan Publik (MPP) Kabupaten dan Kota",
        "Selain di kantor cabang induk, berbagai layanan konsultasi dan verifikasi dokumen lintas instansi kini dipusatkan di konter Mal Pelayanan Publik (MPP) pemerintah daerah guna memangkas waktu tempuh warga dalam mengurus beberapa dokumen berbeda dalam satu kunjungan.",
    ),
]


def norm_text(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def pick_unique_query(
    scenario: str,
    register: str,
    rng: random.Random,
    seen_norm_queries: set[str],
    dialect_hint: str | None = None,
) -> tuple[str, dict[str, str]]:
    for attempt in range(80):
        q, meta = synthesize_query(scenario, register, rng, dialect_hint=dialect_hint)
        # If first pass collides due to repeated modifier selection, inject varied phrasing
        if norm_text(q) in seen_norm_queries:
            if attempt % 2 == 0:
                q = q.rstrip("?.! ") + rng.choice([
                    " mohon infonya ya?",
                    " kira2 gimana tuh?",
                    " bantu jelasin dong?",
                    " aturannya gmn?",
                    " apakah sah demikian?",
                    " tolong pencerahannya.",
                ])
            else:
                q = rng.choice(["Tanya dong, ", "Permisi, ", "Halo, ", "Info dong: "]) + q
        nq = norm_text(q)
        if nq not in seen_norm_queries:
            seen_norm_queries.add(nq)
            return q, meta
    raise RuntimeError(f"Could not produce unique query for scenario: {scenario[:60]}")


def build_rule_docs_for_train_val(clusters: list[dict[str, Any]], rng_seed: int) -> dict[str, dict[str, Any]]:
    """Build standard and long-context passage forms strictly for train/val rules."""
    docs: dict[str, dict[str, Any]] = {}
    for c_idx, cluster in enumerate(clusters):
        for r_idx, rule in enumerate(cluster["rules"]):
            std_text = format_standard_passage(cluster, rule, doc_style_seed=c_idx + r_idx)
            long_text, ev_word = build_long_sop_document(
                cluster, rule, seed_idx=rng_seed + c_idx * 31 + r_idx * 7
            )
            assert ev_word >= 540, f"Evidence too early ({ev_word}) in {rule['rule_id']}"
            docs[rule["rule_id"]] = {
                "cluster": cluster,
                "rule": rule,
                "std_text": std_text,
                "long_text": long_text,
                "long_word_count": len(long_text.split()),
                "evidence_word": ev_word,
            }
    return docs


def sample_train_or_val(
    split_name: str,
    clusters: list[dict[str, Any]],
    target_rows: int,
    seed: int,
    seen_norm_queries: set[str],
) -> list[dict[str, Any]]:
    rng = random.Random(seed)
    docs_map = build_rule_docs_for_train_val(clusters, rng_seed=seed * 13)
    registers = [
        "wa_slang_abbrev",
        "wa_slang_abbrev",
        "regional_codemix",
        "regional_codemix",
        "indo_english_urbantech",
        "asr_phonetic_typo",
        "formal_citizen",
    ]

    flat_rules: list[tuple[dict[str, Any], dict[str, Any], list[dict[str, Any]]]] = []
    for c in clusters:
        for idx, r in enumerate(c["rules"]):
            siblings = [sib for j, sib in enumerate(c["rules"]) if j != idx]
            flat_rules.append((c, r, siblings))

    rows: list[dict[str, Any]] = []
    for i in range(target_rows):
        cluster, rule, siblings = flat_rules[i % len(flat_rules)]
        hard_neg = siblings[(i // len(flat_rules) + rng.randint(0, 1)) % len(siblings)]
        scenario = rule["scenarios"][(i // len(flat_rules)) % len(rule["scenarios"])]
        reg = registers[(i + rng.randint(0, 2)) % len(registers)]
        dialect_hint = DIALECTS[i % len(DIALECTS)] if reg == "regional_codemix" else None

        q, qmeta = pick_unique_query(scenario, reg, rng, seen_norm_queries, dialect_hint=dialect_hint)
        use_long = (i % 5 == 0)  # 20% long-context documents (>= 850 words, answer past token 512)
        pos_entry = docs_map[rule["rule_id"]]
        neg_entry = docs_map[hard_neg["rule_id"]]

        if use_long:
            pos_id = f"{rule['rule_id']}__long"
            pos_text = pos_entry["long_text"]
            neg_id = f"{hard_neg['rule_id']}__long"
            neg_text = neg_entry["long_text"]
            ev_after = True
        else:
            pos_id = f"{rule['rule_id']}__std"
            pos_text = pos_entry["std_text"]
            neg_id = f"{hard_neg['rule_id']}__std"
            neg_text = neg_entry["std_text"]
            ev_after = False

        rows.append({
            "id": f"{split_name}-{i+1:05d}",
            "split": split_name,
            "domain": cluster["domain"],
            "cluster_id": cluster["cluster_id"],
            "register": reg,
            "dialect": qmeta["dialect"],
            "query": q,
            "pos_id": pos_id,
            "pos_title": rule["title"] if not use_long else f"{cluster['institution']} Manual",
            "pos_text": pos_text,
            "hard_neg_id": neg_id,
            "hard_neg_title": hard_neg["title"] if not use_long else f"{cluster['institution']} Manual",
            "hard_neg_text": neg_text,
            "is_long_context": use_long,
            "evidence_after_token_512": ev_after,
            "pos_word_count": len(pos_text.split()),
        })
    rng.shuffle(rows)
    return rows


def build_test_suites_and_corpus(
    test_clusters: list[dict[str, Any]],
    seen_norm_queries: set[str],
) -> tuple[
    list[dict[str, Any]],
    list[dict[str, Any]],
    list[dict[str, Any]],
    list[dict[str, Any]],
    list[dict[str, Any]],
]:
    """Build the 3 test suites + unified corpus_test (200 docs) + demo_kb (120 docs).

    Notice standard test suites target ONLY _te_01 and _te_02 rules (48 standard rules),
    while test_long_context_traps targets ONLY _te_03 rules (24 long-context rules).
    No rule exists in both short and long form inside corpus_test, eliminating dual-form
    length ambiguity during full-corpus evaluation.
    """
    rng = random.Random(2026120801)
    std_clusters = [c for c in test_clusters if not c["cluster_id"].endswith("_te_03")]
    long_clusters = [c for c in test_clusters if c["cluster_id"].endswith("_te_03")]
    assert len(std_clusters) == 16 and len(long_clusters) == 8

    corpus_docs: list[dict[str, Any]] = []
    rule_to_doc: dict[str, dict[str, Any]] = {}

    for idx, c in enumerate(std_clusters):
        for j, r in enumerate(c["rules"]):
            text = format_standard_passage(c, r, doc_style_seed=idx + j)
            doc = {
                "doc_id": r["rule_id"],
                "domain": c["domain"],
                "cluster_id": c["cluster_id"],
                "institution": c["institution"],
                "title": r["title"],
                "text": text,
                "is_long_context": False,
                "is_target_rule": True,
                "word_count": len(text.split()),
            }
            corpus_docs.append(doc)
            rule_to_doc[r["rule_id"]] = doc

    for idx, c in enumerate(long_clusters):
        for j, r in enumerate(c["rules"]):
            text, ev_word = build_long_sop_document(c, r, seed_idx=9000 + idx * 37 + j * 11)
            assert ev_word >= 600, f"Long test evidence at word {ev_word} < 600 in {r['rule_id']}"
            doc = {
                "doc_id": r["rule_id"],
                "domain": c["domain"],
                "cluster_id": c["cluster_id"],
                "institution": c["institution"],
                "title": f"Manual Operasional {c['institution']} ({c['domain']})",
                "text": text,
                "is_long_context": True,
                "is_target_rule": True,
                "word_count": len(text.split()),
            }
            corpus_docs.append(doc)
            rule_to_doc[r["rule_id"]] = doc

    # Add 128 unseen administrative domain distractors -> total 200 corpus documents
    dist_idx = 0
    domain_insts = {c["domain"]: c["institution"] for c in test_clusters}
    for domain, inst in sorted(domain_insts.items()):
        for k in range(16):
            base_title, base_body = _DISTRACTOR_TOPICS[k % len(_DISTRACTOR_TOPICS)]
            variant_tag = f"Seri Administrasi {domain[:4].upper()}-{k+1:02d}"
            fake_cluster = {"domain": domain, "institution": inst, "cluster_id": f"{domain}_dist_{k}"}
            fake_rule = {
                "rule_id": f"dist_{domain}_{k:02d}",
                "title": f"{base_title} ({variant_tag})",
                "formal_rule": (
                    f"{base_body} Kebijakan administratif khusus unit layanan {inst} "
                    f"seri {k+1:02d} hanya berlaku untuk pengelolaan arsip internal dan penjadwalan loket."
                ),
            }
            is_long = k >= 8
            if is_long:
                dtext, _ = build_long_sop_document(fake_cluster, fake_rule, seed_idx=50000 + dist_idx)
            else:
                dtext = format_standard_passage(fake_cluster, fake_rule, doc_style_seed=k)
            corpus_docs.append({
                "doc_id": fake_rule["rule_id"],
                "domain": domain,
                "cluster_id": fake_cluster["cluster_id"],
                "institution": inst,
                "title": fake_rule["title"] if not is_long else f"Manual Operasional {inst}",
                "text": dtext,
                "is_long_context": is_long,
                "is_target_rule": False,
                "word_count": len(dtext.split()),
            })
            dist_idx += 1

    assert len(corpus_docs) == 200, f"Expected 200 corpus docs, got {len(corpus_docs)}"

    def gen_test_suite(
        split_name: str,
        clusters: list[dict[str, Any]],
        n_rows: int,
        regs: list[str],
        is_long: bool,
    ) -> list[dict[str, Any]]:
        flat: list[tuple[dict[str, Any], dict[str, Any], list[dict[str, Any]]]] = []
        for c in clusters:
            for j, r in enumerate(c["rules"]):
                flat.append((c, r, [sib for s_j, sib in enumerate(c["rules"]) if s_j != j]))
        out: list[dict[str, Any]] = []
        for i in range(n_rows):
            c, r, siblings = flat[i % len(flat)]
            hn = siblings[(i // len(flat)) % len(siblings)]
            scenario = r["scenarios"][(i // len(flat)) % len(r["scenarios"])]
            reg = regs[i % len(regs)]
            dialect_hint = DIALECTS[(i // 2 + rng.randint(0, 4)) % len(DIALECTS)] if reg == "regional_codemix" else None
            q, qmeta = pick_unique_query(scenario, reg, rng, seen_norm_queries, dialect_hint=dialect_hint)
            pos_doc = rule_to_doc[r["rule_id"]]
            neg_doc = rule_to_doc[hn["rule_id"]]
            out.append({
                "id": f"{split_name}-{i+1:05d}",
                "split": split_name,
                "domain": c["domain"],
                "cluster_id": c["cluster_id"],
                "register": reg,
                "dialect": qmeta["dialect"],
                "query": q,
                "pos_id": pos_doc["doc_id"],
                "pos_title": pos_doc["title"],
                "pos_text": pos_doc["text"],
                "hard_neg_id": neg_doc["doc_id"],
                "hard_neg_title": neg_doc["title"],
                "hard_neg_text": neg_doc["text"],
                "is_long_context": is_long,
                "evidence_after_token_512": is_long,
                "pos_word_count": pos_doc["word_count"],
            })
        rng.shuffle(out)
        return out

    test_slang = gen_test_suite(
        "test_asymmetric_slang",
        std_clusters,
        500,
        ["wa_slang_abbrev", "wa_slang_abbrev", "asr_phonetic_typo"],
        is_long=False,
    )
    test_regional = gen_test_suite(
        "test_regional_codemix",
        std_clusters,
        500,
        ["regional_codemix", "regional_codemix", "indo_english_urbantech"],
        is_long=False,
    )
    test_long = gen_test_suite(
        "test_long_context_traps",
        long_clusters,
        300,
        ["wa_slang_abbrev", "regional_codemix", "indo_english_urbantech", "asr_phonetic_typo", "formal_citizen"],
        is_long=True,
    )

    # 120-document balanced Browser Space KB: all 72 test target rules + 48 distractors (6 per domain)
    target_docs = [d for d in corpus_docs if d["is_target_rule"]]
    dist_by_domain: dict[str, list[dict[str, Any]]] = {}
    for d in corpus_docs:
        if not d["is_target_rule"]:
            dist_by_domain.setdefault(d["domain"], []).append(d)
    demo_kb: list[dict[str, Any]] = list(target_docs)
    for dom in sorted(dist_by_domain.keys()):
        demo_kb.extend(dist_by_domain[dom][:6])
    assert len(demo_kb) == 120, f"Expected 120 demo_kb docs, got {len(demo_kb)}"

    return test_slang, test_regional, test_long, corpus_docs, demo_kb


def main() -> None:
    out_dir = PROJECT_ROOT / "data" / "nusarag_bench"
    art_dir = PROJECT_ROOT / "artifacts" / "nusarag_bench"
    out_dir.mkdir(parents=True, exist_ok=True)
    art_dir.mkdir(parents=True, exist_ok=True)

    train_clusters = [c for c in ALL_CLUSTERS if c["split_group"] == "train"]
    val_clusters = [c for c in ALL_CLUSTERS if c["split_group"] == "validation"]
    test_clusters = [c for c in ALL_CLUSTERS if c["split_group"] == "test"]
    assert len(train_clusters) == 56 and len(val_clusters) == 16 and len(test_clusters) == 24

    seen_norm_queries: set[str] = set()
    train_rows = sample_train_or_val("train", train_clusters, 4800, seed=20261208, seen_norm_queries=seen_norm_queries)
    val_rows = sample_train_or_val("validation", val_clusters, 600, seed=20261209, seen_norm_queries=seen_norm_queries)
    test_slang, test_regional, test_long, corpus_test, demo_kb = build_test_suites_and_corpus(
        test_clusters, seen_norm_queries
    )

    # Zero-leakage cross-split checks
    tr_clusters = {r["cluster_id"] for r in train_rows}
    va_clusters = {r["cluster_id"] for r in val_rows}
    te_clusters = {r["cluster_id"] for r in test_slang + test_regional + test_long}
    cluster_overlap = len(tr_clusters & va_clusters) + len(tr_clusters & te_clusters) + len(va_clusters & te_clusters)

    tr_q = {norm_text(r["query"]) for r in train_rows}
    va_q = {norm_text(r["query"]) for r in val_rows}
    te_q = {norm_text(r["query"]) for r in test_slang + test_regional + test_long}
    norm_q_overlap = len(tr_q & va_q) + len(tr_q & te_q) + len(va_q & te_q)

    tr_raw_q = {r["query"] for r in train_rows}
    va_raw_q = {r["query"] for r in val_rows}
    te_raw_q = {r["query"] for r in test_slang + test_regional + test_long}
    exact_q_overlap = len(tr_raw_q & va_raw_q) + len(tr_raw_q & te_raw_q) + len(va_raw_q & te_raw_q)

    tr_p = {r["pos_text"] for r in train_rows} | {r["hard_neg_text"] for r in train_rows}
    va_p = {r["pos_text"] for r in val_rows} | {r["hard_neg_text"] for r in val_rows}
    te_p = {d["text"] for d in corpus_test}
    exact_p_overlap = len(tr_p & va_p) + len(tr_p & te_p) + len(va_p & te_p)

    # Verify zero synthetic 16-digit NIK or real phone PII leaks
    pii_re = re.compile(r"\b\d{16}\b|\+628\d{8,11}\b")
    real_pii_hits = 0
    for r in train_rows + val_rows + test_slang + test_regional + test_long:
        if pii_re.search(r["query"]) or pii_re.search(r["pos_text"]):
            real_pii_hits += 1

    assert cluster_overlap == 0, f"Cluster overlap: {cluster_overlap}"
    assert exact_q_overlap == 0, f"Exact query overlap: {exact_q_overlap}"
    assert norm_q_overlap == 0, f"Normalized query overlap: {norm_q_overlap}"
    assert exact_p_overlap == 0, f"Exact passage overlap: {exact_p_overlap}"
    assert real_pii_hits == 0, f"Potential PII match count: {real_pii_hits}"
    assert len(seen_norm_queries) == (4800 + 600 + 500 + 500 + 300)

    splits_map = {
        "train.jsonl": train_rows,
        "validation.jsonl": val_rows,
        "test_asymmetric_slang.jsonl": test_slang,
        "test_regional_codemix.jsonl": test_regional,
        "test_long_context_traps.jsonl": test_long,
        "corpus_test.jsonl": corpus_test,
    }
    for fname, items in splits_map.items():
        text_blob = "\n".join(json.dumps(x, ensure_ascii=False) for x in items) + "\n"
        (out_dir / fname).write_text(text_blob, encoding="utf-8")
        (art_dir / fname).write_text(text_blob, encoding="utf-8")

    kb_blob = json.dumps(demo_kb, ensure_ascii=False, indent=2) + "\n"
    (out_dir / "demo_kb.json").write_text(kb_blob, encoding="utf-8")

    audit = {
        "dataset_id": "ridloabelian/nusarag-bench",
        "version": "1.0.0",
        "license": "apache-2.0",
        "domains_count": 8,
        "clusters_partition": {"train": len(train_clusters), "validation": len(val_clusters), "test": len(test_clusters)},
        "split_counts": {k.removesuffix(".jsonl"): len(v) for k, v in splits_map.items()},
        "total_triplets": 4800 + 600 + 500 + 500 + 300,
        "unique_normalized_queries": len(seen_norm_queries),
        "demo_kb_docs": len(demo_kb),
        "long_context_stats": {
            "train_long_rows": sum(1 for r in train_rows if r["is_long_context"]),
            "val_long_rows": sum(1 for r in val_rows if r["is_long_context"]),
            "test_long_rows": len(test_long),
            "test_long_min_words": min(r["pos_word_count"] for r in test_long),
            "test_long_max_words": max(r["pos_word_count"] for r in test_long),
        },
        "register_distribution_train": dict(Counter(r["register"] for r in train_rows)),
        "zero_leakage_checks": {
            "cluster_overlap": cluster_overlap,
            "exact_query_overlap": exact_q_overlap,
            "normalized_query_overlap": norm_q_overlap,
            "exact_passage_overlap": exact_p_overlap,
            "real_citizen_pii_count": real_pii_hits,
        },
    }
    audit_blob = json.dumps(audit, ensure_ascii=False, indent=2) + "\n"
    (out_dir / "dataset_audit.json").write_text(audit_blob, encoding="utf-8")
    (art_dir / "dataset_audit.json").write_text(audit_blob, encoding="utf-8")
    print(audit_blob)


if __name__ == "__main__":
    main()
