"""Deterministic offline tests for NusaRAG v1.0 cluster disjointness, registers, and 8K SOP traps."""

from __future__ import annotations

import collections
import random

import pytest

import nusarag
from nusarag.data_citizen import CITIZEN_CLUSTERS
from nusarag.data_public import PUBLIC_CLUSTERS
from nusarag.domains import (
    ALL_CLUSTERS,
    build_long_sop_document,
    format_standard_passage,
    synthesize_query,
)


def test_domains_registers_and_cluster_counts() -> None:
    assert len(nusarag.DOMAINS) == 8
    assert len(nusarag.REGISTERS) == 5
    assert len(ALL_CLUSTERS) == len(PUBLIC_CLUSTERS) + len(CITIZEN_CLUSTERS) == 96

    split_counts = collections.Counter(c["split_group"] for c in ALL_CLUSTERS)
    assert dict(split_counts) == {"train": 56, "validation": 16, "test": 24}

    domain_counts = collections.Counter(c["domain"] for c in ALL_CLUSTERS)
    assert set(domain_counts.keys()) == set(nusarag.DOMAINS)
    assert all(cnt == 12 for cnt in domain_counts.values())


def test_clusters_have_unique_ids_and_valid_rules() -> None:
    cluster_ids = [c["cluster_id"] for c in ALL_CLUSTERS]
    assert len(cluster_ids) == len(set(cluster_ids))

    rule_ids: list[str] = []
    for cluster in ALL_CLUSTERS:
        assert cluster["institution"]
        assert cluster["rules"]
        for rule in cluster["rules"]:
            assert rule["rule_id"]
            assert rule["title"]
            assert rule["formal_rule"]
            assert rule["scenarios"]
            rule_ids.append(rule["rule_id"])
    assert len(rule_ids) == len(set(rule_ids))


@pytest.mark.parametrize("register", nusarag.REGISTERS)
def test_synthesize_query_all_registers(register: str) -> None:
    scenario = "Apakah peserta JKN yang menunggak iuran bisa langsung mengaktifkan BPJS saat rawat inap darurat?"
    q1, meta1 = synthesize_query(scenario, register, random.Random(123), dialect_hint="jawa")
    q2, meta2 = synthesize_query(scenario, register, random.Random(123), dialect_hint="jawa")
    assert q1 == q2
    assert meta1 == meta2
    assert len(q1.strip()) >= 15

    if register == "regional_codemix":
        assert meta1["dialect"] == "jawa"
    elif register == "indo_english_urbantech":
        assert meta1["dialect"] == "id-en"
    elif register == "asr_phonetic_typo":
        assert meta1["dialect"] == "id-asr"
    else:
        assert meta1["dialect"] == "id"


def test_format_standard_passage_all_styles() -> None:
    cluster = ALL_CLUSTERS[0]
    rule = cluster["rules"][0]
    passages = [format_standard_passage(cluster, rule, seed) for seed in range(3)]
    assert len(set(passages)) == 3
    for p in passages:
        assert cluster["institution"] in p
        assert rule["title"] in p
        assert rule["formal_rule"] in p


def test_build_long_sop_document_places_evidence_past_token_512() -> None:
    cluster = ALL_CLUSTERS[0]
    rule = cluster["rules"][0]
    doc1, ev_word1 = build_long_sop_document(cluster, rule, seed_idx=42)
    doc2, ev_word2 = build_long_sop_document(cluster, rule, seed_idx=42)

    assert doc1 == doc2
    assert ev_word1 == ev_word2
    assert ev_word1 >= 600
    assert len(doc1.split()) >= 750

    words = doc1.split()
    tail_after_evidence = " ".join(words[ev_word1:])
    assert "Bagian III" in tail_after_evidence
    assert rule["formal_rule"] in tail_after_evidence
