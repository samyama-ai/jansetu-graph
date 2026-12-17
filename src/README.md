# `src/` — JanSetu-Graph (`जनसेतु`) Source Modules

To keep both standard Python packaging (`jansetu/` + `app.py`, used by `Dockerfile` and `uvicorn app:app`) and the official BharatGen Embeddathon `src/` layout immediately navigable for judges, every core runtime module is indexed here and re-exported directly:

| Module |Canonical Implementation | Responsibility |
|---|---|---|
| [`src/app.py`](app.py) | [`../app.py`](../app.py) | FastAPI HTTP + JSON-RPC 2.0 MCP server (`GET /`, `POST /mcp`, `/api/search`, `/api/mcp-dispatch`, `/api/grievances`, `/api/audit`) |
| [`src/embedder.py`](embedder.py) | [`../jansetu/embedder.py`](../jansetu/embedder.py) | Exclusive `Param 2 Embedding` (`2,048`-d L2) HTTP client, `254`-vector SQLite seed cache, and `logs/model_call_audit.jsonl` zero-LLM compliance ledger |
| [`src/graph_engine.py`](graph_engine.py) | [`../jansetu/graph_engine.py`](../jansetu/graph_engine.py) | `Samyama Graph v1.18.0` Cypher + HNSW orchestration (`:SUPERSEDED_BY*1..3` active-rule walk, 2-signal `"No Good Answer"` abstention gate, Mutual-$k$NN + `algo.pageRank()` medoids) |
| [`src/mcp_router.py`](mcp_router.py) | [`../jansetu/mcp_router.py`](../jansetu/mcp_router.py) | Zero-LLM Bipartite `:McpToolExemplar × :TypedEntity` router compiling 6 read-only Samyama Graph MCP endpoints (`~1.45 ms` HNSW, `0` LLMs) |
| [`src/legal_kg_seed.py`](legal_kg_seed.py) | [`../jansetu/legal_kg_seed.py`](../jansetu/legal_kg_seed.py) | Federated non-bijective `IPC 1860 / CrPC 1973 -> BNS / BNSS 2024` statutory crosswalk (`38` statutes, `1:N` split edges) + `32` `CC-BY-4.0` Supreme Court of India precedents |
| [`src/ui_template.py`](ui_template.py) | [`../jansetu/ui_template.py`](../jansetu/ui_template.py) | Self-contained 4-tab Dark/Light multilingual dashboard with dynamic SVG lineage subgraphs, viewport-clamped `ⓘ` popovers, and `0` external CDN dependencies |
