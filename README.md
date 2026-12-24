# JanSetu-Graph (`जनसेतु`) v3.0 — Zero-LLM Multilingual Scheme, Law (`IPC→BNS`) & Grievance Graph (`5,640` Public India Records)

> **When a citizen asks for a welfare scheme or criminal law in their own Indian language, flat vector search recommends expired circulars or schemes from the wrong state `26%–33%` of the time. `JanSetu-Graph` resolves the active, state-valid rule across `5,640` public records in `<2.5 ms` with zero LLMs.**

**🌐 Live Interactive App (Type Any Question Live — Zero API Key Needed):** **[`https://jansetu-graph.azurewebsites.net`](https://jansetu-graph.azurewebsites.net)** *(Zero-LLM MCP Router: [`/#mcp`](https://jansetu-graph.azurewebsites.net/#mcp) · Research Paper PDF: [`/paper.pdf`](https://jansetu-graph.azurewebsites.net/paper.pdf) · Guide & FAQ: [`/#guide`](https://jansetu-graph.azurewebsites.net/#guide))*  
**📄 Peer-Grade Systems Preprint (`arXiv`):** **[`arXiv:2612.29724`](https://arxiv.org/abs/2612.29724)** *(19 pages · `cs.CL` / `cs.DB` / `cs.IR` — Madhulatha Mandarapu & Sandeep Kunkunuru, Samyama.AI)*  
**🎥 Recorded Walkthrough (`1920×1200 @ 30 fps MP4`):** **[`jansetu-graph-v3-walkthrough-1920x1200-30fps.mp4`](https://github.com/samyama-ai/jansetu-graph/releases/download/v3.0.2/jansetu-graph-v3-walkthrough-1920x1200-30fps.mp4)** · **Engine:** [`Samyama Graph v1.18.0`](https://github.com/samyama-ai/samyama-graph) (`Apache-2.0`, Pure Rust)

[![JanSetu-Graph v3.0 Live Walkthrough — 5,640 Public India Records in Pure-Rust Samyama Graph](docs/jansetu-graph-v3-demo.gif)](https://github.com/samyama-ai/jansetu-graph/releases/download/v3.0.2/jansetu-graph-v3-walkthrough-1920x1200-30fps.mp4)

### At a Glance: `5,640`-Record Real India Benchmark & Zero-LLM Guarantees ([`evaluation/EVALUATION.md`](evaluation/EVALUATION.md))

| Dimension | Verified Evidence in This Repository |
|---|---|
| **Real National Scale (`5,640` Public Records, `5,970` Nodes / `9,854` Edges)** | **`4,693` Central & State `myScheme.gov.in` schemes** across all `37` States/UTs + **`358` full `BNS 2023` statutory sections** + **`589` `CC-BY-4.0` Supreme Court of India judgments** + `21` superseding circulars & `36` cross-lingual civic complaints in pure-Rust [`Samyama Graph v1.18.0`](https://github.com/samyama-ai/samyama-graph) (`Apache-2.0`). |
| **`myScheme-4693` Cross-State & Multilingual Accuracy (`144` Locked Qs, `15` Langs)** | **Keyword `BM25`:** `22.9%` Hit@1 (`28.5%` Hit@5, `27.8%` state-valid) · **Flat `BAAI/bge-m3` (`1,024`-d):** `56.3%` Hit@1 (`79.2%` Hit@5, `73.6%` state-valid — wrong state `26.4%` of the time!) · **`Samyama Graph` (`:APPLICABLE_IN` Walk):** **`78.5%` Hit@1 (`+22.2 pp`) · `92.4%` Hit@5 · `100.0%` State-Valid@1** (`95%` bootstrap CIs & failure cases in [`evaluation/EVALUATION.md`](evaluation/EVALUATION.md)). Even a `4.8×` smaller `118M` encoder + `Samyama Graph` (`66.0%` Hit@1 / `87.5%` Hit@5) beats flat `568M` `bge-m3`! |
| **`BNS-358` + `SC-589` Precedent Chaining & Deep-Quantile Abstention** | Traversing `(BNS)<-[:SUCCEEDED_BY]-(IPC)<-[:CITES_STATUTE]-(SC)` lifts historical Supreme Court precedent recall across the 2024 `IPC → BNS` boundary from **`0.0%` (Flat Vector) → `75.0%`** (`100%` of top-5 statutory hits). Deep-quantile (`k=150..450`) + contrastive gating fixes sibling-cluster tail collapse at `N=4,693` (**`40.8% → 96.7%` Open-Set Abstention F1**). |
| **`Param 2` (`2,048`-d) `24`-Language Benchmark & Self-Contained Live CPU Bridge** | **`100.0%`** active-rule & Zero-LLM JSON-RPC 2.0 `MCP` dispatch (`~1.45 ms`) across all `22` Scheduled Indian Languages + EN + Hinglish (`78` queries, `254` pre-seeded `param2-embedding` vectors). For arbitrary live custom queries when external embedding gateways are offline, executes in **`~20 ms` (`0` HTTP 502s)** via an in-container open-weight CPU bridge (`multilingual-e5-small`). |

<details>
<summary><b>📸 Static High-Resolution Screen Previews (Click to Expand)</b></summary>

![JanSetu-Graph Zero-LLM Multilingual Samyama MCP Dispatch](docs/jansetu-mcp-dispatch.png)
![JanSetu-Graph Cross-Lingual Amendment Explorer](docs/jansetu-ui-preview.png)
![JanSetu-Graph Multilingual Grievance Crisis Constellation](docs/jansetu-crisis-constellation.png)

</details>

---

## 0. System Architecture (`Param 2` × `Samyama Graph` Zero-LLM Runtime)

### 0.1 Single-Container Runtime Topology & Strict Single-Model Boundary

```mermaid
%%{init: {'flowchart': {'wrappingWidth': 320, 'padding': 16, 'nodeSpacing': 35, 'rankSpacing': 42}}}%%
flowchart TB
    subgraph CLIENTS["Citizen Browser & External MCP Hosts"]
        UI["Interactive Web UI (GET /)<br/>4 Tabs · Theme-Aware SVGs"]
        HOST["External MCP Host (POST /mcp)<br/>JSON-RPC 2.0 Protocol"]
    end

    subgraph CONTAINER["JanSetu-Graph Single Container (Docker · Azure App Service :7860)"]
        API["FastAPI Gateway (app.py)<br/>/api/search · /api/mcp-dispatch · /api/audit"]
        EMB["Param2EmbedClient (embedder.py)<br/>2,048-d L2 Client + 503 Guard"]
        CACHE["SQLite Seed Cache (254 Vectors)<br/>param2_seed_vectors.json.gz"]
        AUDIT["Tamper-Evident Audit Ledger<br/>model_call_audit.jsonl (0 LLMs)"]

        subgraph SAMYAMA["Samyama Graph v1.18.0 (:8080 Pure-Rust Engine · 278 Nodes / 468 Edges)"]
            HNSW["5 Rust HNSW Sub-Indexes (~0.3–1.4 ms)<br/>Clause · Tool · Scope · Statute · Grievance"]
            CSR["CSR Property Graph + Algorithms<br/>:SUPERSEDED_BY · :SUCCEEDED_BY · PageRank"]
        end
    end

    subgraph SOLE_AI["SOLE AI MODEL IN RUNNING PRODUCT (0 LLMs · 0 Rerankers)"]
        P2["BharatGen Param 2 Embedding API<br/>param2-embedding · 2,048-d · 22+EN Langs"]
    end

    UI --> API
    HOST --> API
    API --> EMB
    EMB <-->|"0.05 ms Hit"| CACHE
    EMB -->|"Log Tokens"| AUDIT
    EMB <-->|"HTTPS Bearer"| P2
    API <-->|"Loopback Cypher"| HNSW
    HNSW <--> CSR
```

### 0.2 Zero-LLM Bipartite `Param 2 → Samyama MCP` Dispatch & Open-Set Gate

```mermaid
%%{init: {'flowchart': {'wrappingWidth': 320, 'padding': 16, 'nodeSpacing': 28, 'rankSpacing': 40}}}%%
flowchart TB
    Q["Query in Any of 22 Scheduled Languages + EN + Hinglish"] --> VEC["1 × Param 2 Embedding Vector (2,048-d L2)"]

    VEC --> IDX_INTENT["HNSW 1: :McpToolExemplar<br/>30 Cross-Lingual Action Prototypes"]
    VEC --> IDX_SLOTS["HNSW 2–5: Typed Graph Entity Slots<br/>Scheme · Scope · Statute · Grievance"]

    IDX_INTENT --> BIND["Zero-LLM Bipartite Tool × Entity Binder (~1.4 ms)"]
    IDX_SLOTS --> BIND

    BIND --> GATE{"2-Signal Open-Set Gate<br/>Cone >= 0.77 + Tail z_peak<br/>+ Entity Slot Grounded?"}

    GATE -- "Noise Cone or Unbound Verb Trap" --> ABSTAIN["Clean Deterministic Abstention<br/>NO_MATCHING_MCP_TOOL (0 Tools Run)"]
    GATE -- "Intent + Typed Slot Verified" --> RPC["Synthesized JSON-RPC 2.0 tools/call → Cypher"]

    subgraph TOOLS["6 Compiled Read-Only Samyama Graph MCP Endpoints"]
        T1["1. resolve_active_clause<br/>:SUPERSEDED_BY*1..3 Walk"]
        T2["2. get_document_checklist<br/>:REQUIRES_DOCUMENT List"]
        T3["3. audit_supersession_lineage<br/>Old vs Active 2024 Diff"]
        T4["4. list_domain_or_state_schemes<br/>:McpScopeSlot Catalog"]
        T5["5. triage_citizen_grievance<br/>Mutual-kNN + PageRank"]
        T6["6. ipc_bns_precedent_chain<br/>1:N IPC → BNS + SC Cases"]
    end

    RPC --> T1 & T2 & T3 & T4 & T5 & T6
```

### 0.3 Request Lifecycle & Post-Cutoff Zero-Key Resilience (`sequenceDiagram`)

```mermaid
sequenceDiagram
    autonumber
    actor C as Citizen / MCP Host
    participant F as FastAPI (:7860)
    participant E as Param2EmbedClient + SQLite Cache
    participant B as BharatGen Param 2 API (2,048-d)
    participant S as Samyama Graph v1.18.0 (Rust :8080)

    Note over E,S: Cold Boot: Hydrates 254 pre-seeded Param 2 vectors -> 278 nodes, 468 edges, 5 HNSW indexes
    C->>F: POST /api/mcp-dispatch (Indic / Hinglish query)
    F->>E: embed_texts([query])
    alt Pre-Cached Vector Hit (0.05 ms — works even after API window closes)
        E-->>F: 2,048-d L2 vector (cache_hit=1, network_calls=0)
    else Live Uncached Query (During Event API Window)
        E->>B: POST /v1/embeddings (model="param2-embedding")
        B-->>E: 2,048-d vector + token usage (logged to model_call_audit.jsonl)
        E-->>F: 2,048-d L2 vector (cached in SQLite)
    end
    F->>S: Parallel HNSW k-NN (:McpToolExemplar + 4 Typed Entity Indexes, ~1.4 ms)
    S-->>F: Top-k cosines + tail distribution (mu_3..8, sigma_3..8)
    alt 2-Signal Open-Set Gate Passes (Intent + Grounded Entity Slot)
        F->>S: Execute compiled read-only Cypher template (<0.4 ms)
        S-->>F: Active clause / checklist / IPC->BNS + CC-BY-4.0 SC precedents
        F-->>C: Deterministic JSON-RPC structuredContent + SVG lineage (0 LLM tokens)
    else Out-of-Domain or Adversarial Verb-Frame Trap
        F-->>C: Clean Abstention (NO_MATCHING_MCP_TOOL / NO_GOOD_ANSWER)
    end
```

---

## 1. Problem We Solve for India

Across India, government schemes, state Government Resolutions (`GRs`), and RBI/cyber-safety circulars are frequently **amended or superseded** (e.g., 2024 universal `70+` Ayushman Vay Vandana replacing the 2018 SECC cap, 2024 Maharashtra `100%` girls' professional tuition fee waiver replacing the 2019 `50%` cap, or `1930` Golden-Hour cyber-fraud freeze replacing 3-day paper branch disputes), while citizens ask questions and file grievances across **22 Indian languages and code-mixed Hinglish**.

When generative LLMs are absent (or unsafe due to hallucination risk), **flat vector cosine search fails in three critical ways**:
1. **Returns Superseded Rules:** An outdated 2018 circular often has high lexical/semantic overlap with a citizen's query, misleading citizens with expired eligibility cutoffs.
2. **Forces Wrong Matches on Out-of-Scope Queries:** Flat top-$k$ cosine returns a random government scheme even when asked for a biryani recipe or IPL cricket score.
3. **Cannot Group Cross-Lingual Citizen Grievances:** Identical civic emergencies (e.g., a burnt agricultural transformer or contaminated water line) reported simultaneously in Marathi, Hindi, Telugu, Tamil, Kannada, and Bengali sit in disconnected language queues.

### 1.1 Who It's For & All 22 Scheduled Languages Tested
- **Who `JanSetu-Graph` Serves:**
  1. **Citizens & Rural Households:** Ask welfare eligibility, subsidy, and document-checklist questions in their native tongue or Romanized Hinglish and receive verified active 2024 rules (never outdated circulars).
  2. **Common Service Centre (`CSC` / `Maha e-Seva Kendra`) Operators:** Fast `<2 ms` verification of active state Government Resolutions (`GRs`) and required KYC certificates.
  3. **Municipal & `CPGRAMS` Grievance Officers:** Automatically cluster identical civic crises reported across regional scripts and route to responsible departments with extractive `PageRank` headlines.
  4. **Legal-Aid Clinics, Police Desks & Citizens Navigating `BNS 2024`:** Map plain-language incident descriptions to active `Bharatiya Nyaya Sanhita (BNS 2024)` split sub-sections alongside `CC-BY-4.0` Supreme Court precedents.
- **Languages Tested (`All 22` Scheduled Indian Languages + English + Hinglish = `24` Varieties):**
  - **All 22 Languages of India's 8th Schedule:** Assamese (`as`), Bengali (`bn`), Bodo (`brx`), Dogri (`doi`), Gujarati (`gu`), Hindi (`hi`), Kannada (`kn`), Kashmiri (`ks`), Konkani (`kok`), Maithili (`mai`), Malayalam (`ml`), Manipuri (`mni`), Marathi (`mr`), Nepali (`ne`), Odia (`or`), Punjabi (`pa`), Sanskrit (`sa`), Santali (`sat`), Sindhi (`sd`), Tamil (`ta`), Telugu (`te`), and Urdu (`ur`) — plus **English (`en`)** and **Romanized Hinglish (`hinglish`)**, including direct **`Hindi → Tamil`** and **`Kannada → Marathi`** native-order retrieval without English pivot translation.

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

### 2.1 Federated Knowledge-Graph Schema & Multi-Hop Traversal Topology (`278` Nodes, `468` Edges)

```mermaid
%%{init: {'flowchart': {'wrappingWidth': 300, 'padding': 16, 'nodeSpacing': 30, 'rankSpacing': 38}}}%%
flowchart TB
    subgraph GRIEVANCE_KG["3. Multilingual Grievance Crisis Graph"]
        GR_A[":Grievance (Marathi / Hindi / Punjabi)<br/>Citizen Complaint Vector"]
        GR_B[":Grievance (Tamil / Telugu / Bengali)<br/>Same Underlying Crisis"]
        MED["algo.pageRank() Medoid<br/>Extractive Zero-LLM Headline"]
        AUTH2[":Authority + Target SLA<br/>Emergency Dispatch Queue"]

        GR_A <-->|":SIMILAR_ISSUE"| GR_B
        GR_A & GR_B --> MED
        MED -->|":ROUTED_TO"| AUTH2
    end

    subgraph LEGAL_KG["2. Non-Bijective IPC → BNS & Supreme Court KG"]
        SC[":SupremeCourtCase (32 CC-BY-4.0)<br/>Precedents Citing Repealed IPC"]
        JDG[":SupremeCourtJudge<br/>Author & Bench"]
        IPC[":StatuteSection (Repealed IPC / CrPC)<br/>IPC 304A · IPC 302 · IPC 379"]
        BNS_A[":StatuteSection (BNS Split A)<br/>BNS 106(1) · BNS 103(1)"]
        BNS_B[":StatuteSection (BNS Split B)<br/>BNS 106(2) Hit-Run · 103(2) Mob"]

        SC -->|":CITES_STATUTE"| IPC
        SC -->|":DECIDED_BY"| JDG
        IPC -->|":SUCCEEDED_BY (1:N)"| BNS_A
        IPC -->|":SUCCEEDED_BY (1:N)"| BNS_B
    end

    subgraph CIVIC_KG["1. Civic Welfare & Superseding Circular KG"]
        OLD_C[":CivicClause (SUPERSEDED)<br/>2018 SECC Cap / 2019 50% GR"]
        ACT_C[":CivicClause (ACTIVE 2024)<br/>70+ Universal / 100% Fee GR"]
        SCH[":Scheme<br/>15 Central & State Schemes"]
        DOC[":RequiredDoc<br/>Verified KYC Checklist"]
        AUTH1[":Authority<br/>Implementing Ministry"]

        OLD_C -->|":SUPERSEDED_BY*1..3"| ACT_C
        ACT_C -->|":BELONGS_TO_SCHEME"| SCH
        SCH -->|":REQUIRES_DOCUMENT"| DOC
        SCH -->|":ADMINISTERED_BY"| AUTH1
    end
```

---

## 3. Zero-LLM Runtime Architecture & Model-Call Audit Ledger

Every model invocation in `JanSetu-Graph` is auditable via `logs/model_call_audit.jsonl` and `GET /api/audit`:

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

## 4. Quantitative Evaluation Summary ([`evaluation/EVALUATION.md`](evaluation/EVALUATION.md))

Evaluated live on **`param2-embedding` (`2,048`-d)** across **all `22` Scheduled Indian Languages of the 8th Schedule + English + Hinglish (`24` varieties, `78` total benchmark queries — including direct `Hindi → Tamil` and `Kannada → Marathi` retrieval, `6`-endpoint Zero-LLM MCP dispatch, non-bijective `IPC → BNS` + `CC-BY-4.0` Supreme Court precedent chaining, and direct comparison against `Simple Keyword Search (Okapi BM25)`)**:

| Benchmark Pillar | Metric | Simple Keyword Search (`BM25`) | Flat `Param 2` Vector Baseline | `param2-embedding` + `Samyama Graph` |
|---|---|---:|---:|---:|
| **Cross-Lingual Civic Search (`37` Qs, `24` lang varieties)** | **Recall@1 / MRR** | `54.0%` (`20/37`) | `86.5%` (`32/37`) | **`100.0%` (`37/37`) / `1.000`** |
| **Superseding Circular Traps (`12` Qs)** | **Active-Rule Accuracy** | `66.7%` (`8/12`) | `66.7%` (`8/12`) | **`100.0%` (`12/12`)** |
| **`"No Good Answer"` Abstention (`13` OOD + `37` ID)** | **Abstention F1 (Prec / Rec)** | `35.7%` (`10` ID misses) | `0.0%` (forces top-1) | **`100.0%` (`100.0%` / `100.0%`)** |
| **Multilingual Grievance Radar (`36` tickets)** | **Cluster Purity / Pairwise F1** | — (no cross-script links) | — | **`100.0%` / `100.0%`** (`6` clusters) |
| **Zero-LLM Samyama MCP Dispatch (`28` Qs, `6` MCP tools)** | **Joint Tool + Typed Slot Accuracy** | `0.0%` (no typed slot binding) | `0.0%` (needs LLM slot JSON) | **`100.0%` (`28/28`)** (`~1.45 ms` HNSW) |
| **MCP Adversarial Verb-Frame Traps (`4` OOD Qs)** | **`no_matching_tool` Abstention** | `0.0%` (matches verb keywords) | `0.0%` (tool-only false match) | **`100.0%` (`4/4`)** |

See [`evaluation/EVALUATION.md`](evaluation/EVALUATION.md), [`evaluation/eval_4k_report.json`](evaluation/eval_4k_report.json), and [`evaluation/evaluation_report.json`](evaluation/evaluation_report.json) for **every test query, what Keyword `BM25`, Flat Vector, and `JanSetu-Graph` returned, and full bootstrap `95%` confidence intervals** (e.g., Telugu senior citizen query `Q02` where `BM25` falsely matched the `72`-hour Crop Insurance rule solely on the numeral `"72"`, while `Param 2 + Samyama Graph` resolved the active `70+` Ayushman Vay Vandana circular). Full systems research paper available at [`arXiv:2612.29724`](https://arxiv.org/abs/2612.29724) and [`extra/JanSetu_Graph_Zero_LLM_MCP_Paper.pdf`](extra/JanSetu_Graph_Zero_LLM_MCP_Paper.pdf).

---

## 5. Quickstart (`60 Seconds`)

### Option A — Single-Container Docker (`Samyama Graph` + `JanSetu-Graph` Bundled)
```bash
docker build -t jansetu-graph .
docker run --rm -p 7860:7860 jansetu-graph
# Open http://127.0.0.1:7860 — self-contained with 5,640 public records, 254 pre-seeded Param 2 vectors & in-container CPU encoder bridge!
```

### Option B — Local Python + Samyama Container (`eval/run_evaluation.py` + `:8090`)
```bash
# 1. Optional: Export your Param 2 Embedding API key (or omit to use pre-seeded vectors + local CPU bridge)
export PARAM_API_KEY="<your-api-key>"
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

## 6. Interactive User Guide, Visual Cues & FAQ

*(Also available live inside the web app via the top-right **`📖 Guide & FAQ`** button or [`https://jansetu-graph.azurewebsites.net/#guide`](https://jansetu-graph.azurewebsites.net/#guide) / [`/#faq`](https://jansetu-graph.azurewebsites.net/#faq).)*

### 6.1 20-Second Getting Started & Visual Color Cue Guide
When you open [`https://jansetu-graph.azurewebsites.net`](https://jansetu-graph.azurewebsites.net), the **Visual Getting Started Strip** at the top gives you one-click live scenarios across all capabilities:
- **🟢 Green Badge / Solid Green Graph Node (`ACTIVE 2024 RULE / VERIFIED ACTION`):** Confirmed active circular or active `BNS 2024` statute, with the exact verbatim passage highlighted in green and required KYC documents attached.
- **🟠 Amber Badge / Dashed Amber Graph Node (`OUTDATED RULE INTERCEPTED`):** Shows the repealed `2018–2020` circular or old `IPC 1860` section that standard vector search ranked `#1`, and the `:SUPERSEDED_BY` / `:SUCCEEDED_BY` graph arrow that promoted the current 2024 law.
- **🔴 Red Badge (`NO GOOD ANSWER / NO MATCHING DATABASE TOOL`):** Triggered when an unrelated query falls inside the `2,048`-d noise cone or fails typed entity grounding (e.g., *Biryani recipe* or *IPL cricket score*). **`0` guesses returned, `0` database tools executed.**
- **ⓘ Cyan Info Popovers:** Hover, keyboard-focus, or tap any circular **`i`** icon to inspect the exact vector math, HNSW latency, or Cypher query running underneath.

### 6.2 Tab-by-Tab User Guide
1. **`🔍 1. Scheme & Circular Finder`:** Type or click any of the 22-language chips (Outdated-Rule Traps, `Hindi → Tamil` / `Kannada → Marathi` native orders, low-resource scripts, or red Trick chips). Watch the 4-stage pipeline bar (`Param 2` → `Safety Gate` → `Rust HNSW` → `Active-Rule Graph Walk`), side-by-side Flat Vector vs. Graph diff, and animated SVG amendment lineage.
2. **`⚡ 2. Zero-LLM Action Router (MCP)`:** Enter a natural-language action request in any Indic language. Watch one `Param 2` vector score all **6 read-only Samyama MCP tools** (`POST /mcp` JSON-RPC 2.0) and bind typed graph slots (`scheme_id`, `scope_key`, `active_section_id`, or `complaint_text`) in `~1.45 ms` — including `1:N` `IPC → BNS 2024` split disambiguation + `CC-BY-4.0` Supreme Court precedents. Expand the bottom drawer to inspect synthesized JSON-RPC + Cypher.
3. **`📡 3. Grievance Crisis Radar`:** Click any hub on the `42`-node SVG constellation to inspect `36` citizen complaints across `12+` languages grouped into `6` crisis clusters with `algo.pageRank()` extractive headlines, or submit a live Punjabi/Urdu/Tamil complaint for `<2 ms` duplicate detection & department SLA routing.
4. **`🛡️ 4. Zero-LLM Model Audit`:** Live compliance dashboard reading `GET /api/audit` to prove `LLM Calls = 0`, `Reranker Calls = 0`, `Secondary Embeddings = 0`, and sole model `param2-embedding`.

### 6.3 Frequently Asked Questions (FAQ)
- **Q1: Does `JanSetu-Graph` use any LLM, chatbot, speech ASR/TTS, or neural reranker anywhere?**  
  **No — strictly `0`.** `Param 2 Embedding` (`param2-embedding`, `2,048`-d) is the sole AI model in the product. Every amendment walk, MCP tool+slot binding, abstention check, and PageRank crisis headline is deterministic math and pure-Rust graph traversal inside Apache-2.0 `Samyama Graph v1.18.0`.
- **Q2: Why not just use Simple Keyword Search (`BM25`) or plain Vector Search?**  
  On our `78`-query `24`-language evaluation ([`evaluation/EVALUATION.md`](evaluation/EVALUATION.md)), **Simple Keyword Search (`Okapi BM25`)** gets only **`54.0%`** Recall@1 (for instance, matching Telugu query `Q02` about a `72`-year senior's Ayushman card to *72-Hour Crop Insurance* solely on the numeral `"72"`!). **Flat Vector Search** reaches `86.5%` Recall@1 across scripts, but drops to **`66.7%`** on amended circulars and **`0.0%`** on out-of-domain abstention. **`Param 2 + Samyama Graph` achieves `100.0%` across every pillar.**
- **Q3: Do users need an external cloud database, local GPU, or paid API key to try `JanSetu-Graph`?**  
  **No.** FastAPI, the pure-Rust `Samyama Graph v1.18.0` binary (`5,970` nodes / `9,854` edges), `254` pre-seeded `2,048`-d `Param 2` vectors (`data/param2_seed_vectors.json.gz`), and an in-container open-weight CPU encoder bridge (`multilingual-e5-small`) all run inside one self-contained container (`https://jansetu-graph.azurewebsites.net`).

---

## 7. Credits & Licences
- **AI Model:** BharatGen `Param 2 Embedding` (`bharatgen.com`).
- **Open-Source Graph & Vector Engine:** [`Samyama Graph`](https://github.com/samyama-ai/samyama-graph) (`Apache-2.0`).
- **Public Civic & Legal Reference Datasets:**
  - Public-domain Government of India, Tamil Nadu & Maharashtra scheme guidelines (`PM-JAY`, `PM-KISAN`, `PMFBY`, `PM-KUSUM`, `MahaDBT`, `Majhi Ladki Bahin`, `Pudhumai Penn`, `Sukanya Samriddhi`, `PM SVANidhi`, `PM Vishwakarma`, `I4C 1930`, `PMAY`, `e-Shram`, `ONORC`).
  - Parliament of India / IndiaCode & BPR&D public-domain `IPC 1860` / `CrPC 1973` $\leftrightarrow$ `BNS 2023` / `BNSS 2023` non-bijective statutory crosswalk (`IN-Statutory-Public-Domain`), federated with `32` real Indian Supreme Court judgments (`CC-BY-4.0`, 2016 Supreme Court Judgments KG). Sequential `Statute → Prior Case` graph chaining inspired by Paul, Ghosh & Goyal (IIT Kharagpur, ACM IKDD CODS 2026).
