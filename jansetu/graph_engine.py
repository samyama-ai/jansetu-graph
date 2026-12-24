#!/usr/bin/env python3
"""Samyama Graph v1.18.0 (Pure-Rust HNSW + CSR Property Graph) Backend for JanSetu-Graph.

Implements three zero-LLM graph-vector intelligence pipelines over `Param 2 Embedding` vectors:
  1. Cross-Lingual Civic Clause Search + Deterministic `:SUPERSEDED_BY` Amendment Graph Walk
  2. Calibrated 2-Signal `"No Good Answer"` Geometric + Topological Abstention Gate
  3. Cross-Lingual Grievance Clustering (`:SIMILAR_ISSUE` kNN subgraph + `algo.pageRank()` medoid headline)
"""

from __future__ import annotations

from collections import defaultdict
import json
import math
import os
from pathlib import Path
import time
from typing import Any
import urllib.error
import urllib.request

from jansetu.catalog_4k import CATALOG_4K, extract_query_constraints
from jansetu.embedder import Param2EmbedClient
from jansetu.mcp_router import (
    dispatch_indic_query_to_mcp,
    execute_mcp_tool,
    handle_mcp_jsonrpc,
    ingest_mcp_catalog,
    list_mcp_tools_spec,
)

ROOT_DIR = Path(__file__).resolve().parents[1]
CORPUS_JSON = ROOT_DIR / "data" / "india_civic_corpus.json"


