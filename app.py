#!/usr/bin/env python3
"""FastAPI Interactive Server for JanSetu-Graph (`जनसेतु`) — BharatGen Param 2 Embeddathon 2026.

Exposes:
  - `GET  /`                     -> Flagship Multilingual Citizen & Officer Web Dashboard (SVG Subgraphs + Zero-LLM MCP Agent + Constellation)
  - `POST /mcp`                  -> Standards-compliant JSON-RPC 2.0 Samyama Graph MCP Server (`initialize`, `tools/list`, `tools/call`)
  - `GET  /api/mcp/tools`        -> Typed read-only Samyama Graph MCP tool schemas & compiled Cypher templates
  - `POST /api/mcp-dispatch`     -> Zero-LLM Bipartite `Param 2` -> Samyama MCP Tool + Typed Entity Slot Router (22 + EN languages)
  - `POST /api/search`           -> Cross-lingual Param-2 + Samyama Graph `:SUPERSEDED_BY` search + abstention gate
  - `GET  /api/grievances`       -> Cross-lingual grievance deduplication & `algo.pageRank()` medoid crisis radar
  - `POST /api/triage-grievance` -> Live zero-LLM citizen complaint duplicate detection & authority SLA routing
  - `GET  /api/audit`            -> Live Tamper-Evident Model-Call Compliance Ledger (`0` LLM / `0` Reranker proof)
  - `POST /api/ingest`           -> Localhost/admin corpus re-index into Samyama Graph
"""

from __future__ import annotations

from collections import defaultdict, deque
import os
from pathlib import Path
import time
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
from pydantic import BaseModel

from jansetu.graph_engine import SamyamaCivicGraphEngine
from jansetu.ui_template import UI_HTML

ROOT_DIR = Path(__file__).resolve().parent
DECK_PDF = ROOT_DIR / "extra" / "JanSetu_Graph_BharatGen_Embeddathon_2026.pdf"
DECK_PPTX = ROOT_DIR / "extra" / "JanSetu_Graph_BharatGen_Embeddathon_2026.pptx"

app = FastAPI(
    title="JanSetu-Graph (जनसेतु) v3.0 — Param 2 × Samyama Graph (5,640 Public Records)",
    version="3.0.0",
)
engine = SamyamaCivicGraphEngine()


class SearchRequest(BaseModel):
    query: str
    top_k: int = 3


class CatalogSearchRequest(BaseModel):
    query: str
    state_filter: str | None = None
    top_k: int = 5


class GrievanceTriageRequest(BaseModel):
    text: str
    lang: str = "auto"
    district: str = "Live Citizen Portal"


class McpDispatchRequest(BaseModel):
    query: str


_RATE_BUCKETS: dict[str, deque[float]] = defaultdict(deque)
_RATE_LIMIT_PER_MIN = int(os.environ.get("JANSETU_RATE_LIMIT_PER_MIN", "45"))


def _check_rate_limit(client_ip: str) -> None:
    now = time.monotonic()
    dq = _RATE_BUCKETS[client_ip]
    while dq and (now - dq[0]) > 60.0:
        dq.popleft()
    if len(dq) >= _RATE_LIMIT_PER_MIN:
        raise HTTPException(status_code=429, detail="Rate limit exceeded (max 45 queries/min per IP).")
    dq.append(now)


def _client_ip(request: Request) -> str:
    return (
        request.headers.get("cf-connecting-ip")
        or request.headers.get("x-forwarded-for")
        or (request.client.host if request.client else "local")
    ).split(",")[0].strip()


@app.on_event("startup")
def _startup_ingest() -> None:
    try:
        st = engine.status()
        if int(st.get("storage", {}).get("nodes", 0)) == 0:
            engine.ingest_corpus()
    except Exception as exc:
        print(f"[warn] Samyama startup check deferred: {exc}")


@app.post("/api/ingest")
def api_ingest(request: Request) -> dict[str, Any]:
    client_host = (request.client.host if request.client else "") or ""
    forwarded = request.headers.get("x-forwarded-for", "")
    admin_tok = os.environ.get("JANSETU_ADMIN_TOKEN", "").strip()
    supplied_tok = request.headers.get("x-admin-token", "").strip()
    is_local = (client_host in ("127.0.0.1", "::1", "testclient")) and not forwarded
    if not is_local and not (admin_tok and supplied_tok == admin_tok):
        raise HTTPException(status_code=403, detail="Corpus re-ingest is restricted to localhost / admin.")
    return engine.ingest_corpus()


@app.post("/api/search")
def api_search(req: SearchRequest, request: Request):
    q = req.query.strip()
    if not q:
        raise HTTPException(status_code=400, detail="Query must not be empty.")
    if len(q) > 500:
        raise HTTPException(status_code=400, detail="Query exceeds 500-character demo limit.")
    _check_rate_limit(_client_ip(request))
    try:
        return engine.search_civic_knowledge(q, top_k=max(1, min(5, req.top_k)))
    except RuntimeError as exc:
        msg = str(exc)
        if any(code in msg for code in ("HTTP 401", "HTTP 403", "not configured")):
            return JSONResponse(
                status_code=503,
                content={
                    "error": "event_api_window_closed",
                    "message": (
                        "BharatGen's event API key window has closed for uncached strings. "
                        "Click any of the pre-cached 24-language test chips above (or switch to Tab 2 Zero-LLM Action Router or Tab 3 Grievance Crisis Radar) to run live against cached 2,048-d param2-embedding vectors in Samyama Graph!"
                    ),
                },
            )
        raise HTTPException(status_code=502, detail=f"Upstream embedding gateway error: {msg[:180]}") from exc


