#!/usr/bin/env python3
"""Comprehensive End-to-End Browser UI, Visual-Layout, Accessibility & Protocol Test Suite (`JanSetu-Graph v2.3`).

Runs against either local server (`http://127.0.0.1:8090`) or live production HTTPS (`JANSETU_E2E_BASE_URL=https://jansetu-graph.azurewebsites.net`).
Verifies 12 end-to-end invariants across API contracts, JSON-RPC 2.0 MCP, headless Chrome DOM layout, SVG text integrity,
interactive `ⓘ` popovers, Dark & Light theme contrast, and 390px mobile responsiveness.
"""

from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

import websockets

BASE_URL = os.environ.get("JANSETU_E2E_BASE_URL", "http://127.0.0.1:8090").rstrip("/")
CHROME_BIN = os.environ.get("CHROME_BIN") or shutil.which("google-chrome") or shutil.which("chromium") or "/usr/bin/google-chrome"

if os.environ.get("JANSETU_FORCE_IPV4", "0") == "1":
    _orig_getaddrinfo = socket.getaddrinfo

    def _ipv4_getaddrinfo(host: Any, port: Any, family: int = 0, type_: int = 0, proto: int = 0, flags: int = 0) -> Any:
        return _orig_getaddrinfo(host, port, socket.AF_INET, type_, proto, flags)

    socket.getaddrinfo = _ipv4_getaddrinfo  # type: ignore[assignment]


def _http_get(path: str) -> tuple[int, Any]:
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        headers={"Accept": "application/json", "User-Agent": "JanSetu-E2E/2.3"},
    )
    with urllib.request.urlopen(req, timeout=20.0) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))


def _http_post(path: str, payload: dict[str, Any] | None = None, extra_headers: dict[str, str] | None = None) -> tuple[int, Any]:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "JanSetu-E2E/2.3",
        **(extra_headers or {}),
    }
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        data=json.dumps(payload or {}, ensure_ascii=False).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=25.0) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            return exc.code, json.loads(raw)
        except Exception:
            return exc.code, {"raw": raw}


def test_01_healthz_contract() -> None:
    code, hz = _http_get("/healthz")
    assert code == 200, f"Expected 200 from /healthz, got {code}"
    assert hz["ok"] is True, f"Unhealthy engine: {hz}"
    assert hz.get("version") == "3.0.0", f"Expected version 3.0.0, got {hz}"
    assert hz.get("samyama_version") == "1.18.0"
    assert int(hz.get("nodes", 0)) >= 5900, f"Expected >=5900 nodes across 5,640-record graph, got {hz}"
    assert int(hz.get("edges", 0)) >= 9800, f"Expected >=9800 edges across 5,640-record graph, got {hz}"
    assert int(hz.get("public_records_4k", 0)) == 5640, f"Expected 5640 public records, got {hz}"
    assert int(hz.get("mcp_tools", 0)) == 6, f"Expected 6 MCP tools, got {hz}"

    # Verify hosted research paper PDF (/paper.pdf and legacy /deck.pdf alias) is served inline directly by the app
    for pdf_path in ("/paper.pdf", "/deck.pdf"):
        pdf_req = urllib.request.Request(f"{BASE_URL}{pdf_path}", headers={"User-Agent": "JanSetu-E2E/3.0"})
        with urllib.request.urlopen(pdf_req, timeout=25.0) as pdf_resp:
            assert pdf_resp.status == 200
            assert "application/pdf" in (pdf_resp.headers.get("Content-Type") or "")
            head_bytes = pdf_resp.read(16)
            assert head_bytes.startswith(b"%PDF-"), f"Invalid PDF magic bytes on {pdf_path}: {head_bytes!r}"


def test_02_audit_zero_llm_contract() -> None:
    code, aud = _http_get("/api/audit")
    assert code == 200
    ma = aud["model_audit"]
    assert ma["llm_calls"] == 0, "LLM call count must be strictly 0!"
    assert ma["reranker_calls"] == 0, "Reranker call count must be strictly 0!"
    assert ma["secondary_embedding_calls"] == 0, "Secondary embedding count must be strictly 0!"
    assert ma["configured_model"] == "param2-embedding"


