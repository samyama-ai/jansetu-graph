# JanSetu-Graph (`जनसेतु`) — Cross-Lingual Civic Scheme, Superseding Circular & Grievance Intelligence

**Built for the BharatGen `Param 2 Embedding` Embeddathon 2026 (Techfest, IIT Bombay)**  
**Team:** `SamyamaAI` (`TM-22FC2364860` — Sandeep Kunkunuru & Madhulatha Mandarapu)  
**🌐 Live Interactive Demo:** **[`https://jansetu-graph.azurewebsites.net`](https://jansetu-graph.azurewebsites.net)**  
**Core Stack:** **BharatGen `Param 2 Embedding` (`param2-embedding`, `2,048`-d, `22 + EN` languages)** × **[`Samyama Graph`](https://github.com/samyama-ai/samyama-graph) (`Apache-2.0`, Pure Rust HNSW + CSR Property Graph)** — **100% Zero-LLM, Zero-Reranker**

![JanSetu-Graph Cross-Lingual Amendment Explorer](docs/jansetu-ui-preview.png)

![JanSetu-Graph Multilingual Grievance Crisis Constellation](docs/jansetu-crisis-constellation.png)

---

## 0. Zero-LLM System Architecture

```mermaid
flowchart LR
    Q["Citizen Query / Grievance<br/>(All 22 Scheduled Languages + EN + Hinglish)"] --> P2["BharatGen Param 2 Embedding<br/>(param2-embedding · 2,048-d L2)"]
    P2 --> HNSW["Samyama Graph v1.18.0<br/>(Pure-Rust HNSW · ~0.20 ms)"]
    HNSW --> GATE{"2-Signal Abstention Gate<br/>(Anisotropic Floor 0.77 + Tail Z-Score)"}
    GATE -- "Noise Cone (OOD)" --> STOP["Clean Abstention<br/>(No Forced Hallucination)"]
    GATE -- "Verified In-Domain" --> CYPHER["Deterministic Cypher Walk<br/>(:SUPERSEDED_BY*1..3 -> ACTIVE + :RequiredDoc)"]
    HNSW --> RADAR["Reciprocal Mutual-kNN + algo.pageRank()<br/>(Cross-Lingual Crisis Clusters & SLA Routing)"]
```

---

## 1. Problem We Solve for India

Across India, government schemes, state Government Resolutions (`GRs`), and RBI/cyber-safety circulars are frequently **amended or superseded** (e.g., 2024 universal `70+` Ayushman Vay Vandana replacing the 2018 SECC cap, 2024 Maharashtra `100%` girls' professional tuition fee waiver replacing the 2019 `50%` cap, or `1930` Golden-Hour cyber-fraud freeze replacing 3-day paper branch disputes), while citizens ask questions and file grievances across **22 Indian languages and code-mixed Hinglish**.

When generative LLMs are absent (or unsafe due to hallucination risk), **flat vector cosine search fails in three critical ways**:
1. **Returns Superseded Rules:** An outdated 2018 circular often has high lexical/semantic overlap with a citizen's query, misleading citizens with expired eligibility cutoffs.
2. **Forces Wrong Matches on Out-of-Scope Queries:** Flat top-$k$ cosine returns a random government scheme even when asked for a biryani recipe or IPL cricket score.
3. **Cannot Group Cross-Lingual Citizen Grievances:** Identical civic emergencies (e.g., a burnt agricultural transformer or contaminated water line) reported simultaneously in Marathi, Hindi, Telugu, Tamil, Kannada, and Bengali sit in disconnected language queues.

## 2. How `Param 2 Embedding` + `Samyama Graph` Solves All Three (With Zero LLM)

1. **Cross-Lingual HNSW Retrieval + Deterministic `:SUPERSEDED_BY` Amendment Graph Walk:**
   - `Param 2 Embedding` maps queries in any of 22 Indian languages into `Samyama Graph`'s native Rust HNSW vector index (`<0.2 ms`), and an automatic Cypher traversal (`OPTIONAL MATCH (c)-[:SUPERSEDED_BY*1..3]->(active:CivicClause {status:'ACTIVE'})`) intercepts outdated circulars, promotes the active superseding resolution, highlights the exact verbatim passage span, and lists connected `:RequiredDoc` vertices.
2. **Calibrated 2-Signal `"No Good Answer"` Abstention Gate:**
   - Combines `Param 2` peak-to-tail z-score ($z_1 = (s_1 - \mu_{3..8}) / (\sigma_{3..8} + \epsilon)$) with top-3 `:Scheme`/`:domain` subgraph consensus to cleanly abstain on out-of-domain trick queries.
3. **Vernacular Grievance Deduplication & `PageRank` Extractive Medoid Headlines:**
   - Wires cross-lingual `:SIMILAR_ISSUE` edges via `Samyama Graph` HNSW, extracts multi-language crisis communities, and runs `CALL algo.pageRank()` inside `Samyama Graph` to pick the highest-centrality citizen report as the canonical cluster headline — **extractive multi-language clustering with zero LLM calls**.

---

## 3. Mandatory Model-Call Compliance Disclosure (Embeddathon Rulebook)

Per the official BharatGen Embeddathon rules (*"The README must list every call the product makes to a model"*):

| Runtime Component | AI Model Called | Endpoint | Purpose |
|---|---|---|---|
| `jansetu/embedder.py` -> `ingest_corpus()` (Clauses) | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Batch-embeds 21 official civic scheme & state order clauses (including native Tamil & Marathi orders; SQLite-cached). |
| `jansetu/embedder.py` -> `ingest_corpus()` (Grievances) | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Batch-embeds 36 incoming multilingual citizen grievances once (SQLite-cached). |
| `jansetu/embedder.py` -> `search_civic_knowledge()` | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Embeds 1 incoming citizen query string per search request. |
| `jansetu/embedder.py` -> `triage_live_grievance()` | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Embeds 1 incoming live citizen complaint for cross-lingual duplicate detection & authority routing. |
| `Samyama Graph v1.18.0` (`HNSW`, Cypher `:SUPERSEDED_BY`, `algo.pageRank()`) | **NONE** *(Deterministic Apache-2.0 Rust DB)* | `http://127.0.0.1:18085` (Local loopback) | `~0.20 ms` HNSW lookup, deterministic amendment lineage walk, and PageRank medoid selection. |
| **Generative LLMs / Chatbots / Speech ASR / Secondary Embeddings / Rerankers** | **0 CALLS (NONE)** | — | Strictly absent from codebase, browser client, and server runtime. Every API call (with token & credit usage) is logged in `logs/model_call_audit.jsonl` and exposed live at `GET /api/audit`. |

---

## 4. Quantitative Evaluation Summary (`eval/EVALUATION.md`)

Evaluated live on **`param2-embedding` (`2,048`-d)** across **all `22` Scheduled Indian Languages of the 8th Schedule + English + Hinglish (`24` varieties, `50` queries — including direct `Hindi → Tamil` and `Kannada → Marathi` retrieval)**:

| Benchmark Pillar | Metric | Flat Vector Baseline | `param2-embedding` + `Samyama Graph` |
|---|---|---:|---:|
| **Cross-Lingual Civic Search (`37` Qs, `24` lang varieties)** | **Recall@1 / MRR** | `86.5%` | **`100.0%` / `1.000`** |
| **Superseding Circular Traps (`12` Qs)** | **Active-Rule Accuracy** | `66.7%` | **`100.0%`** |
| **`"No Good Answer"` Abstention (`13` OOD + `37` ID)** | **Abstention F1 (Prec / Rec)** | `0.0%` (forces top-1) | **`100.0%` (`100.0%` / `100.0%`)** |
| **Multilingual Grievance Radar (`36` tickets)** | **Cluster Purity / Pairwise F1** | — | **`100.0%` / `100.0%`** (`6` clusters) |

See [`eval/EVALUATION.md`](eval/EVALUATION.md) and [`eval/evaluation_report.json`](eval/evaluation_report.json) for per-query cross-lingual breakdowns and `2,048`-d anisotropic cone diagnostics.

---

## 5. Quickstart (`60 Seconds`)

### Option A — Single-Container Docker (`Samyama Graph` + `JanSetu-Graph` Bundled)
```bash
docker build -t jansetu-graph .
docker run --rm -p 7860:7860 -e PARAM_API_KEY="<your-event-api-key>" jansetu-graph
# Open http://127.0.0.1:7860 (also works without PARAM_API_KEY for all pre-cached corpus, 36-query benchmark & UI chips!)
```

### Option B — Local Python + Samyama Container (`eval/run_evaluation.py` + `:8090`)
```bash
# 1. Export your Techfest Param 2 Embedding API key (supports PARAM_API_KEY or BHARATGEN_API_KEY, or .env file)
export PARAM_API_KEY="<your-event-api-key>"
export BHARATGEN_API_URL="https://api-3cf4b59f.bharatgen.com/v1/embeddings"
export BHARATGEN_EMBED_MODEL="param2-embedding"

# 2. One-command launch: starts Samyama Graph v1.18.0 (:18085), runs 36-query 13-language benchmark, & serves UI on :8090
./scripts/cutover_6pm_live.sh --serve
```

## 6. Credits & Licences
- **AI Model:** BharatGen `Param 2 Embedding` (`bharatgen.com`).
- **Open-Source Graph & Vector Engine:** [`Samyama Graph`](https://github.com/samyama-ai/samyama-graph) (`Apache-2.0`).
- **Public Civic Reference Schemes:** Public-domain Government of India & Maharashtra scheme guidelines (`PM-JAY`, `PM-KISAN`, `PMFBY`, `PM-KUSUM`, `MahaDBT`, `Sukanya Samriddhi`, `PM SVANidhi`, `PM Vishwakarma`, `I4C 1930`, `PMAY`, `e-Shram`, `ONORC`).
