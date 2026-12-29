#!/usr/bin/env python3
"""Compare a regenerated evaluation report with the committed one and with the
numbers printed in arXiv:2612.29724v1. Standard library only; called by run.sh.

Exit status 0 only if every metric and every per-query row matches the
committed evaluation/evaluation_report.json (latencies and API-usage fields
excluded) and every checked arXiv v1 number is reproduced.
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys

# Re-measured on every run, so never compared.
LATENCY_KEYS = {"hnsw_ms", "elapsed_ms", "mean_bipartite_hnsw_ms"}
# Describe how the committed run reached the Param-2 API (key, credits, cache
# hits); a cached re-run makes no API calls, so these legitimately differ.
API_USAGE_SECTIONS = {"model_compliance_audit"}
API_USAGE_INGEST_KEYS = {"embedder_mode"}
# On main (v3) the same graph also holds the JanSetu-4K catalogue, so its size
# differs from the arXiv v1 graph; compared only in --paper-commit mode.
GRAPH_SIZE_KEYS = {"nodes", "edges"}
METRIC_SECTIONS = (
    "retrieval_metrics",
    "abstention_metrics",
    "grievance_clustering_metrics",
    "mcp_dispatch_metrics",
)
ROW_SECTIONS = (("per_query", "qid"), ("ood_details", "qid"), ("mcp_dispatch_details", "mid"))

failures: list[str] = []


def check(label: str, got, want) -> None:
    ok = got == want
    if isinstance(want, dict) and isinstance(got, dict):
        # Long blocks: say how many values matched, or name the ones that differ.
        shown = f"{len(want)} values match" if ok else "differ in " + ", ".join(
            f"{k}: {got.get(k)!r} (expected {want.get(k)!r})"
            for k in sorted(set(got) | set(want)) if got.get(k) != want.get(k))
        print(f"  {'ok  ' if ok else 'FAIL'}  {label}: {shown}")
    else:
        print(f"  {'ok  ' if ok else 'FAIL'}  {label}: {got!r}" + ("" if ok else f" (expected {want!r})"))
    if not ok:
        failures.append(label)


def strip(d: dict, drop: set[str]) -> dict:
    return {k: v for k, v in d.items() if k not in drop}


def pct(n: int, d: int) -> float:
    return round(100.0 * n / d, 2)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mode", choices=("checkout", "paper"), required=True)
    ap.add_argument("--committed", required=True)
    ap.add_argument("--regenerated", required=True)
    ap.add_argument("--seed-vectors", required=True)
    args = ap.parse_args()

    with open(args.committed, encoding="utf-8") as f:
        want = json.load(f)
    with open(args.regenerated, encoding="utf-8") as f:
        got = json.load(f)

    print("Against the committed evaluation/evaluation_report.json:")
    unknown = set(want) - set(METRIC_SECTIONS) - {s for s, _ in ROW_SECTIONS} - API_USAGE_SECTIONS - {"ingest"}
    for section in sorted(unknown):
        check(f"section {section}", got.get(section), want[section])
    for section in METRIC_SECTIONS:
        check(section, strip(got.get(section, {}), LATENCY_KEYS), strip(want[section], LATENCY_KEYS))

    drop = LATENCY_KEYS | API_USAGE_INGEST_KEYS | (GRAPH_SIZE_KEYS if args.mode == "checkout" else set())
    g_ingest, w_ingest = got.get("ingest", {}), want["ingest"]
    check("ingest counts" + (" (graph size excluded on main)" if args.mode == "checkout" else ""),
          {k: g_ingest.get(k) for k in w_ingest if k not in drop},
          {k: v for k, v in w_ingest.items() if k not in drop})
    extra = sorted(set(g_ingest) - set(w_ingest))
    if extra:
        print(f"  info  ingest keys not in the committed report (not compared): {', '.join(extra)}")

    for section, key in ROW_SECTIONS:
        g_rows = [strip(r, LATENCY_KEYS) for r in got.get(section, [])]
        w_rows = [strip(r, LATENCY_KEYS) for r in want[section]]
        bad = [w.get(key) for g, w in zip(g_rows, w_rows) if g != w]
        if len(g_rows) != len(w_rows):
            bad.append(f"{len(g_rows)} rows instead of {len(w_rows)}")
        check(f"{section}: rows differing", bad, [])

    audit = got.get("model_compliance_audit", {})
    check("Param-2 texts sent to the API in this run", audit.get("network_texts_embedded"), 0)
    check("LLM / reranker / other-embedding calls in this run",
          [audit.get("llm_calls"), audit.get("reranker_calls"), audit.get("secondary_embedding_calls")], [0, 0, 0])

    # Recounted from the regenerated per-query rows, not read from the rounded metrics.
    pq, ood, mcp = got.get("per_query", []), got.get("ood_details", []), got.get("mcp_dispatch_details", [])
    traps = [r for r in pq if r.get("trap")]
    verb_traps = [r for r in mcp if r.get("expected_tool") == "ABSTAIN"]
    print("Against arXiv:2612.29724v1, Table 1, Param-2 (Conformal max floor) row:")
    check("Civic Flat (%)", pct(sum(r["passed_flat"] for r in pq), len(pq)), 86.49)
    check("Civic Graph (%)", pct(sum(r["passed_r1"] for r in pq), len(pq)), 100.0)
    check("Trap Flat (%)", pct(sum(r["passed_flat"] for r in traps), len(traps)), 66.67)
    check("Trap Graph (%)", pct(sum(r["passed_r1"] for r in traps), len(traps)), 100.0)
    check("Bipartite Joint (%)", pct(sum(r["passed_joint"] for r in mcp), len(mcp)), 100.0)
    print("Against arXiv:2612.29724v1, Table 1 footnote:")
    check("max OOD top-1 cosine", max(r["top1_cosine"] for r in ood), 0.7162)

    print("Against arXiv:2612.29724v1, Section 4 (the graph) and the evaluation counts:")
    gi = got.get("ingest", {})
    check("civic clauses", gi.get("clauses_loaded"), 21)
    check("SUPERSEDED_BY chains", gi.get("superseded_chains"), 6)
    check("grievances", gi.get("grievances_loaded"), 36)
    check("grievance clusters", got["grievance_clustering_metrics"]["discovered_clusters"], 6)
    check("SIMILAR_ISSUE edges", gi.get("cross_lingual_similarity_edges"), 90)
    check("MCP tool exemplars", gi.get("mcp_exemplars_loaded"), 30)
    check("MCP tools", gi.get("mcp_tools_loaded"), 6)
    check("MCP scope slots", gi.get("mcp_scope_slots_loaded"), 8)
    check("seed statutes", gi.get("legal_statutes_loaded"), 38)
    with gzip.open(args.seed_vectors, "rt", encoding="utf-8") as f:
        check("cached Param-2 vectors", len(json.load(f)), 254)
    check("language varieties", len(got["retrieval_metrics"]["languages_tested"]), 24)
    check("queries (in-domain + OOD + MCP)", len(pq) + len(ood) + len(mcp), 78)
    check("in-domain queries", len(pq), 37)
    check("supersession traps", len(traps), 12)
    check("OOD queries", len(ood), 13)
    check("MCP queries", len(mcp), 28)
    check("verb-frame OOD traps", len(verb_traps), 4)
    if args.mode == "paper":
        check("graph size (nodes, edges)", (gi.get("nodes"), gi.get("edges")), (278, 468))
    else:
        print(f"  skip  graph size (nodes, edges): {(gi.get('nodes'), gi.get('edges'))!r}; arXiv v1 reports "
              "(278, 468) for a95b0a8, main also loads the JanSetu-4K catalogue (./run.sh --paper-commit checks it)")

    civic_ms = [r["hnsw_ms"] for r in pq if "hnsw_ms" in r]
    mcp_ms = [r["hnsw_ms"] for r in mcp if "hnsw_ms" in r]
    print("Re-measured, not compared (they depend on the machine):")
    if civic_ms:
        print(f"  mean civic-search HNSW time {sum(civic_ms) / len(civic_ms):.3f} ms (paper: 0.227 ms HNSW+CSR)")
    if mcp_ms:
        print(f"  mean MCP-dispatch HNSW time {sum(mcp_ms) / len(mcp_ms):.3f} ms (paper: 1.489 ms)")

    if failures:
        print(f"MISMATCH: {len(failures)} check(s) failed: {', '.join(failures)}", file=sys.stderr)
        return 1
    print("OK: every metric and all 78 per-query rows match the committed report, "
          "and the arXiv v1 numbers above are reproduced.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