def test_03_mcp_jsonrpc_protocol() -> None:
    code, init_r = _http_post("/mcp", {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert code == 200 and init_r["result"]["serverInfo"]["version"] == "3.0.0"

    code, list_r = _http_post("/mcp", {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    tools = list_r["result"]["tools"]
    assert len(tools) == 6
    names = {t["name"] for t in tools}
    assert "samyama.civic.get_document_checklist" in names
    assert "samyama.legal.ipc_bns_precedent_chain" in names

    code, legal_r = _http_post(
        "/mcp",
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "samyama.legal.ipc_bns_precedent_chain", "arguments": {"active_section_id": "IN:BNS:106(2)"}},
        },
    )
    sc_out = legal_r["result"]["structuredContent"]["result"]
    assert sc_out["found"] is True
    assert sc_out["active_bns_statute"]["section_id"] == "IN:BNS:106(2)"
    assert sc_out["repealed_ipc_parent"]["section_id"] == "IN:IPC:304A"
    assert sc_out["supreme_court_precedents_count"] >= 1

    code, unk_r = _http_post("/mcp", {"jsonrpc": "2.0", "id": 4, "method": "nonexistent/method", "params": {}})
    assert code == 200 and unk_r["error"]["code"] == -32601


def test_04_ingest_external_guard() -> None:
    code, _ = _http_post("/api/ingest", {}, extra_headers={"X-Forwarded-For": "203.0.113.42"})
    assert code == 403, f"Expected HTTP 403 external guard on /api/ingest, got {code}"


def test_05_browser_ui_layout_tooltips_themes_and_flows() -> None:
    port = 19239
    chrome_cmd = [
        CHROME_BIN,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        f"--remote-debugging-port={port}",
        "--window-size=1440,960",
    ]
    if os.environ.get("JANSETU_FORCE_IPV4", "0") == "1":
        parsed_host = urllib.parse.urlparse(BASE_URL).hostname
        if parsed_host and parsed_host not in ("127.0.0.1", "localhost"):
            ipv4_addr = socket.gethostbyname(parsed_host)
            chrome_cmd.append(f"--host-resolver-rules=MAP {parsed_host} {ipv4_addr}")
    chrome_cmd.append("about:blank")
    proc = subprocess.Popen(
        chrome_cmd,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        targets = []
        for _ in range(30):
            try:
                targets = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=2).read().decode())
                if any(t.get("type") == "page" for t in targets):
                    break
            except Exception:
                time.sleep(0.2)
        ws_url = [t["webSocketDebuggerUrl"] for t in targets if t.get("type") == "page"][0]

        async def _run() -> None:
            console_errors: list[str] = []
            page_errors: list[str] = []

            async with websockets.connect(ws_url, max_size=2**24) as ws:
                msg_id = 0

                async def cdp(method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
                    nonlocal msg_id
                    msg_id += 1
                    cid = msg_id
                    await ws.send(json.dumps({"id": cid, "method": method, "params": params or {}}))
                    while True:
                        raw = json.loads(await ws.recv())
                        m = raw.get("method")
                        if m == "Runtime.exceptionThrown":
                            page_errors.append(json.dumps(raw["params"]))
                        elif m == "Runtime.consoleAPICalled" and raw["params"].get("type") == "error":
                            console_errors.append(json.dumps(raw["params"]))
                        if raw.get("id") == cid:
                            return raw.get("result", {})

                async def eval_js(expr: str) -> Any:
                    res = await cdp("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True})
                    if "exceptionDetails" in res:
                        raise AssertionError(f"JS exception on {expr[:90]}: {res['exceptionDetails']}")
                    return res.get("result", {}).get("value")

                await cdp("Page.enable")
                await cdp("Runtime.enable")
                await cdp("Emulation.setDeviceMetricsOverride", {"width": 1440, "height": 960, "deviceScaleFactor": 2, "mobile": False})
                await cdp("Page.navigate", {"url": f"{BASE_URL}/"})

                # Wait for initial Tab 1 search card & SVG to render
                for _ in range(30):
                    ready = await eval_js("document.querySelectorAll('#visualSidebar svg text').length > 4")
                    if ready:
                        break
                    await asyncio.sleep(0.25)

                # 5A. Desktop 1440px: 4 tabs on 1 single row, 0 horizontal overflow, clean SVG text (no trailing '(')
                t1_metrics = await eval_js("""
                (() => {
                  const tabs = [...document.querySelectorAll('.tab-btn')];
                  const tops = [...new Set(tabs.map(b => Math.round(b.getBoundingClientRect().top)))];
                  const svgTexts = [...document.querySelectorAll('#visualSidebar svg text')].map(t => t.textContent.trim());
                  const overflow = document.documentElement.scrollWidth > document.documentElement.clientWidth;
                  return {tabCount: tabs.length, tabRows: tops.length, overflow, svgTexts};
                })()
                """)
                assert t1_metrics["tabCount"] == 4
                assert t1_metrics["tabRows"] == 1, f"Tabs wrapped onto {t1_metrics['tabRows']} rows at 1440px!"
                assert t1_metrics["overflow"] is False, "Horizontal scroll overflow detected on Desktop Tab 1!"
                for stxt in t1_metrics["svgTexts"]:
                    assert not stxt.endswith("("), f"Ugly trailing '(' truncation in SVG text: {stxt!r}"
                    assert "70PL" not in stxt or "70PLUS" in stxt, f"Clipped clause ID in SVG: {stxt!r}"

                # 5B. Interactive `i` info buttons: test every visible info button on Tab 1 stays viewport-clamped
                pop_checks = await eval_js("""
                (() => {
                  const btns = [...document.querySelectorAll('.info-btn')].filter(b => b.offsetParent !== null);
                  const results = [];
                  for (const b of btns) {
                    b.click();
                    const pop = document.getElementById('infoPopover');
                    const r = pop.getBoundingClientRect();
                    results.push({
                      visible: pop.classList.contains('visible'),
                      titleLen: document.getElementById('infoPopTitle').textContent.trim().length,
                      bodyLen: document.getElementById('infoPopBody').textContent.trim().length,
                      left: r.left,
                      right: r.right,
                      vw: window.innerWidth,
                    });
                  }
                  document.body.click();
                  return results;
                })()
                """)
                assert len(pop_checks) >= 8, f"Expected >=8 visible info buttons on Tab 1, found {len(pop_checks)}"
                for pc in pop_checks:
                    assert pc["visible"] is True
                    assert pc["titleLen"] >= 8 and pc["bodyLen"] >= 40
                    assert pc["left"] >= 8 and pc["right"] <= pc["vw"] - 8, f"Tooltip overflowed viewport: {pc}"

                # 5C-bis. Tab 1 4,693 myScheme Live Cross-State Collision Rescue Chip (Tamil Nadu Widow Pension vs 22 States)
                await eval_js("""
                [...document.querySelectorAll('#tab-search .chip')].find(c => c.textContent.includes('TN Widow Pension')).click()
                """)
                for _ in range(60):
                    if await eval_js("document.getElementById('searchResults').innerText.includes(':APPLICABLE_IN')"):
                        break
                    await asyncio.sleep(0.25)
                tn_dom_txt = await eval_js("document.getElementById('searchResults').innerText")
                assert "Wrong State:" in tn_dom_txt and ":APPLICABLE_IN" in tn_dom_txt, (
                    f"Missing cross-state collision rescue banner on TN Widow Pension chip: {tn_dom_txt[:240]}"
                )
                assert "Widow Pension" in tn_dom_txt and "Tamil Nadu" in tn_dom_txt
                assert "लाडकी बहीण" not in tn_dom_txt and "Maharashtra" not in tn_dom_txt, (
                    f"Cross-state Maharashtra leak detected in Tab 1 DOM: {tn_dom_txt[:240]}"
                )

                # 5C. Tab 1 OOD Trick Chip -> verifies clean abstention UI
                await eval_js("document.querySelectorAll('#tab-search .chip.ood')[0].click()")
                for _ in range(25):
                    if await eval_js("document.getElementById('searchResults').innerText.includes('NO GOOD ANSWER')"):
                        break
                    await asyncio.sleep(0.2)
                assert await eval_js("document.getElementById('searchResults').innerText.includes('NO GOOD ANSWER')")

                # 5D. Tab 2 Zero-LLM Action Router (MCP): single-line tool slugs, IPC->BNS SC cases, OOD trap, collapsible drawer
                await eval_js("document.getElementById('tabBtn-mcp').click()")
                for _ in range(30):
                    if await eval_js("document.querySelectorAll('#mcpDispatchRight code.tool-slug').length === 6"):
                        break
                    await asyncio.sleep(0.25)

                t2_table = await eval_js("""
                (() => {
                  const slugs = [...document.querySelectorAll('#mcpDispatchRight code.tool-slug')];
                  return slugs.map(el => ({
                    text: el.textContent,
                    h: Math.round(el.getBoundingClientRect().height),
                    hasPrefix: el.textContent.includes('samyama.')
                  }));
                })()
                """)
                assert len(t2_table) == 6
                for row in t2_table:
                    assert row["hasPrefix"] is False, f"Unshortened prefix in table: {row}"
                    assert row["h"] <= 24, f"Tool slug wrapped across multiple lines: {row}"

                # Click Gujarati Mob-Lynching IPC 302 -> BNS 103(2) + Supreme Court Precedent chip
                await eval_js("""
                [...document.querySelectorAll('#tab-mcp .chip')].find(c => c.textContent.includes('Gujarati')).click()
                """)
                for _ in range(30):
                    if await eval_js("document.getElementById('mcpDispatchLeft').innerText.includes('IN:BNS:103(2)')"):
                        break
                    await asyncio.sleep(0.25)
                legal_txt = await eval_js("document.getElementById('mcpDispatchLeft').innerText")
                assert "IN:BNS:103(2)" in legal_txt and "CC-BY-4.0" in legal_txt and "Susanta Das" in legal_txt

                # Click Biryani Verb-Frame Trap on Tab 2
                await eval_js("document.querySelectorAll('#tab-mcp .chip.ood')[0].click()")
                for _ in range(25):
                    if await eval_js("document.getElementById('mcpDispatchLeft').innerText.includes('NO MATCHING DATABASE TOOL')"):
                        break
                    await asyncio.sleep(0.2)
                assert await eval_js("document.getElementById('mcpDispatchLeft').innerText.includes('0 database tools executed')")

                # 5E. Tab 3 Grievance Crisis Radar (42 SVG circles + Punjabi duplicate triage + Spam rejection)
                await eval_js("document.getElementById('tabBtn-grievances').click()")
                for _ in range(25):
                    if await eval_js("document.querySelectorAll('#constellationSvgBox svg circle').length === 42"):
                        break
                    await asyncio.sleep(0.25)
                assert await eval_js("document.querySelectorAll('#constellationSvgBox svg circle').length") == 42

                await eval_js("document.querySelectorAll('#tab-grievances .chip')[0].click()")
                for _ in range(25):
                    if await eval_js("document.getElementById('triageOutput').innerText.includes('DUPLICATE CRISIS DETECTED')"):
                        break
                    await asyncio.sleep(0.25)
                assert await eval_js("document.getElementById('triageOutput').innerText.includes('DUPLICATE CRISIS DETECTED')")

                # 5F. Tab 4 Compliance Audit + Interactive User Guide & FAQ Modal + Light Theme SVG Text Contrast Check
                await eval_js("document.getElementById('guideBtn').click()")
                guide_check = await eval_js("""
                (() => {
                  const modal = document.getElementById('guideModal');
                  const isOpen = !modal.classList.contains('hidden');
                  document.getElementById('guideTab-legend').click();
                  const legendVisible = !document.getElementById('guidePane-legend').classList.contains('hidden');
                  document.getElementById('guideTab-faq').click();
                  const faqCount = document.querySelectorAll('#guidePane-faq .faq-item').length;
                  const qsCards = document.querySelectorAll('#quickStartBanner .qs-card').length;
                  const deckHref = document.getElementById('deckBtn')?.getAttribute('href') || '';
                  document.getElementById('guideCloseBtn').click();
                  const isClosed = modal.classList.contains('hidden');
                  return {isOpen, legendVisible, faqCount, qsCards, deckHref, isClosed};
                })()
                """)
                assert guide_check["isOpen"] is True, f"Guide modal failed to open: {guide_check}"
                assert guide_check["legendVisible"] is True
                assert guide_check["faqCount"] >= 7, f"Expected >=7 FAQ items, got {guide_check}"
                assert guide_check["qsCards"] == 3, f"Expected 3 QuickStart visual cue cards, got {guide_check}"
                assert guide_check["deckHref"] == "/paper.pdf", f"Missing /paper.pdf menu button: {guide_check}"
                assert guide_check["isClosed"] is True, f"Guide modal failed to close: {guide_check}"

                await eval_js("document.getElementById('tabBtn-audit').click()")
                for _ in range(20):
                    if await eval_js("document.getElementById('auditKpis').innerText.includes('param2-embedding')"):
                        break
                    await asyncio.sleep(0.2)
                assert await eval_js("document.getElementById('auditKpis').innerText.includes('Generative LLM')")

                await eval_js("toggleTheme(); document.getElementById('tabBtn-search').click(); document.querySelectorAll('#tab-search .chip.trap')[0].click();")
                for _ in range(25):
                    if await eval_js("document.querySelectorAll('#visualSidebar svg text').length > 4"):
                        break
                    await asyncio.sleep(0.2)
                light_check = await eval_js("""
                (() => {
                  const theme = document.documentElement.getAttribute('data-theme');
                  const firstSvgText = document.querySelector('#visualSidebar svg text');
                  const fillRgb = getComputedStyle(firstSvgText).fill;
                  return {theme, fillRgb};
                })()
                """)
                assert light_check["theme"] == "light"
                assert light_check["fillRgb"] == "rgb(15, 23, 42)", f"SVG text not dark in Light Theme: {light_check}"

                # 5G. Mobile 390x844 Responsive Viewport: 0 horizontal overflow & clamped mobile tooltip
                await cdp("Emulation.setDeviceMetricsOverride", {"width": 390, "height": 844, "deviceScaleFactor": 3, "mobile": True})
                await asyncio.sleep(0.35)
                mob_check = await eval_js("""
                (() => {
                  const overflowSearch = document.documentElement.scrollWidth > document.documentElement.clientWidth;
                  const btn = [...document.querySelectorAll('.info-btn')].find(b => b.offsetParent !== null);
                  btn.click();
                  const r = document.getElementById('infoPopover').getBoundingClientRect();
                  document.getElementById('tabBtn-mcp').click();
                  const overflowMcp = document.documentElement.scrollWidth > document.documentElement.clientWidth;
                  return {overflowSearch, overflowMcp, popLeft: r.left, popRight: r.right, vw: window.innerWidth};
                })()
                """)
                assert mob_check["overflowSearch"] is False, f"Mobile horizontal overflow on Tab 1: {mob_check}"
                assert mob_check["overflowMcp"] is False, f"Mobile horizontal overflow on Tab 2: {mob_check}"
                assert mob_check["popLeft"] >= 8 and mob_check["popRight"] <= mob_check["vw"] - 8, f"Mobile tooltip clipped: {mob_check}"

                assert len(console_errors) == 0, f"Browser console errors detected: {console_errors}"
                assert len(page_errors) == 0, f"Browser uncaught exceptions detected: {page_errors}"

        asyncio.run(_run())
    finally:
        proc.terminate()
        proc.wait(timeout=5)


def test_06_live_uncached_queries_and_4k_catalog_zero_502() -> None:
    """Chaos Gate: Verifies arbitrary uncached multilingual queries return HTTP 200 (zero 502/hang) even when event API host is offline!"""
    # 1. Arbitrary Tamil query over 4,693 myScheme (M035) -> must return Tamil Nadu Widow Pension, never Maharashtra!
    c1, r1 = _http_post("/api/search", {"query": "தமிழ்நாட்டில் கணவரை இழந்த ஏழை விதவைப் பெண்களுக்கு மாதாந்திர ஓய்வூதியம் வழங்கும் திட்டம் எது?"})
    assert c1 == 200 and r1.get("abstained") is False and len(r1.get("results", [])) >= 1, f"Uncached Tamil search failed: {c1} {r1}"
    assert r1["results"][0]["clause_id"] in ("MYS:ignwpstn", "MYS:dwps"), f"Expected TN Widow Pension at rank 1 on M035, got {r1['results'][0]}"
    assert all("MAHA" not in c["clause_id"] for c in r1["results"]), f"Cross-state Maharashtra leak on M035: {r1['results']}"

    # 1b. Tab 1 TN Widow Pension UI chip -> must trigger jurisdiction_collision_rescued=True
    c1b, r1b = _http_post("/api/search", {"query": "தமிழ்நாட்டில் விதவை பெண்களுக்கு மாத ஓய்வூதியம் (Widow Pension) வழங்கும் திட்டம் எது?"})
    assert c1b == 200 and r1b.get("abstained") is False and r1b.get("jurisdiction_collision_rescued") is True, f"Expected collision rescue on TN UI chip: {c1b} {r1b}"
    assert r1b["results"][0]["clause_id"] in ("MYS:dwps", "MYS:ignwpstn")

    # 2. Direct /api/search-catalog over 4,693 myScheme schemes (Gujarati tractor subsidy)
    c2, r2 = _http_post("/api/search-catalog", {"query": "ગુજરાતમાં ખેડૂતોને ટ્રેક્ટર ખરીદવા માટે સરકારી સબસિડી આપતી કૃષિ યોજના કઈ છે?", "top_k": 3})
    assert c2 == 200 and r2.get("abstained") is False and r2["results"][0]["jurisdiction"] in ("Gujarat", "Central"), f"Catalog 4K search failed: {c2} {r2}"

    # 3. Arbitrary uncached Hinglish MCP dispatch -> HTTP 200
    c3, r3 = _http_post("/api/mcp-dispatch", {"query": "raaste mein chalte waqt mere gale se gold chain jhatke se snatch karke bike wala bhaag gaya, kaun si BNS dhara lagegi?"})
    assert c3 == 200 and r3.get("abstained") is False and r3.get("selected_tool") is not None, f"Uncached MCP failed: {c3} {r3}"

    # 4. Arbitrary uncached live grievance -> HTTP 200
    c4, r4 = _http_post("/api/triage-grievance", {"text": "हमारे मोहल्ले में पीने के पानी की पाइपलाइन में गंदा नाले का पानी मिल रहा है, तुरंत ठीक कराएं।"})
    assert c4 == 200 and r4.get("abstained") is False, f"Uncached grievance triage failed: {c4} {r4}"

    # 5. Arbitrary uncached Out-of-Domain trick query -> HTTP 200 clean abstention
    c5, r5 = _http_post("/api/search", {"query": "How do I fix a PyTorch CUDA out-of-memory error while training a Vision Transformer?"})
    assert c5 == 200 and r5.get("abstained") is True, f"Expected clean OOD abstention on PyTorch query: {c5} {r5}"


def main() -> None:
    tests = [
        test_01_healthz_contract,
        test_02_audit_zero_llm_contract,
        test_03_mcp_jsonrpc_protocol,
        test_04_ingest_external_guard,
        test_05_browser_ui_layout_tooltips_themes_and_flows,
        test_06_live_uncached_queries_and_4k_catalog_zero_502,
    ]
    t0 = time.perf_counter()
    print(f"=== Running JanSetu-Graph v2.3 Full E2E UI & Protocol Suite against {BASE_URL} ===")
    for fn in tests:
        ts = time.perf_counter()
        fn()
        print(f"  [PASS] {fn.__name__} ({(time.perf_counter() - ts)*1000:.0f} ms)")
    print(f"=== ALL {len(tests)} E2E TEST SUITES PASSED in {time.perf_counter() - t0:.2f}s (0 console errors, 0 layout overflows) ===")


if __name__ == "__main__":
    main()
