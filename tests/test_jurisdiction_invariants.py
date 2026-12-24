#!/usr/bin/env python3
"""Regression & Invariant Suite for Issue #16:
  1. Explicit `jurisdiction` metadata on all 21 seed clauses & `:CivicClause` graph nodes (`5,970` nodes / `9,854` edges preserved).
  2. Zero cross-state leaks across all 144 locked `scheme_queries` (`eval_4k_queries.json`) on BOTH `POST /api/search` and `POST /api/search-catalog`.
  3. Female-cue & widow-pension specificity ranking (`M035` & `M111` rank `MYS:ignwpstn` or `MYS:dwps` at `#1`, never `MYS:pfjf` Journalist Pension or `CL-MAHA-LADKIBAHIN-2024`).
  4. Primary `search_civic_knowledge` (2,048-d `Param-2` path) blocks out-of-state seed clauses while preserving 100% accuracy on all 37 ID + 13 OOD Tier-1 `eval_benchmark.json` queries.
  5. All 4 `4,693 myScheme Live` UI chips + `:SUPERSEDED_BY` amendment rescue + OOD conformal abstention chips return state-valid, domain-accurate top-1 cards, and the Tamil Nadu Widow Pension UI chip demonstrates a true `jurisdiction_collision_rescued: True` rescue.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import re
from typing import Any
from unittest.mock import patch

from fastapi.testclient import TestClient
import pytest

os.environ["JANSETU_RATE_LIMIT_PER_MIN"] = "5000"
os.environ.setdefault("JANSETU_SAMYAMA_URL", "http://127.0.0.1:18085")

import app as jansetu_app
from jansetu.catalog_4k import CATALOG_4K
from jansetu.ui_template import UI_HTML

ROOT_DIR = Path(__file__).resolve().parents[1]
CORPUS_PATH = ROOT_DIR / "data" / "india_civic_corpus.json"
EVAL_4K_PATH = ROOT_DIR / "data" / "eval_4k_queries.json"
EVAL_TIER1_PATH = ROOT_DIR / "data" / "eval_benchmark.json"


@pytest.fixture(scope="module")
def live_client() -> TestClient:
    jansetu_app._RATE_LIMIT_PER_MIN = 5000
    jansetu_app._RATE_BUCKETS.clear()
    CATALOG_4K.ensure_data_loaded()
    st = jansetu_app.engine.status()
    nodes = int(st.get("storage", {}).get("nodes", 0))
    has_jur = jansetu_app.engine.cypher(
        "MATCH (c:CivicClause) WHERE c.jurisdiction IS NOT NULL RETURN count(c)"
    )["records"][0][0]
    if nodes < 5900 or int(has_jur) < 21:
        jansetu_app.engine.ingest_corpus()
    return TestClient(jansetu_app.app)


def test_seed_corpus_and_graph_nodes_have_explicit_jurisdiction(live_client: TestClient) -> None:
    corpus = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
    clauses = corpus["clauses"]
    assert len(clauses) == 21
    jurs = [c.get("jurisdiction") for c in clauses]
    assert all(j in ("Central", "Maharashtra", "Tamil Nadu") for j in jurs), f"Missing/invalid seed jurisdictions: {jurs}"
    assert jurs.count("Maharashtra") == 3
    assert jurs.count("Tamil Nadu") == 1
    assert jurs.count("Central") == 17

    # Verify :CivicClause nodes inside Samyama Graph carry matching jurisdiction without altering 5,970 / 9,854 topology
    rows = jansetu_app.engine.cypher(
        "MATCH (c:CivicClause) RETURN c.clause_id, c.jurisdiction ORDER BY c.clause_id"
    )["records"]
    assert len(rows) == 21
    by_cid = {c["clause_id"]: c["jurisdiction"] for c in clauses}
    for cid, node_jur in rows:
        assert node_jur == by_cid[cid], f"Node {cid} jurisdiction {node_jur!r} != {by_cid[cid]!r}"

    st = jansetu_app.engine.status()
    assert int(st["storage"]["nodes"]) == 5970
    assert int(st["storage"]["edges"]) == 9854


def test_zero_cross_state_leaks_across_all_144_eval_4k_queries(live_client: TestClient) -> None:
    corpus = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
    seed_jur_by_id = {c["clause_id"]: c.get("jurisdiction") for c in corpus["clauses"]}
    scheme_jur_by_id = {s["scheme_id"]: s["jurisdiction"] for s in CATALOG_4K.schemes}

    eval_4k = json.loads(EVAL_4K_PATH.read_text(encoding="utf-8"))
    scheme_queries = eval_4k["scheme_queries"]
    assert len(scheme_queries) == 144

    search_leaks: list[str] = []
    catalog_leaks: list[str] = []

    for q in scheme_queries:
        qid = q["qid"]
        c_state = q["citizen_state"]
        valid_jurs = {"Central", c_state}

        # 1. POST /api/search-catalog
        rc = live_client.post("/api/search-catalog", json={"query": q["query"], "top_k": 5})
        assert rc.status_code == 200, f"{qid} /api/search-catalog failed: {rc.text}"
        dc = rc.json()
        if not dc.get("abstained") and dc.get("results"):
            top_jur = dc["results"][0]["jurisdiction"]
            if top_jur not in valid_jurs:
                catalog_leaks.append(f"{qid} ({c_state}): top1={dc['results'][0]['scheme_id']} ({top_jur})")

        # 2. POST /api/search (Tab 1 UI endpoint!)
        rs = live_client.post("/api/search", json={"query": q["query"], "top_k": 3})
        assert rs.status_code == 200, f"{qid} /api/search failed: {rs.text}"
        ds = rs.json()
        if not ds.get("abstained") and ds.get("results"):
            for rank_idx, card in enumerate(ds["results"]):
                cid = card["clause_id"]
                if cid.startswith("CL-"):
                    c_jur = seed_jur_by_id.get(cid)
                    # Out-of-state seed clauses must NEVER appear on any state query
                    if c_state != "Central" and c_jur != c_state:
                        search_leaks.append(f"{qid} ({c_state}) rank#{rank_idx+1} leaked seed {cid} ({c_jur})")
                elif rank_idx == 0 and cid.startswith("MYS:"):
                    m_jur = scheme_jur_by_id.get(cid)
                    if m_jur not in valid_jurs:
                        search_leaks.append(f"{qid} ({c_state}) rank#1 leaked myScheme {cid} ({m_jur})")

        # Specific check on M035 & M111 (Tamil Nadu Widow Pension queries)
        if qid in ("M035", "M111"):
            assert ds["abstained"] is False
            top1_search_id = ds["results"][0]["clause_id"]
            top1_cat_id = dc["results"][0]["scheme_id"]
            assert top1_search_id in ("MYS:ignwpstn", "MYS:dwps"), (
                f"{qid} /api/search expected TN widow pension (MYS:ignwpstn or MYS:dwps), got {top1_search_id}"
            )
            assert top1_cat_id in ("MYS:ignwpstn", "MYS:dwps"), (
                f"{qid} /api/search-catalog expected TN widow pension (MYS:ignwpstn or MYS:dwps), got {top1_cat_id}"
            )

    assert not catalog_leaks, f"Cross-state leaks on /api/search-catalog: {catalog_leaks}"
    assert not search_leaks, f"Cross-state/seed leaks on /api/search ({len(search_leaks)}): {search_leaks[:15]}"


def test_primary_param2_search_civic_knowledge_blocks_cross_state_seed_and_preserves_tier1(live_client: TestClient) -> None:
    # 1. Verify all 37 ID + 13 OOD Tier-1 Param-2 benchmark queries remain 100% accurate
    tier1 = json.loads(EVAL_TIER1_PATH.read_text(encoding="utf-8"))
    for q in tier1["in_domain_queries"]:
        qid = q.get("qid") or q.get("id")
        exp = q.get("expected_clause") or q.get("expected_active_clause")
        out = jansetu_app.engine.search_civic_knowledge(q["query"], top_k=3)
        assert out["abstained"] is False, f"Tier-1 ID query {qid} falsely abstained!"
        assert out["results"][0]["clause_id"] == exp, (
            f"Tier-1 ID query {qid} expected {exp}, got {out['results'][0]['clause_id']}"
        )
    for oq in tier1["out_of_domain_queries"]:
        oid = oq.get("qid") or oq.get("id")
        out = jansetu_app.engine.search_civic_knowledge(oq["query"], top_k=3)
        assert out["abstained"] is True, f"Tier-1 OOD query {oid} failed to abstain!"

    # 2. Adversarially mock Param-2 returning CL-MAHA-LADKIBAHIN-2024's exact 2,048-d embedding on a Tamil Nadu query
    maha_vec = jansetu_app.engine.cypher(
        "MATCH (c:CivicClause {clause_id: 'CL-MAHA-LADKIBAHIN-2024'}) RETURN c.embedding"
    )["records"][0][0]
    tn_query = "தமிழ்நாட்டில் கணவரை இழந்த ஏழை விதவைப் பெண்களுக்கு மாதாந்திர ஓய்வூதியம் வழங்கும் திட்டம் எது?"
    with patch.object(jansetu_app.engine.embedder, "embed_texts", return_value=[maha_vec]):
        adv_out = jansetu_app.engine.search_civic_knowledge(tn_query, top_k=3)
    returned_ids = [r["clause_id"] for r in adv_out.get("results", [])]
    assert "CL-MAHA-LADKIBAHIN-2024" not in returned_ids, f"Primary search leaked Maharashtra clause on TN query: {returned_ids}"
    assert "CL-MAHAGIRL-2024-100PCT" not in returned_ids


def test_ui_4k_chips_amendment_rescue_and_ood_abstention(live_client: TestClient) -> None:
    # Extract the 4 live 4,693 myScheme chips directly from UI_HTML so UI & test never diverge
    m = re.search(r"4,693 myScheme Live.*?</div>", UI_HTML, flags=re.DOTALL)
    assert m is not None, "Could not locate '4,693 myScheme Live' chip group in UI_HTML"
    live_4k_chips = re.findall(r"setQ\('([^']+)'\)", m.group(0))
    assert len(live_4k_chips) == 4, f"Expected 4 myScheme Live chips, got {len(live_4k_chips)}"

    # Chip 1: Tamil Nadu Widow Pension -> must return TN Widow Pension AND demonstrate genuine jurisdiction_collision_rescued!
    r_tn = live_client.post("/api/search", json={"query": live_4k_chips[0], "top_k": 3}).json()
    assert r_tn["abstained"] is False
    assert r_tn["detected_jurisdiction"] == "Tamil Nadu"
    assert r_tn["results"][0]["clause_id"] in ("MYS:ignwpstn", "MYS:dwps"), f"Unexpected TN top-1: {r_tn['results'][0]}"
    assert r_tn["jurisdiction_collision_rescued"] is True, (
        f"Expected TN Widow Pension UI chip to demonstrate jurisdiction_collision_rescued=True, got flat_top1={r_tn.get('flat_vector_top1_details')}"
    )
    assert r_tn["flat_vector_top1_details"]["jurisdiction"] not in ("Tamil Nadu", "Central")

    # Chip 2: Gujarat Tractor Subsidy -> Gujarat agricultural mechanization / tractor scheme
    r_gj = live_client.post("/api/search", json={"query": live_4k_chips[1], "top_k": 3}).json()
    assert r_gj["abstained"] is False
    assert r_gj["detected_jurisdiction"] == "Gujarat"
    assert r_gj["results"][0]["clause_id"] in ("MYS:afphfe", "MYS:agr50s-apt", "MYS:mmams", "MYS:kpyg")
    assert "Gujarat" in r_gj["results"][0]["title"]

    # Chip 3: West Bengal Disability Pension -> West Bengal Manabik / Disability Pension
    r_wb = live_client.post("/api/search", json={"query": live_4k_chips[2], "top_k": 3}).json()
    assert r_wb["abstained"] is False
    assert r_wb["detected_jurisdiction"] == "West Bengal"
    assert r_wb["results"][0]["clause_id"] in ("MYS:ms", "MYS:dpwb")
    assert "West Bengal" in r_wb["results"][0]["title"]

    # Chip 4: Odisha KALIA Scheme -> MYS:kalia
    r_od = live_client.post("/api/search", json={"query": live_4k_chips[3], "top_k": 3}).json()
    assert r_od["abstained"] is False
    assert r_od["detected_jurisdiction"] == "Odisha"
    assert r_od["results"][0]["clause_id"] == "MYS:kalia"

    # Supersession trap chip (Hindi 73-yr Ayushman)
    r_sup = live_client.post(
        "/api/search",
        json={"query": "मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?"},
    ).json()
    assert r_sup["abstained"] is False
    assert r_sup["supersession_rescued_top1"] is True
    assert r_sup["results"][0]["clause_id"] == "CL-PMJAY-2024-70PLUS"

    # OOD conformal abstention chip (Hindi Biryani Recipe)
    r_ood = live_client.post(
        "/api/search",
        json={"query": "हैदराबादी दम बिरयानी और पनीर बटर मसाला घर पर बनाने की सबसे आसान रेसिपी क्या है?"},
    ).json()
    assert r_ood["abstained"] is True
    assert r_ood["results"] == []