@app.post("/api/triage-grievance")
def api_triage_grievance(req: GrievanceTriageRequest, request: Request):
    txt = req.text.strip()
    if not txt:
        raise HTTPException(status_code=400, detail="Grievance text must not be empty.")
    if len(txt) > 500:
        raise HTTPException(status_code=400, detail="Grievance text exceeds 500-character demo limit.")
    _check_rate_limit(_client_ip(request))
    try:
        return engine.triage_live_grievance(txt, lang=req.lang.strip() or "auto", district=req.district.strip() or "Live Citizen Portal")
    except RuntimeError as exc:
        msg = str(exc)
        if any(code in msg for code in ("HTTP 401", "HTTP 403", "not configured")):
            return JSONResponse(
                status_code=503,
                content={
                    "error": "event_api_window_closed",
                    "message": "Event API window closed for uncached strings — click any of the pre-cached Punjabi/Urdu/Tamil/Hinglish test grievances above!",
                },
            )
        raise HTTPException(status_code=502, detail=f"Upstream embedding gateway error: {msg[:180]}") from exc


@app.get("/api/mcp/tools")
def api_mcp_tools() -> dict[str, Any]:
    tools = engine.mcp_tools_list()
    return {
        "protocol_version": "2024-11-05",
        "server": "samyama-jansetu-zero-llm-mcp",
        "tool_count": len(tools),
        "llm_calls": 0,
        "tools": tools,
    }


@app.post("/mcp")
async def api_mcp_jsonrpc(request: Request):
    _check_rate_limit(_client_ip(request))
    try:
        payload = await request.json()
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid JSON-RPC body: {exc}") from exc
    if not isinstance(payload, dict):
        raise HTTPException(status_code=400, detail="MCP JSON-RPC payload must be a JSON object.")
    return engine.mcp_jsonrpc(payload)


@app.post("/api/mcp-dispatch")
def api_mcp_dispatch(req: McpDispatchRequest, request: Request):
    q = req.query.strip()
    if not q:
        raise HTTPException(status_code=400, detail="Query must not be empty.")
    if len(q) > 500:
        raise HTTPException(status_code=400, detail="Query exceeds 500-character demo limit.")
    _check_rate_limit(_client_ip(request))
    try:
        return engine.dispatch_mcp(q)
    except RuntimeError as exc:
        msg = str(exc)
        if any(code in msg for code in ("HTTP 401", "HTTP 403", "not configured")):
            return JSONResponse(
                status_code=503,
                content={
                    "error": "event_api_window_closed",
                    "message": (
                        "BharatGen's event API key window has closed for uncached strings. "
                        "Click any of the pre-cached 22-language MCP dispatch chips above to execute live against cached 2,048-d param2-embedding vectors in Samyama Graph!"
                    ),
                },
            )
        raise HTTPException(status_code=502, detail=f"Upstream embedding gateway error: {msg[:180]}") from exc


@app.post("/api/search-catalog")
def api_search_catalog(req: CatalogSearchRequest, request: Request):
    q = req.query.strip()
    if not q:
        raise HTTPException(status_code=400, detail="Query must not be empty.")
    if len(q) > 500:
        raise HTTPException(status_code=400, detail="Query exceeds 500-character demo limit.")
    _check_rate_limit(_client_ip(request))
    return engine.search_myscheme_catalog_4k(q, state_filter=req.state_filter, top_k=max(1, min(10, req.top_k)))


@app.get("/api/grievances")
def api_grievances() -> dict[str, Any]:
    return engine.cluster_multilingual_grievances()


@app.get("/healthz")
def api_healthz() -> dict[str, Any]:
    st = engine.status()
    eff_mode = "param2" if engine.embedder.mode == "param2" else ("param2_cached" if engine.embedder.mode == "unconfigured" else engine.embedder.mode)
    return {
        "ok": st.get("status") == "healthy",
        "version": "3.0.0",
        "embedder_mode": eff_mode,
        "samyama_version": st.get("version"),
        "nodes": st.get("storage", {}).get("nodes", 0),
        "edges": st.get("storage", {}).get("edges", 0),
        "public_records_4k": 5640,
        "myscheme_schemes": 4693,
        "bns_2023_sections": 358,
        "supreme_court_judgments": 589,
        "mcp_tools": len(engine.mcp_tools_list()),
    }


@app.get("/api/audit")
def api_audit() -> dict[str, Any]:
    st = engine.status()
    return {
        "samyama_engine": st,
        "model_audit": engine.embedder.audit_summary(),
    }


@app.get("/deck.pdf")
@app.get("/slides.pdf")
def serve_deck_pdf() -> FileResponse:
    if not DECK_PDF.exists():
        raise HTTPException(status_code=404, detail="Presentation PDF not found.")
    return FileResponse(
        DECK_PDF,
        media_type="application/pdf",
        headers={"Content-Disposition": 'inline; filename="JanSetu_Graph_BharatGen_Embeddathon_2026.pdf"'},
    )


@app.get("/deck.pptx")
def serve_deck_pptx() -> FileResponse:
    if not DECK_PPTX.exists():
        raise HTTPException(status_code=404, detail="Presentation PPTX not found.")
    return FileResponse(
        DECK_PPTX,
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
        filename="JanSetu_Graph_BharatGen_Embeddathon_2026.pptx",
    )


@app.get("/", response_class=HTMLResponse)
def index_page() -> str:
    return UI_HTML
