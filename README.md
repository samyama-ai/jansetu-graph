# JanSetu-Graph (`जनसेतु`) — Zero-LLM Multilingual Samyama MCP Agent, Superseding Circular & Grievance Graph

**Built for the BharatGen `Param 2 Embedding` Embeddathon 2026 (Techfest, IIT Bombay)**  
**Team:** `SamyamaAI` (`TM-22FC2364860` — Sandeep Kunkunuru & Madhulatha Mandarapu)  
**🌐 Live Interactive Demo:** **[`https://jansetu-graph.azurewebsites.net`](https://jansetu-graph.azurewebsites.net)** *(Zero-LLM MCP Tab: [`https://jansetu-graph.azurewebsites.net/#mcp`](https://jansetu-graph.azurewebsites.net/#mcp))*  
**Core Stack:** **BharatGen `Param 2 Embedding` (`param2-embedding`, `2,048`-d, `22 + EN` languages)** × **[`Samyama Graph`](https://github.com/samyama-ai/samyama-graph) (`Apache-2.0`, Pure Rust HNSW + CSR Property Graph + JSON-RPC 2.0 MCP Server)** — **100% Zero-LLM, Zero-Reranker**

![JanSetu-Graph Zero-LLM Multilingual Samyama MCP Dispatch](docs/jansetu-mcp-dispatch.png)

![JanSetu-Graph Cross-Lingual Amendment Explorer](docs/jansetu-ui-preview.png)

![JanSetu-Graph Multilingual Grievance Crisis Constellation](docs/jansetu-crisis-constellation.png)

---

## 0. Zero-LLM System Architecture (`Param 2` → `Samyama Graph` Bipartite MCP Dispatch)

```mermaid
flowchart LR
    Q["Citizen Query / Grievance<br/>(All 22 Scheduled Languages + EN + Hinglish)"] --> P2["BharatGen Param 2 Embedding<br/>(param2-embedding · 2,048-d L2 · 1 Call)"]
    P2 --> HNSW["Samyama Graph v1.18.0<br/>(4 Label-Scoped Rust HNSW Indexes · ~0.3–1.2 ms)"]
    HNSW --> MCP["Zero-LLM Bipartite MCP Router<br/>(:McpToolExemplar × :Scheme / :McpScopeSlot / :Grievance)"]
    MCP --> GATE{"2-Signal Open-Set Gate<br/>(Anisotropic Cone + Tail Z-Score)"}
    GATE -- "Unbound Slot / Noise Cone" --> STOP["Clean Abstention<br/>(NO_MATCHING_MCP_TOOL / NO_GOOD_ANSWER)"]
    GATE -- "Grounded Tool × Slot" --> RPC["Deterministic Samyama MCP Execution (POST /mcp · 6 Typed Tools)<br/>1. resolve_active_clause (:SUPERSEDED_BY*1..3)<br/>2. get_document_checklist (:REQUIRES_DOCUMENT)<br/>3. audit_supersession_lineage (Old vs Active Diff)<br/>4. list_domain_or_state_schemes (:McpScopeSlot)<br/>5. triage_citizen_grievance (algo.pageRank Medoids)<br/>6. ipc_bns_precedent_chain (IPC→BNS 1:N Split + CC-BY-4.0 SC Cases)"]
```

---

## 1. Problem We Solve for India

Across India, government schemes, state Government Resolutions (`GRs`), and RBI/cyber-safety circulars are frequently **amended or superseded** (e.g., 2024 universal `70+` Ayushman Vay Vandana replacing the 2018 SECC cap, 2024 Maharashtra `100%` girls' professional tuition fee waiver replacing the 2019 `50%` cap, or `1930` Golden-Hour cyber-fraud freeze replacing 3-day paper branch disputes), while citizens ask questions and file grievances across **22 Indian languages and code-mixed Hinglish**.

When generative LLMs are absent (or unsafe due to hallucination risk), **flat vector cosine search fails in three critical ways**:
1. **Returns Superseded Rules:** An outdated 2018 circular often has high lexical/semantic overlap with a citizen's query, misleading citizens with expired eligibility cutoffs.
2. **Forces Wrong Matches on Out-of-Scope Queries:** Flat top-$k$ cosine returns a random government scheme even when asked for a biryani recipe or IPL cricket score.
3. **Cannot Group Cross-Lingual Citizen Grievances:** Identical civic emergencies (e.g., a burnt agricultural transformer or contaminated water line) reported simultaneously in Marathi, Hindi, Telugu, Tamil, Kannada, and Bengali sit in disconnected language queues.

## 2. How `Param 2 Embedding` + `Samyama Graph` Solves All Three — Plus Replaces LLM Function-Calling (`POST /mcp`)

1. **Zero-LLM Cross-Lingual `Param 2 → Samyama MCP` Server & Bipartite Tool-Entity Router (`POST /mcp` & `POST /api/mcp-dispatch`):**
   - Standard MCP agent stacks require `300–1,800 ms` of autoregressive LLM token decoding to select a tool and extract JSON arguments (and off-the-shelf semantic routers only match tool descriptions, still needing an LLM to fill argument slots).
   - Because `Samyama Graph` indexes **both** `:McpToolExemplar` intent prototypes **and** typed domain entities (`:CivicClause`/`:Scheme`, `:McpScopeSlot`, `:Grievance`, and `:StatuteSection`) inside 5 native Rust HNSW sub-indexes, **one `2,048`-d `Param 2` query vector** jointly selects among **6 typed read-only MCP endpoints** (`resolve_active_clause`, `get_document_checklist`, `audit_supersession_lineage`, `list_domain_or_state_schemes`, `triage_citizen_grievance`, `ipc_bns_precedent_chain`), binds the exact parameter slot (`scheme_id`, `scope_key`, `active_section_id`, or `complaint_text`), synthesizes a standards-compliant JSON-RPC 2.0 `tools/call` invocation, and executes Cypher in **`~1.4 ms` (`0` LLM tokens)** — while blocking adversarial verb-frame traps (*"biryani ingredients checklist"*, *"superseded PostgreSQL migrations"*) via bipartite slot grounding!
   - **Federated External Legal-KG (`IPC 1860 → BNS 2024` Non-Bijective Split Disambiguation + `CC-BY-4.0` Supreme Court Precedents):** Beyond welfare circulars, `JanSetu-Graph` federates `38` statutory sections (`21` non-bijective `:SUCCEEDED_BY` `{exact, split, merged}` transitions from `IPC/CrPC` to `BNS/BNSS`) with **`32` real `CC-BY-4.0` Supreme Court of India judgments (`:SupremeCourtCase` & `:SupremeCourtJudge`)**. When a citizen or officer describes a crime in Hindi, Marathi, Gujarati, or Tamil (e.g., hit-and-run `IPC 304A → BNS 106(2)` vs. `106(1)`, chain snatching `IPC 379 → BNS 304` vs. `303`, mob lynching `IPC 302 → BNS 103(2)` vs. `103(1)`, or `CrPC 154 → BNSS 173` Zero-FIR), `Samyama Graph` vector-disambiguates the `1:N` split `BNS` sub-section *and* chains reverse `[:SUCCEEDED_BY]` edges into historical `IPC`-citing Supreme Court precedents (`LSI → PCR` sequential graph chaining).
2. **Cross-Lingual HNSW Retrieval + Deterministic `:SUPERSEDED_BY` Amendment Graph Walk:**
   - `Param 2 Embedding` maps queries in any of 22 Indian languages into `Samyama Graph`'s native Rust HNSW vector index (`~0.3 ms`), and an automatic Cypher traversal (`OPTIONAL MATCH (c)-[:SUPERSEDED_BY*1..3]->(active:CivicClause {status:'ACTIVE'})`) intercepts outdated circulars, promotes the active superseding resolution, highlights the exact verbatim passage span, and lists connected `:RequiredDoc` vertices.
3. **Calibrated 2-Signal `"No Good Answer"` Abstention Gate:**
   - Combines `Param 2` `2,048`-d anisotropic floor (`0.77`) and peak-to-tail z-score ($z_1 = (s_1 - \mu_{3..8}) / (\sigma_{3..8} + \epsilon)$) with top-3 `:Scheme`/`:domain` subgraph consensus to cleanly abstain on out-of-domain trick queries.
4. **Vernacular Grievance Deduplication & `PageRank` Extractive Medoid Headlines:**
   - Wires cross-lingual `:SIMILAR_ISSUE` edges via `Samyama Graph` HNSW, extracts multi-language crisis communities, and runs `CALL algo.pageRank()` inside `Samyama Graph` to pick the highest-centrality citizen report as the canonical cluster headline — **extractive multi-language clustering with zero LLM calls**.

---

## 3. Mandatory Model-Call Compliance Disclosure (Embeddathon Rulebook)

Per the official BharatGen Embeddathon rules (*"The README must list every call the product makes to a model"*):

| Runtime Component | AI Model Called | Endpoint | Purpose |
|---|---|---|---|
| `jansetu/embedder.py` -> `ingest_corpus()` (Clauses) | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Batch-embeds 21 official civic scheme & state order clauses (including native Tamil & Marathi orders; SQLite-cached). |
| `jansetu/embedder.py` -> `ingest_corpus()` (Grievances) | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Batch-embeds 36 incoming multilingual citizen grievances once (SQLite-cached). |
| `jansetu/mcp_router.py` -> `ingest_mcp_catalog()` (MCP Tools, Scopes & Statutes) | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Batch-embeds 30 `:McpToolExemplar` intent prototypes, 8 `:McpScopeSlot` typed catalog slots, and 38 `:StatuteSection` (`IPC/CrPC ↔ BNS/BNSS`) nodes once at startup (SQLite-cached). |
| `jansetu/mcp_router.py` -> `dispatch_indic_query_to_mcp()` | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Embeds 1 incoming natural-language query string per Zero-LLM MCP dispatch (`POST /api/mcp-dispatch`). |
| `jansetu/embedder.py` -> `search_civic_knowledge()` | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Embeds 1 incoming citizen query string per search request (`POST /api/search`). |
| `jansetu/embedder.py` -> `triage_live_grievance()` | **`Param 2 Embedding`** (`param2-embedding`, `2,048`-d) | `https://api-3cf4b59f.bharatgen.com/v1/embeddings` | Embeds 1 incoming live citizen complaint for cross-lingual duplicate detection & authority routing. |
| `POST /mcp` (`initialize`, `tools/list`, structured `tools/call`) & `Samyama Graph v1.18.0` | **NONE** *(Deterministic Apache-2.0 Rust DB + JSON-RPC 2.0)* | `http://127.0.0.1:18085` (Local loopback) | `~0.3–1.2 ms` HNSW lookup, Bipartite MCP tool×slot binding, deterministic `:SUPERSEDED_BY` lineage walk, and PageRank medoid selection. |
| **Generative LLMs / Chatbots / Speech ASR / Secondary Embeddings / Rerankers** | **0 CALLS (NONE)** | — | Strictly absent from codebase, browser client, and server runtime. Every API call (with token & credit usage) is logged in `logs/model_call_audit.jsonl` and exposed live at `GET /api/audit`. |

---

## 4. Quantitative Evaluation Summary (`eval/EVALUATION.md`)

Evaluated live on **`param2-embedding` (`2,048`-d)** across **all `22` Scheduled Indian Languages of the 8th Schedule + English + Hinglish (`24` varieties, `78` total benchmark queries — including direct `Hindi → Tamil` and `Kannada → Marathi` retrieval, `6`-endpoint Zero-LLM MCP dispatch, and non-bijective `IPC → BNS` + `CC-BY-4.0` Supreme Court precedent chaining)**:

| Benchmark Pillar | Metric | Flat Vector / Tool-Only Baseline | `param2-embedding` + `Samyama Graph` |
|---|---|---:|---:|
| **Cross-Lingual Civic Search (`37` Qs, `24` lang varieties)** | **Recall@1 / MRR** | `86.5%` | **`100.0%` / `1.000`** |
| **Superseding Circular Traps (`12` Qs)** | **Active-Rule Accuracy** | `66.7%` | **`100.0%`** |
| **`"No Good Answer"` Abstention (`13` OOD + `37` ID)** | **Abstention F1 (Prec / Rec)** | `0.0%` (forces top-1) | **`100.0%` (`100.0%` / `100.0%`)** |
| **Multilingual Grievance Radar (`36` tickets)** | **Cluster Purity / Pairwise F1** | — | **`100.0%` / `100.0%`** (`6` clusters) |
| **Zero-LLM Samyama MCP Dispatch (`28` Qs, `6` MCP tools)** | **Joint Tool + Typed Slot Accuracy** | `0.0%` (needs LLM slot JSON) | **`100.0%`** (`~1.5 ms` HNSW) |
| **MCP Adversarial Verb-Frame Traps (`4` OOD Qs)** | **`no_matching_tool` Abstention** | `0.0%` (tool-only false match) | **`100.0%`** |

See [`eval/EVALUATION.md`](eval/EVALUATION.md) and [`eval/evaluation_report.json`](eval/evaluation_report.json) for per-query cross-lingual breakdowns and `2,048`-d anisotropic cone diagnostics.

---

## 5. Quickstart (`60 Seconds`)

### Option A — Single-Container Docker (`Samyama Graph` + `JanSetu-Graph` Bundled)
```bash
docker build -t jansetu-graph .
docker run --rm -p 7860:7860 -e PARAM_API_KEY="<your-event-api-key>" jansetu-graph
# Open http://127.0.0.1:7860 (also works without PARAM_API_KEY for all 254 pre-cached Param 2 vectors, 78-query benchmark & all UI chips!)
```

### Option B — Local Python + Samyama Container (`eval/run_evaluation.py` + `:8090`)
```bash
# 1. Export your Techfest Param 2 Embedding API key (supports PARAM_API_KEY or BHARATGEN_API_KEY, or .env file)
export PARAM_API_KEY="<your-event-api-key>"
export BHARATGEN_API_URL="https://api-3cf4b59f.bharatgen.com/v1/embeddings"
export BHARATGEN_EMBED_MODEL="param2-embedding"

# 2. One-command launch: starts Samyama Graph v1.18.0 (:18085), runs 78-query 24-language benchmark, & serves UI on :8090
./scripts/cutover_6pm_live.sh --serve

# 3. Optional: Run automated Headless-Chrome UI, Accessibility, Tooltip & JSON-RPC MCP E2E test suite
python3 tests/test_ui_e2e.py
```

### Option C — Test Standards-Compliant Zero-LLM MCP Server (`POST /mcp`)
```bash
# List all 6 compiled Samyama Graph MCP endpoints & Cypher templates (JSON-RPC 2.0)
curl -sS -X POST https://jansetu-graph.azurewebsites.net/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | jq .

# Dispatch any Indic natural-language query to MCP tool + typed slot binding (0 LLMs!)
curl -sS -X POST https://jansetu-graph.azurewebsites.net/api/mcp-dispatch \
  -H "Content-Type: application/json" \
  -d '{"query":"पीएम किसान सन्मान निधी योजनेसाठी कोणती कागदपत्रे, सातबारा उतारा आणि केवायसी प्रमाणपत्रे आवश्यक आहेत?"}' | jq .
```

## 6. Credits & Licences
- **AI Model:** BharatGen `Param 2 Embedding` (`bharatgen.com`).
- **Open-Source Graph & Vector Engine:** [`Samyama Graph`](https://github.com/samyama-ai/samyama-graph) (`Apache-2.0`).
- **Public Civic & Legal Reference Datasets:**
  - Public-domain Government of India, Tamil Nadu & Maharashtra scheme guidelines (`PM-JAY`, `PM-KISAN`, `PMFBY`, `PM-KUSUM`, `MahaDBT`, `Majhi Ladki Bahin`, `Pudhumai Penn`, `Sukanya Samriddhi`, `PM SVANidhi`, `PM Vishwakarma`, `I4C 1930`, `PMAY`, `e-Shram`, `ONORC`).
  - Parliament of India / IndiaCode & BPR&D public-domain `IPC 1860` / `CrPC 1973` $\leftrightarrow$ `BNS 2023` / `BNSS 2023` non-bijective statutory crosswalk (`IN-Statutory-Public-Domain`), federated with `32` real Indian Supreme Court judgments (`CC-BY-4.0`, 2016 Supreme Court Judgments KG). Sequential `Statute → Prior Case` graph chaining inspired by Paul, Ghosh & Goyal (IIT Kharagpur, ACM IKDD CODS 2026).