class SamyamaCivicGraphEngine:
    def __init__(
        self,
        samyama_url: str | None = None,
        graph_name: str = "default",
        embedder: Param2EmbedClient | None = None,
    ) -> None:
        # Use isolated JANSETU_SAMYAMA_URL (127.0.0.1:18085) so global VM SAMYAMA_URL is never touched or wiped
        self.samyama_url = (
            samyama_url
            or os.environ.get("JANSETU_SAMYAMA_URL")
            or "http://127.0.0.1:18085"
        ).rstrip("/")
        self.graph_name = graph_name
        self.embedder = embedder or Param2EmbedClient()
        self.vector_dim: int | None = None

    def status(self) -> dict[str, Any]:
        req = urllib.request.Request(f"{self.samyama_url}/api/status", headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def cypher(self, query: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        payload: dict[str, Any] = {"query": query, "graph": self.graph_name}
        if params:
            payload["params"] = params
        req = urllib.request.Request(
            f"{self.samyama_url}/api/query",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60.0) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Samyama Cypher error ({exc.code}) on {query[:90]!r}: {raw[:360]}") from exc

    def ingest_corpus(
        self,
        corpus_path: Path = CORPUS_JSON,
        grievance_sim_threshold: float | None = None,
    ) -> dict[str, Any]:
        t0 = time.perf_counter()
        corpus = json.loads(corpus_path.read_text(encoding="utf-8"))
        clauses = corpus["clauses"]
        grievances = corpus["grievances"]

        # Reset clean store inside isolated Samyama instance
        self.cypher("MATCH (n) DETACH DELETE n")

        # 1. Embed clauses via Param 2 Embedding (single batched call!)
        clause_embed_inputs = [
            f"{c['scheme_name']} | {c['title']}\n{c['text']}\n{c.get('keywords_multilingual', '')}"
            for c in clauses
        ]
        clause_vecs = self.embedder.embed_texts(clause_embed_inputs, purpose="ingest_civic_clauses")
        self.vector_dim = len(clause_vecs[0])

        # 2. Embed grievances via Param 2 Embedding (single batched call!)
        griev_texts = [g["text"] for g in grievances]
        griev_vecs = self.embedder.embed_texts(griev_texts, purpose="ingest_citizen_grievances")

        # 3. Create native Rust HNSW vector indexes inside Samyama Graph
        for idx_q in [
            f"CREATE VECTOR INDEX civic_clause_hnsw FOR (c:CivicClause) ON (c.embedding) OPTIONS {{dimensions: {self.vector_dim}}}",
            f"CREATE VECTOR INDEX grievance_hnsw FOR (g:Grievance) ON (g.embedding) OPTIONS {{dimensions: {self.vector_dim}}}",
        ]:
            try:
                self.cypher(idx_q)
            except RuntimeError as e:
                if "already exists" not in str(e).lower():
                    raise

        # 4. Load Schemes, Authorities, RequiredDocs, Clauses, and :SUPERSEDED_BY lineage edges
        clause_rows = []
        for c, v in zip(clauses, clause_vecs):
            cid = c["clause_id"]
            c_jur = c.get("jurisdiction") or (
                "Maharashtra" if "MAHA" in cid else ("Tamil Nadu" if "TN-" in cid else "Central")
            )
            clause_rows.append({
                "clause_id": cid,
                "scheme_id": c["scheme_id"],
                "scheme_name": c["scheme_name"],
                "domain": c["domain"],
                "jurisdiction": c_jur,
                "authority": c["authority"],
                "year": int(c["year"]),
                "status": c["status"],
                "superseded_by": c["superseded_by"],
                "language": c["language"],
                "title": c["title"],
                "text": c["text"],
                "highlight_span": c["highlight_span"],
                "required_docs": c["required_docs"],
                "embedding": v,
            })

        self.cypher(
            """UNWIND $rows AS r
               MERGE (s:Scheme {scheme_id: r.scheme_id})
               SET s.name = r.scheme_name, s.domain = r.domain, s.jurisdiction = r.jurisdiction
               MERGE (a:Authority {name: r.authority})
               CREATE (c:CivicClause {
                   clause_id: r.clause_id,
                   title: r.title,
                   text: r.text,
                   highlight_span: r.highlight_span,
                   year: r.year,
                   status: r.status,
                   domain: r.domain,
                   jurisdiction: r.jurisdiction,
                   language: r.language,
                   scheme_name: r.scheme_name,
                   authority_name: r.authority,
                   embedding: r.embedding
               })
               CREATE (c)-[:PART_OF_SCHEME]->(s)
               CREATE (c)-[:ISSUED_BY]->(a)""",
            {"rows": clause_rows},
        )

        # Verify HNSW index dimension matches current embedder dimension (guards smoke 256-d -> Param-2 cutover)
        try:
            self.cypher(
                "CALL db.index.vector.queryNodes('CivicClause', 'embedding', $v, 1) YIELD node, score RETURN score",
                {"v": clause_vecs[0]},
            )
        except RuntimeError as exc:
            if "dimension mismatch" in str(exc).lower():
                raise RuntimeError(
                    f"Samyama HNSW index dimension mismatch after switching embedding modes (current vector_dim={self.vector_dim}). "
                    "Recreate a fresh Samyama container via `./scripts/cutover_6pm_live.sh` (or `docker rm -f samyama-jansetu`)."
                ) from exc
            raise

        # Attach RequiredDoc vertices
        doc_links = [
            {"clause_id": c["clause_id"], "doc": d}
            for c in clauses
            for d in c.get("required_docs", [])
        ]
        self.cypher(
            """UNWIND $links AS lk
               MATCH (c:CivicClause {clause_id: lk.clause_id})
               MERGE (d:RequiredDoc {name: lk.doc})
               CREATE (c)-[:REQUIRES_DOCUMENT]->(d)""",
            {"links": doc_links},
        )

        # Attach deterministic :SUPERSEDED_BY amendment lineage edges
        sup_links = [
            {"old_id": c["clause_id"], "new_id": c["superseded_by"], "year": int(c["year"])}
            for c in clauses
            if c.get("superseded_by")
        ]
        if sup_links:
            self.cypher(
                """UNWIND $sups AS sp
                   MATCH (old_c:CivicClause {clause_id: sp.old_id})
                   MATCH (new_c:CivicClause {clause_id: sp.new_id})
                   CREATE (old_c)-[:SUPERSEDED_BY {from_year: sp.year}]->(new_c)""",
                {"sups": sup_links},
            )

        # 5. Load multilingual Citizen Grievances into Samyama Graph
        griev_rows = [
            {
                "gid": g["gid"],
                "lang": g["lang"],
                "district": g["district"],
                "text": g["text"],
                "true_cluster": g.get("true_cluster", ""),
                "embedding": v,
            }
            for g, v in zip(grievances, griev_vecs)
        ]
        self.cypher(
            """UNWIND $rows AS r
               CREATE (g:Grievance {
                   gid: r.gid,
                   lang: r.lang,
                   district: r.district,
                   text: r.text,
                   true_cluster: r.true_cluster,
                   embedding: r.embedding
               })""",
            {"rows": griev_rows},
        )

        # 6. Wire cross-lingual :SIMILAR_ISSUE edges via Reciprocal Mutual-kNN + Z-Score Gating
        # Scale-free across any embedding space (works seamlessly when Param 2 Embedding plugs in at 6pm!)
        top_nbrs: dict[str, dict[str, float]] = {}
        min_edge_score = grievance_sim_threshold if grievance_sim_threshold is not None else 0.72
        for g, gv in zip(grievances, griev_vecs):
            nn = self.cypher(
                "CALL db.index.vector.queryNodes('Grievance', 'embedding', $v, 14) YIELD node, score "
                "RETURN node.gid, score",
                {"v": gv},
            )["records"]
            other = [(nid, float(sc)) for nid, sc in nn if nid != g["gid"]]
            tail_sc = [sc for _, sc in other[6:]] or [0.5]
            mu_l = sum(tail_sc) / len(tail_sc)
            sd_l = math.sqrt(sum((x - mu_l) ** 2 for x in tail_sc) / len(tail_sc))
            z_cut = mu_l + max(0.055, 1.65 * sd_l)
            eff_cut = max(min_edge_score, z_cut)
            top_nbrs[g["gid"]] = {
                nid: sc for nid, sc in other[:6] if sc >= eff_cut
            }

        sim_edges = []
        seen_pairs: set[tuple[str, str]] = set()
        for gid_a, nbr_map in top_nbrs.items():
            for gid_b, sc_ab in nbr_map.items():
                # Require reciprocal mutual-kNN agreement to prevent single-link chaining across clusters
                if gid_a in top_nbrs.get(gid_b, {}):
                    pair = tuple(sorted((gid_a, gid_b)))
                    if pair not in seen_pairs:
                        seen_pairs.add(pair)
                        sim_edges.append({"a": pair[0], "b": pair[1], "cosine": round(sc_ab, 4)})

        if sim_edges:
            self.cypher(
                """UNWIND $edges AS e
                   MATCH (g1:Grievance {gid: e.a}), (g2:Grievance {gid: e.b})
                   CREATE (g1)-[:SIMILAR_ISSUE {cosine: e.cosine}]->(g2)
                   CREATE (g2)-[:SIMILAR_ISSUE {cosine: e.cosine}]->(g1)""",
                {"edges": sim_edges},
            )

        # 7. Compile & vector-index typed read-only Samyama MCP Tools + Scope Slots in HNSW
        mcp_stats = ingest_mcp_catalog(self)

        # 8. Ingest 5,640-record National Public Catalogue (4,693 myScheme + 358 BNS + 589 SC) into Samyama Graph HNSW
        cat4k_stats = CATALOG_4K.ingest_into_samyama(self)

        integrity = self.cypher("CALL db.checkIntegrity() YIELD check, ok, detail RETURN check, ok, detail")
        st = self.status()
        return {
            "engine_version": st.get("version", "1.18.0"),
            "embedder_mode": self.embedder.mode,
            "vector_dim": self.vector_dim,
            "nodes": st["storage"]["nodes"],
            "edges": st["storage"]["edges"],
            "clauses_loaded": len(clauses),
            "superseded_chains": len(sup_links),
            "grievances_loaded": len(grievances),
            "cross_lingual_similarity_edges": len(sim_edges),
            **mcp_stats,
            **cat4k_stats,
            "integrity_violations": len(integrity.get("records", [])),
            "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        }

    def search_civic_knowledge(self, query_text: str, top_k: int = 3) -> dict[str, Any]:
        """Cross-lingual HNSW retrieval + 2-signal 'No Good Answer' abstention + :SUPERSEDED_BY walk."""
        t0 = time.perf_counter()
        try:
            qvec = self.embedder.embed_texts([query_text], purpose="search_civic_query")[0]
        except RuntimeError:
            return CATALOG_4K.fallback_search_civic_knowledge(self, query_text, top_k=top_k)

        hnsw_res = self.cypher(
            "CALL db.index.vector.queryNodes('CivicClause', 'embedding', $v, 8) YIELD node, score "
            "RETURN node.clause_id, node.domain, node.scheme_name, node.status, score, node.jurisdiction",
            {"v": qvec},
        )
        raw_hits = hnsw_res["records"]
        hnsw_ms = float(hnsw_res.get("stats", {}).get("elapsed_ms", 0.0))

        if not raw_hits:
            return {"query": query_text, "abstained": True, "reason": "Empty corpus", "results": []}

        det_state, _ = extract_query_constraints(query_text)
        if det_state and det_state != "Central":
            hits = [
                h for h in raw_hits
                if (h[5] or ("Maharashtra" if "MAHA" in str(h[0]) else ("Tamil Nadu" if "TN-" in str(h[0]) else "Central"))) == det_state
            ]
            # If no seed clause exists for the requested State/UT (or none matches closely), route via the 4,693-scheme national graph
            if not hits or (self.embedder.mode != "dryrun_smoke" and float(hits[0][4]) < 0.85):
                return CATALOG_4K.fallback_search_civic_knowledge(self, query_text, top_k=top_k)
        else:
            hits = raw_hits

        scores = [float(h[4]) for h in hits]
        s1 = scores[0]
        s2 = scores[1] if len(scores) > 1 else 0.0
        tail = scores[2:] if len(scores) > 2 else [0.0]
        mu_tail = sum(tail) / len(tail)
        std_tail = math.sqrt(sum((x - mu_tail) ** 2 for x in tail) / len(tail))
        z_peak = (s1 - mu_tail) / (std_tail + 0.025)

        # Signal 2: Topological domain/scheme consensus among top-3 HNSW neighbors
        top3_domains = [h[1] for h in hits[:3]]
        domain_consensus = max(top3_domains.count(d) for d in set(top3_domains)) / max(1, len(top3_domains))

        # Calibrated 2-signal threshold (calibrated on live 2048-d param2-embedding anisotropic cone [OOD <= 0.73, ID >= 0.82])
        if self.embedder.mode != "dryrun_smoke":
            min_s1 = float(os.environ.get("JANSETU_ABSTAIN_MIN_SCORE", "0.77"))
            high_s1 = float(os.environ.get("JANSETU_ABSTAIN_HIGH_SCORE", "0.83"))
            min_z = float(os.environ.get("JANSETU_ABSTAIN_MIN_Z", "1.35"))
            abstained = (s1 < min_s1) or (s1 < high_s1 and z_peak < min_z and (s1 - s2) < 0.035)
            s_norm = max(0.0, min(1.0, (s1 - 0.65) / 0.27))
        else:
            min_s1 = float(os.environ.get("JANSETU_ABSTAIN_MIN_SCORE", "0.24"))
            min_z = float(os.environ.get("JANSETU_ABSTAIN_MIN_Z", "1.45"))
            abstained = (s1 < min_s1) or (z_peak < min_z and (s1 - s2) < 0.035)
            s_norm = max(0.0, min(1.0, s1 / 0.75))

        confidence = max(0.01, min(0.99, round(0.55 * s_norm + 0.30 * min(1.0, max(0.0, z_peak) / 3.8) + 0.15 * domain_consensus, 3)))
        spectrum = [
            {
                "clause_id": h[0],
                "domain": h[1],
                "scheme_name": h[2],
                "status": h[3],
                "cosine": round(float(h[4]), 4),
            }
            for h in hits
        ]
        flat_top1_details = spectrum[0]

        if abstained:
            return {
                "query": query_text,
                "abstained": True,
                "confidence": confidence,
                "abstention_diagnostics": {
                    "top1_cosine": round(s1, 4),
                    "tail_mean": round(mu_tail, 4),
                    "peak_z_score": round(z_peak, 3),
                    "top3_domain_consensus": round(domain_consensus, 3),
                    "min_score_threshold": min_s1,
                    "verdict": "NO_GOOD_ANSWER — Query falls outside verified Indian civic schemes & circulars.",
                },
                "cosine_spectrum": spectrum,
                "flat_vector_top1_would_have_returned": hits[0][0],
                "flat_vector_top1_details": flat_top1_details,
                "results": [],
                "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
                "samyama_hnsw_ms": round(hnsw_ms, 3),
            }

        # Deterministic :SUPERSEDED_BY Graph Walk & Deduplication inside Samyama Graph
        flat_top1_clause = hits[0][0]
        resolved_cards: list[dict[str, Any]] = []
        seen_active_ids: set[str] = set()
        graph_ms_total = 0.0

        for cid, _dom, _sch, _st, raw_score, *_rest in hits[:6]:
            g_res = self.cypher(
                """MATCH (c:CivicClause {clause_id: $cid})
                   OPTIONAL MATCH (c)-[:SUPERSEDED_BY*1..3]->(newer:CivicClause {status: 'ACTIVE'})
                   WITH c, coalesce(newer, c) AS active_c
                   MATCH (active_c)-[:PART_OF_SCHEME]->(s:Scheme)
                   MATCH (active_c)-[:ISSUED_BY]->(a:Authority)
                   OPTIONAL MATCH (active_c)-[:REQUIRES_DOCUMENT]->(d:RequiredDoc)
                   RETURN c.clause_id AS matched_id,
                          c.year AS matched_year,
                          c.status AS matched_status,
                          c.title AS matched_title,
                          active_c.clause_id AS active_id,
                          active_c.year AS active_year,
                          active_c.status AS active_status,
                          active_c.title AS active_title,
                          active_c.text AS active_text,
                          active_c.highlight_span AS highlight_span,
                          active_c.domain AS domain,
                          active_c.language AS active_language,
                          s.name AS scheme_name,
                          a.name AS authority,
                          collect(d.name) AS required_docs,
                          active_c.jurisdiction AS active_jurisdiction""",
                {"cid": cid},
            )
            graph_ms_total += float(g_res.get("stats", {}).get("elapsed_ms", 0.0))
            if not g_res["records"]:
                continue
            row = g_res["records"][0]
            active_id = row[4]
            active_jur = row[15] or (
                "Maharashtra" if "MAHA" in active_id else ("Tamil Nadu" if "TN-" in active_id else "Central")
            )
            if det_state and det_state != "Central" and active_jur != det_state:
                continue
            if active_id in seen_active_ids:
                continue
            seen_active_ids.add(active_id)

            was_superseded = (row[0] != active_id)
            resolved_cards.append({
                "clause_id": active_id,
                "scheme_name": row[12],
                "domain": row[10],
                "jurisdiction": active_jur,
                "language": row[11],
                "authority": row[13],
                "year": row[5],
                "status": row[6],
                "title": row[7],
                "text": row[8],
                "highlight_span": row[9],
                "required_docs": sorted(set(row[14] or [])),
                "semantic_score": round(float(raw_score), 4),
                "supersession_guard_triggered": was_superseded,
                "superseded_lineage": (
                    {
                        "intercepted_outdated_clause": row[0],
                        "outdated_year": row[1],
                        "outdated_title": row[3],
                        "promoted_to_active_clause": active_id,
                        "active_year": row[5],
                    }
                    if was_superseded
                    else None
                ),
            })
            if len(resolved_cards) >= top_k:
                break

        # Also expose deterministic Samyama MCP equivalent binding on Tab 1 search responses
        top_scheme_id = None
        if resolved_cards:
            sc_q = self.cypher(
                "MATCH (:CivicClause {clause_id: $cid})-[:PART_OF_SCHEME]->(s:Scheme) RETURN s.scheme_id LIMIT 1",
                {"cid": resolved_cards[0]["clause_id"]},
            )["records"]
            if sc_q:
                top_scheme_id = sc_q[0][0]

        return {
            "query": query_text,
            "abstained": False,
            "confidence": confidence,
            "mcp_binding": {
                "tool": "samyama.civic.resolve_active_clause",
                "arguments": {"scheme_id": top_scheme_id},
                "llm_calls": 0,
            },
            "abstention_diagnostics": {
                "top1_cosine": round(s1, 4),
                "tail_mean": round(mu_tail, 4),
                "peak_z_score": round(z_peak, 3),
                "top3_domain_consensus": round(domain_consensus, 3),
                "min_score_threshold": min_s1,
                "verdict": "VERIFIED_IN_DOMAIN",
            },
            "cosine_spectrum": spectrum,
            "flat_vector_top1_clause": flat_top1_clause,
            "flat_vector_top1_details": flat_top1_details,
            "graph_top1_clause": resolved_cards[0]["clause_id"] if resolved_cards else None,
            "supersession_rescued_top1": bool(resolved_cards and resolved_cards[0]["clause_id"] != flat_top1_clause),
            "detected_jurisdiction": det_state or "Central (National Default)",
            "results": resolved_cards,
            "samyama_hnsw_ms": round(hnsw_ms, 3),
            "samyama_cypher_ms": round(graph_ms_total, 3),
            "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        }

    def cluster_multilingual_grievances(self) -> dict[str, Any]:
        """Groups cross-lingual grievances via `:SIMILAR_ISSUE` graph + Samyama `algo.pageRank()` medoid selection."""
        t0 = time.perf_counter()
        nodes_res = self.cypher(
            "MATCH (g:Grievance) RETURN g.gid, g.lang, g.district, g.text, g.true_cluster, g.embedding ORDER BY g.gid"
        )
        edges_res = self.cypher(
            "MATCH (g1:Grievance)-[r:SIMILAR_ISSUE]->(g2:Grievance) RETURN g1.gid, g2.gid, r.cosine"
        )
        pr_res = self.cypher(
            "CALL algo.pageRank() YIELD node, score WHERE node.gid IS NOT NULL RETURN node.gid, score"
        )
        pr_scores = {gid: float(sc) for gid, sc in pr_res["records"]}

        g_map: dict[str, dict[str, Any]] = {}
        adj: dict[str, list[tuple[str, float]]] = defaultdict(list)
        for gid, lang, dist, txt, tclust, emb in nodes_res["records"]:
            g_map[gid] = {
                "gid": gid,
                "lang": lang,
                "district": dist,
                "text": txt,
                "true_cluster": tclust,
                "embedding": emb,
                "pagerank": round(pr_scores.get(gid, 0.0), 6),
            }
        for a, b, cos_v in edges_res["records"]:
            adj[a].append((b, float(cos_v)))

        # Connected components over mutual/thresholded :SIMILAR_ISSUE subgraph
        visited: set[str] = set()
        clusters: list[dict[str, Any]] = []
        for gid in sorted(g_map):
            if gid in visited:
                continue
            comp: list[str] = []
            queue = [gid]
            visited.add(gid)
            while queue:
                cur = queue.pop(0)
                comp.append(cur)
                for nb, _c in adj.get(cur, []):
                    if nb not in visited:
                        visited.add(nb)
                        queue.append(nb)

            members = [g_map[m] for m in comp]
            # Extractive Medoid Headline = member with highest Samyama PageRank + mean intra-cluster similarity (ZERO LLM!)
            best_medoid = max(
                members,
                key=lambda m: (
                    m["pagerank"],
                    sum(c for nb, c in adj.get(m["gid"], []) if nb in comp),
                ),
            )

            # Link cluster medoid to closest ACTIVE CivicClause in Samyama HNSW
            action_res = self.cypher(
                "CALL db.index.vector.queryNodes('CivicClause', 'embedding', $v, 4) YIELD node, score "
                "WHERE node.status = 'ACTIVE' "
                "RETURN node.clause_id, node.scheme_name, node.title, score LIMIT 1",
                {"v": best_medoid["embedding"]},
            )["records"]
            linked_clause = (
                {
                    "clause_id": action_res[0][0],
                    "scheme_name": action_res[0][1],
                    "title": action_res[0][2],
                    "match_cosine": round(float(action_res[0][3]), 4),
                }
                if action_res
                else None
            )

            langs = sorted({m["lang"] for m in members})
            clusters.append({
                "cluster_rank": 0,
                "size": len(members),
                "languages_bridged": langs,
                "language_count": len(langs),
                "medoid_headline_gid": best_medoid["gid"],
                "medoid_headline_lang": best_medoid["lang"],
                "medoid_headline_text": best_medoid["text"],
                "medoid_pagerank": best_medoid["pagerank"],
                "linked_policy_clause": linked_clause,
                "members": [
                    {
                        "gid": m["gid"],
                        "lang": m["lang"],
                        "district": m["district"],
                        "text": m["text"],
                        "pagerank": m["pagerank"],
                        "true_cluster": m["true_cluster"],
                    }
                    for m in sorted(members, key=lambda x: x["pagerank"], reverse=True)
                ],
            })

        clusters.sort(key=lambda c: (c["size"], c["language_count"]), reverse=True)
        for idx, c in enumerate(clusters, start=1):
            c["cluster_rank"] = idx

        return {
            "total_grievances": len(g_map),
            "discovered_clusters": len(clusters),
            "clusters": clusters,
            "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        }

    def triage_live_grievance(
        self,
        text: str,
        lang: str = "auto",
        district: str = "Live Citizen Portal",
    ) -> dict[str, Any]:
        """Zero-LLM live citizen complaint deduplication, cluster snap, and active circular routing."""
        t0 = time.perf_counter()
        try:
            gvec = self.embedder.embed_texts([text], purpose="triage_citizen_grievance")[0]
        except RuntimeError:
            return CATALOG_4K.fallback_triage_grievance(self, text, lang=lang, district=district)

        g_nn = self.cypher(
            "CALL db.index.vector.queryNodes('Grievance', 'embedding', $v, 14) YIELD node, score "
            "RETURN node.gid, node.lang, node.district, node.text, node.true_cluster, score",
            {"v": gvec},
        )
        c_nn = self.cypher(
            "CALL db.index.vector.queryNodes('CivicClause', 'embedding', $v, 4) YIELD node, score "
            "RETURN node.clause_id, score",
            {"v": gvec},
        )
        hnsw_ms = float(g_nn.get("stats", {}).get("elapsed_ms", 0.0)) + float(c_nn.get("stats", {}).get("elapsed_ms", 0.0))

        g_hits = g_nn.get("records", [])
        c_hits = c_nn.get("records", [])
        top_g_cos = float(g_hits[0][5]) if g_hits else 0.0
        top_c_cos = float(c_hits[0][1]) if c_hits else 0.0
        g_tail = [float(r[5]) for r in g_hits[6:]] or [0.5]
        g_mu = sum(g_tail) / len(g_tail)
        g_sd = math.sqrt(sum((x - g_mu) ** 2 for x in g_tail) / len(g_tail))
        g_z = (top_g_cos - g_mu) / (g_sd + 0.02)

        if self.embedder.mode != "dryrun_smoke":
            is_civic = (top_g_cos >= 0.84 and g_z >= 2.1) or (top_c_cos >= 0.77)
        else:
            is_civic = max(top_g_cos, top_c_cos) >= 0.24

        if not is_civic:
            return {
                "text": text,
                "lang": lang,
                "district": district,
                "abstained": True,
                "verdict": "OUT_OF_SCOPE_NON_CIVIC — Input does not match verified public infrastructure or scheme grievances.",
                "top_grievance_cosine": round(top_g_cos, 4),
                "grievance_peak_z": round(g_z, 3),
                "top_clause_cosine": round(top_c_cos, 4),
                "samyama_hnsw_ms": round(hnsw_ms, 3),
                "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
            }

        dup_cut = 0.84 if self.embedder.mode != "dryrun_smoke" else 0.30
        matched_neighbors = [
            {
                "gid": r[0],
                "lang": r[1],
                "district": r[2],
                "text": r[3],
                "cluster_key": r[4],
                "cosine": round(float(r[5]), 4),
            }
            for r in g_hits
            if float(r[5]) >= dup_cut
        ]

        clusters_state = self.cluster_multilingual_grievances()["clusters"]
        matched_cluster = None
        if matched_neighbors:
            top_gid = matched_neighbors[0]["gid"]
            for cl in clusters_state:
                if any(m["gid"] == top_gid for m in cl["members"]):
                    matched_cluster = cl
                    break

        routed_clause = None
        if c_hits:
            cid = c_hits[0][0]
            pol_res = self.cypher(
                """MATCH (c:CivicClause {clause_id: $cid})
                   OPTIONAL MATCH (c)-[:SUPERSEDED_BY*1..3]->(newer:CivicClause {status: 'ACTIVE'})
                   WITH coalesce(newer, c) AS active_c
                   MATCH (active_c)-[:PART_OF_SCHEME]->(s:Scheme)
                   MATCH (active_c)-[:ISSUED_BY]->(a:Authority)
                   RETURN active_c.clause_id, s.name, a.name, active_c.title, active_c.domain""",
                {"cid": cid},
            )["records"]
            if pol_res:
                pr = pol_res[0]
                routed_clause = {
                    "clause_id": pr[0],
                    "scheme_name": pr[1],
                    "authority": pr[2],
                    "title": pr[3],
                    "domain": pr[4],
                    "cosine": round(top_c_cos, 4),
                }

        bridged_langs = sorted({m["lang"] for m in (matched_cluster["members"] if matched_cluster else matched_neighbors)} | ({lang} if lang != "auto" else set()))
        return {
            "text": text,
            "lang": lang,
            "district": district,
            "abstained": False,
            "is_duplicate_crisis": bool(matched_cluster),
            "verdict": (
                f"DUPLICATE CRISIS DETECTED — Joins Cluster #{matched_cluster['cluster_rank']} ({matched_cluster['size'] + 1} citizens across {len(bridged_langs)} languages)"
                if matched_cluster
                else "NEW EMERGING CIVIC TICKET — Routed directly via Param 2 + Samyama Graph"
            ),
            "matched_cluster_rank": matched_cluster["cluster_rank"] if matched_cluster else None,
            "matched_cluster_medoid": matched_cluster["medoid_headline_text"] if matched_cluster else None,
            "matched_cluster_medoid_lang": matched_cluster["medoid_headline_lang"] if matched_cluster else None,
            "languages_bridged": bridged_langs,
            "similar_citizen_reports": matched_neighbors[:5],
            "routed_authority_protocol": routed_clause,
            "samyama_hnsw_ms": round(hnsw_ms, 3),
            "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        }

    def dispatch_mcp(self, query_text: str) -> dict[str, Any]:
        try:
            return dispatch_indic_query_to_mcp(self, query_text)
        except RuntimeError:
            return CATALOG_4K.fallback_dispatch_mcp(self, query_text)

    def search_myscheme_catalog_4k(self, query_text: str, state_filter: str | None = None, top_k: int = 5) -> dict[str, Any]:
        return CATALOG_4K.search_myscheme_4k(self, query_text, state_filter=state_filter, top_k=top_k)

    def mcp_tools_list(self) -> list[dict[str, Any]]:
        return list_mcp_tools_spec()

    def mcp_call_tool(self, tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        out, cy_ms = execute_mcp_tool(self, tool_name, arguments)
        return {"tool": tool_name, "arguments": arguments, "samyama_cypher_ms": round(cy_ms, 3), "result": out}

    def mcp_jsonrpc(self, payload: dict[str, Any]) -> dict[str, Any]:
        return handle_mcp_jsonrpc(self, payload)
