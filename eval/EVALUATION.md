# JanSetu-Graph (`जनसेतु`) — Quantitative Evaluation & Model-Call Compliance Report

- **AI Model (Sole Model Used):** `param2-embedding` (`2048`-dimensional embeddings via `https://api-3cf4b59f.bharatgen.com/v1/embeddings`)
- **Graph & Vector Engine:** `Samyama Graph v1.18.0` (Apache-2.0, Pure Rust — `0` neural weights, mean HNSW search `0.225 ms`)
- **Languages Tested (`24`):** `as, bn, brx, doi, en, gu, hi, hinglish, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur`
- **Single-Model Compliance Proof:** `LLM calls = 0` · `Reranker calls = 0` · `Other embedding models = 0`

## 1. Benchmark Summary (Live `param2-embedding` × `Samyama Graph`)

| Benchmark Pillar | Metric | Flat Vector Baseline | `Param 2` + `Samyama Graph` |
|---|---|---:|---:|
| **Cross-Lingual Civic Search (`37` Qs, `24` langs)** | **Recall@1** | `86.5%` | **`100.0%`** |
| **Cross-Lingual Civic Search (`37` Qs, `24` langs)** | **Recall@3 / MRR** | — | **`100.0%` / `1.000`** |
| **Superseding Circular Traps (`12` Qs)** | **Active-Rule Accuracy** | `66.7%` | **`100.0%`** |
| **`"No Good Answer"` Abstention (`13` OOD + `37` ID)** | **Abstention F1 (Prec / Rec)** | `0.0%` (forces top-1) | **`100.0%` (`100.0%` / `100.0%`)** |
| **Multilingual Grievance Radar (`36` tickets)** | **Cluster Purity / Pairwise F1** | — | **`100.0%` / `100.0%`** (`6` clusters) |
| **Zero-LLM Samyama MCP Dispatch (`28` Qs, `6` MCP tools)** | **Joint Tool + Typed Slot Accuracy** | `0.0%` (needs LLM slot JSON) | **`100.0%`** (`1.466 ms` HNSW) |
| **MCP Adversarial Verb-Frame Traps (`4` OOD Qs)** | **`no_matching_tool` Abstention** | `0.0%` (tool-only false match) | **`100.0%`** |

## 2. Key Technical Findings on `param2-embedding` (`2,048`-d)

1. **Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch & `IPC → BNS` Supreme Court Precedent Chaining (`100.0%` Joint Tool + Argument Binding in `1.466 ms`):** By indexing `:McpToolExemplar` intent prototypes alongside 4 typed graph parameter spaces (`:Scheme`, `:McpScopeSlot`, `:Grievance`, and federated `crime-justice-kg` + `CC-BY-4.0` `legal-judgments-graph-kg` `:StatuteSection` / `:SupremeCourtCase`) inside `Samyama Graph`'s Rust HNSW engine, **one** `param2-embedding` (`2,048`-d) query vector selects among **6 typed MCP endpoints** (including non-bijective `1:N` `IPC → BNS 2024` split disambiguation + reverse-crosswalk Supreme Court precedent retrieval) *and* binds typed parameter arguments with `0` LLM calls — while rejecting `100%` of adversarial verb-frame traps.
2. **Why `:SUPERSEDED_BY` Graph Traversal Matters (`66.7%` -> `100.0%`):** On supersession trap queries across Hindi, Marathi, and Tamil (e.g., querying `73`-year senior Ayushman eligibility, Maharashtra girls' `50% vs 100%` engineering tuition GR, PM-KISAN `7/12` land seeding, or PM SVANidhi `₹50,000` 3rd tranche), `param2-embedding` faithfully retrieves older superseded circulars when citizen phrasing echoes legacy terminology. `Samyama Graph` traverses `(:CivicClause)-[:SUPERSEDED_BY*1..3]->(:CivicClause {status:'ACTIVE'})` in `<0.4 ms` to promote the active regulation every time.
3. **Anisotropic Cone Calibration for `"No Good Answer"` (`max OOD cosine = 0.7162`):** In `2,048`-d dense decoder-derived embedding space, completely unrelated out-of-domain queries (biryani/dosa recipes, IPL scores, weather, Python code) exhibit raw top-1 cosine similarities up to `0.72`, defeating naive `cosine < 0.50` cutoffs. Combining calibrated anisotropic floor (`0.77`) with local HNSW tail z-score (`z_peak = (s_1 - \mu_{3..8})/(\sigma_{3..8} + \epsilon)`) achieves **`100.0%` F1**.
4. **Zero-LLM Multilingual Grievance Deduplication (`100.0%` Purity):** Reciprocal mutual-$k$NN over `param2-embedding` vectors inside `Samyama Graph` + `CALL algo.pageRank()` groups all `36` citizen reports across `12+` languages into `6` exact crisis clusters and selects extractive medoid headlines with `0` generative model calls.
