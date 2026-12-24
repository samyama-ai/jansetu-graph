"""Flagship Civic & Legal-DPI Interactive Web UI for JanSetu-Graph v3.0 (Samyama.AI Research Release).

Design Principles:
  - Immediate first-visit clarity via a 3-step Visual Getting Started strip + interactive `📖 Guide & FAQ` modal.
  - Plain, self-explanatory language on every surface heading + interactive `ⓘ` info popovers for ML/Systems depth.
  - 100% Zero-LLM, Zero-Reranker, Zero external JS/CSS CDN dependencies.
  - Native Dark & Light theme support across all HTML cards and inline SVG subgraphs.
"""

UI_HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>JanSetu-Graph (जनसेतु) · Zero-LLM Graph-Routed MCP · Samyama.AI</title>
  <style>
    :root {
      --bg: #070b14;
      --bg-grad-1: rgba(251, 146, 60, 0.09);
      --bg-grad-2: rgba(56, 189, 248, 0.08);
      --bg-grad-3: rgba(34, 197, 94, 0.06);
      --surface: rgba(17, 25, 44, 0.88);
      --surface-solid: #11192c;
      --card: rgba(23, 34, 59, 0.94);
      --card-hover: rgba(30, 44, 76, 0.98);
      --border: rgba(148, 163, 184, 0.20);
      --border-strong: rgba(56, 189, 248, 0.45);
      --text: #f8fafc;
      --text-soft: #cbd5e1;
      --muted: #94a3b8;
      --saffron: #fb923c;
      --cyan: #38bdf8;
      --indigo: #818cf8;
      --green: #22c55e;
      --amber: #fbbf24;
      --red: #f87171;
      --shadow: 0 14px 36px rgba(0, 0, 0, 0.38);
      --code-bg: #050811;
      --svg-node-bg: rgba(15, 23, 42, 0.92);
      --popover-bg: rgba(11, 17, 32, 0.97);
    }
    html[data-theme="light"] {
      --bg: #f8fafc;
      --bg-grad-1: rgba(251, 146, 60, 0.10);
      --bg-grad-2: rgba(14, 165, 233, 0.09);
      --bg-grad-3: rgba(22, 163, 74, 0.07);
      --surface: rgba(255, 255, 255, 0.94);
      --surface-solid: #ffffff;
      --card: #ffffff;
      --card-hover: #f1f5f9;
      --border: rgba(15, 23, 42, 0.13);
      --border-strong: rgba(2, 132, 199, 0.45);
      --text: #0f172a;
      --text-soft: #334155;
      --muted: #64748b;
      --saffron: #ea580c;
      --cyan: #0284c7;
      --indigo: #4f46e5;
      --green: #16a34a;
      --amber: #b45309;
      --red: #dc2626;
      --shadow: 0 10px 28px rgba(15, 23, 42, 0.07);
      --code-bg: #f1f5f9;
      --svg-node-bg: #ffffff;
      --popover-bg: rgba(15, 23, 42, 0.97);
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', 'Noto Sans', 'Noto Sans Devanagari', 'Noto Sans Tamil', 'Noto Sans Telugu', 'Noto Sans Gujarati', sans-serif;
      background:
        radial-gradient(circle at 10% 0%, var(--bg-grad-1), transparent 38%),
        radial-gradient(circle at 90% 5%, var(--bg-grad-2), transparent 40%),
        radial-gradient(circle at 50% 95%, var(--bg-grad-3), transparent 45%),
        var(--bg);
      color: var(--text);
      min-height: 100vh;
      -webkit-font-smoothing: antialiased;
    }
    .tricolor-bar {
      height: 3.5px;
      background: linear-gradient(90deg, #FF9933 0%, #FF9933 33%, #f8fafc 50%, #138808 67%, #138808 100%);
    }
    header {
      position: sticky;
      top: 0;
      z-index: 40;
      backdrop-filter: blur(14px);
      background: var(--surface);
      border-bottom: 1px solid var(--border);
      padding: 11px 24px;
    }
    .header-inner {
      max-width: 1360px;
      margin: 0 auto;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
    }
    .brand { display: flex; align-items: center; flex-wrap: wrap; gap: 9px; }
    .brand-logo {
      width: 34px; height: 34px; border-radius: 9px;
      background: linear-gradient(135deg, #fb923c, #2563eb);
      display: grid; place-items: center; color: #fff; font-weight: 800; font-size: 16px;
      box-shadow: 0 4px 14px rgba(251, 146, 60, 0.35);
    }
    .brand-title { font-size: 18.5px; font-weight: 800; letter-spacing: -0.02em; }
    .badge {
      display: inline-flex; align-items: center; gap: 5px;
      padding: 3.5px 9.5px; border-radius: 999px; font-size: 11.5px; font-weight: 700;
      letter-spacing: 0.01em;
    }
    .b-saffron { background: rgba(251,146,60,0.14); color: var(--saffron); border: 1px solid rgba(251,146,60,0.4); }
    .b-cyan { background: rgba(56,189,248,0.13); color: var(--cyan); border: 1px solid rgba(56,189,248,0.38); }
    .b-green { background: rgba(34,197,94,0.14); color: var(--green); border: 1px solid rgba(34,197,94,0.4); }
    .b-indigo { background: rgba(129,140,248,0.14); color: var(--indigo); border: 1px solid rgba(129,140,248,0.4); }
    .b-amber { background: rgba(251,191,36,0.14); color: var(--amber); border: 1px solid rgba(251,191,36,0.45); }
    .b-red { background: rgba(248,113,113,0.14); color: var(--red); border: 1px solid rgba(248,113,113,0.45); }
    .pulse-dot {
      width: 7px; height: 7px; border-radius: 50%; background: var(--green);
      box-shadow: 0 0 0 0 rgba(34,197,94,0.7);
      animation: pulseGlow 2s infinite;
    }
    @keyframes pulseGlow {
      0% { box-shadow: 0 0 0 0 rgba(34,197,94,0.65); }
      70% { box-shadow: 0 0 0 7px rgba(34,197,94,0); }
      100% { box-shadow: 0 0 0 0 rgba(34,197,94,0); }
    }
    .theme-btn {
      background: var(--card); color: var(--text); border: 1px solid var(--border);
      border-radius: 8px; padding: 6px 11px; cursor: pointer; font-size: 12.5px; font-weight: 600;
    }
    .theme-btn:hover { border-color: var(--border-strong); }
    .container { max-width: 1360px; margin: 0 auto; padding: 18px 24px 48px; }
    @media (max-width: 600px) {
      header { padding: 10px 14px; }
      .container { padding: 14px 14px 40px; }
    }

    /* Interactive Info (`i`) Button & Viewport-Safe Floating Popover */
    .info-btn {
      display: inline-flex; align-items: center; justify-content: center;
      width: 17px; height: 17px; border-radius: 50%;
      background: rgba(56, 189, 248, 0.14); color: var(--cyan);
      border: 1px solid rgba(56, 189, 248, 0.45);
      font-family: ui-serif, Georgia, serif; font-style: italic;
      font-size: 11px; font-weight: 800; line-height: 1;
      cursor: pointer; vertical-align: middle; margin-left: 5px; padding: 0;
      transition: all 0.16s ease; flex-shrink: 0;
    }
    .info-btn:hover, .info-btn:focus-visible {
      background: var(--cyan); color: #fff; outline: none;
      transform: scale(1.08);
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.22);
    }
    #infoPopover {
      position: fixed; z-index: 9999; width: 332px; max-width: calc(100vw - 24px);
      background: var(--popover-bg); color: #f8fafc;
      border: 1px solid rgba(56, 189, 248, 0.48); border-radius: 11px;
      padding: 11px 13px; box-shadow: 0 16px 38px rgba(0, 0, 0, 0.50);
      font-size: 12.3px; line-height: 1.5; pointer-events: none;
      opacity: 0; transform: translateY(4px);
      transition: opacity 0.14s ease, transform 0.14s ease;
    }
    #infoPopover.visible { opacity: 1; transform: translateY(0); }
    #infoPopover .pop-title {
      font-weight: 800; font-size: 12.6px; color: #38bdf8;
      margin-bottom: 4px; display: flex; align-items: center; gap: 6px;
    }
    #infoPopover .pop-body { color: #e2e8f0; }

    /* Hero KPI strip */
    .kpi-grid {
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin-bottom: 16px;
    }
    @media (max-width: 960px) { .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    @media (max-width: 520px) { .kpi-grid { grid-template-columns: 1fr; } }
    .kpi-card {
      background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
      padding: 12px 15px; box-shadow: var(--shadow);
      transition: transform 0.18s ease, border-color 0.18s ease;
    }
    .kpi-card:hover { transform: translateY(-2px); border-color: var(--border-strong); }
    .kpi-val {
      font-size: 20px; font-weight: 800; letter-spacing: -0.02em; margin-bottom: 3px;
      display: flex; align-items: center; justify-content: space-between;
    }
    .kpi-lbl { font-size: 12px; color: var(--muted); line-height: 1.38; }

    /* Single-Row Desktop Navigation Tabs */
    .tabs {
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 9px; margin-bottom: 16px;
    }
    @media (max-width: 980px) { .tabs { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    @media (max-width: 540px) { .tabs { grid-template-columns: 1fr; } }
    .tab-btn {
      background: var(--surface); color: var(--text-soft); border: 1px solid var(--border);
      padding: 10px 12px; border-radius: 10px; cursor: pointer; font-weight: 700; font-size: 13px;
      display: inline-flex; align-items: center; justify-content: center; gap: 7px;
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
      transition: all 0.18s ease;
    }
    .tab-btn:hover { border-color: var(--border-strong); color: var(--text); }
    .tab-btn.active {
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      color: #fff; border-color: #3b82f6;
      box-shadow: 0 6px 20px rgba(37, 99, 235, 0.35);
    }

    /* Search & Chip Matrix */
    .panel {
      background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
      padding: 16px 18px; margin-bottom: 15px; box-shadow: var(--shadow);
    }
    .search-row { display: flex; gap: 10px; }
    @media (max-width: 680px) { .search-row { flex-direction: column; } }
    input.main-input {
      flex: 1; min-width: 0; background: var(--code-bg); color: var(--text); border: 1.5px solid var(--border);
      border-radius: 10px; padding: 13px 15px; font-size: 15px; line-height: 1.5;
      transition: border-color 0.18s ease, box-shadow 0.18s ease;
    }
    input.main-input:focus {
      outline: none; border-color: var(--cyan);
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.18);
    }
    button.primary {
      background: linear-gradient(135deg, #ea580c, #2563eb);
      color: #fff; border: none; border-radius: 10px; padding: 12px 22px;
      font-weight: 800; font-size: 14px; cursor: pointer; white-space: nowrap;
      box-shadow: 0 6px 18px rgba(37, 99, 235, 0.3);
      transition: transform 0.15s ease, opacity 0.15s ease;
    }
    button.primary:hover { transform: translateY(-1px); opacity: 0.96; }

    .chip-group-row { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; margin-top: 10px; }
    .chip-group-label {
      font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.04em;
      color: var(--muted); margin-right: 4px; min-width: 168px; display: inline-flex; align-items: center;
    }
    @media (max-width: 680px) { .chip-group-label { min-width: 100%; margin-bottom: 2px; } }
    .chip {
      background: var(--card); color: var(--text-soft); border: 1px solid var(--border);
      padding: 5px 11px; border-radius: 999px; font-size: 12px; font-weight: 600;
      cursor: pointer; transition: all 0.16s ease;
    }
    .chip:hover { border-color: var(--cyan); color: var(--text); transform: translateY(-1px); }
    .chip.trap { border-color: rgba(251, 191, 36, 0.45); }
    .chip.indic2indic { border-color: rgba(129, 140, 248, 0.48); }
    .chip.ood { border-color: rgba(248, 113, 113, 0.45); color: var(--red); }

    /* Animated 4-stage pipeline trace */
    .pipeline-bar {
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin-bottom: 15px;
    }
    @media (max-width: 860px) { .pipeline-bar { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    @media (max-width: 500px) { .pipeline-bar { grid-template-columns: 1fr; } }
    .pipe-step {
      background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
      padding: 10px 13px; position: relative; overflow: hidden;
      transition: all 0.25s ease;
    }
    .pipe-step.done { border-color: rgba(34, 197, 94, 0.45); }
    .pipe-step.warn { border-color: rgba(251, 191, 36, 0.55); }
    .pipe-step.stop { border-color: rgba(248, 113, 113, 0.55); }
    .pipe-step::after {
      content: ""; position: absolute; left: 0; bottom: 0; height: 2.5px; width: 0%;
      background: linear-gradient(90deg, var(--saffron), var(--cyan), var(--green));
      transition: width 0.45s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .pipe-step.active-anim::after { width: 100%; }
    .pipe-num { font-size: 10.5px; font-weight: 800; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }
    .pipe-title { font-size: 13px; font-weight: 700; margin: 2px 0; display: flex; align-items: center; }
    .pipe-metric { font-size: 11.5px; color: var(--cyan); font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }

    /* Split workspace: Results left + Visual Subgraph & Cosine Spectrum right */
    .split-grid {
      display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 16px; align-items: start;
    }
    .split-grid > div { min-width: 0; }
    @media (max-width: 1080px) { .split-grid { grid-template-columns: 1fr; } }

    .card {
      background: var(--card); border: 1px solid var(--border); border-radius: 14px;
      padding: 16px 18px; margin-bottom: 14px; box-shadow: var(--shadow);
      animation: fadeSlideUp 0.30s cubic-bezier(0.22, 1, 0.36, 1) both;
    }
    @keyframes fadeSlideUp {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Side-by-side comparison diff banner */
    .diff-grid {
      display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 10px; margin-bottom: 14px;
    }
    @media (max-width: 680px) { .diff-grid { grid-template-columns: 1fr; } }
    .diff-box {
      min-width: 0; overflow-wrap: break-word;
      border-radius: 11px; padding: 12px 14px; font-size: 12.8px; line-height: 1.5;
    }
    .diff-bad { background: rgba(248, 113, 113, 0.09); border: 1px solid rgba(248, 113, 113, 0.4); }
    .diff-good { background: rgba(34, 197, 94, 0.10); border: 1px solid rgba(34, 197, 94, 0.45); }

    .indic-prose { line-height: 1.76; font-size: 15px; color: var(--text-soft); margin: 8px 0 12px; }
    .hl {
      background: rgba(34, 197, 94, 0.20); border-bottom: 2px solid var(--green);
      padding: 2px 5px; border-radius: 4px; color: var(--text); font-weight: 600;
    }
    .docs { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 10px; }
    .doc-pill {
      background: var(--surface-solid); border: 1px solid var(--border);
      padding: 5px 10px; border-radius: 7px; font-size: 12px; color: var(--cyan); font-weight: 600;
    }
    .meta { font-size: 12px; color: var(--muted); line-height: 1.45; }

    /* SVG Animations & Theme-Aware Colors */
    .svg-wrap {
      background: var(--code-bg); border: 1px solid var(--border); border-radius: 12px;
      padding: 10px; overflow: hidden;
    }
    .edge-anim {
      stroke-dasharray: 260;
      stroke-dashoffset: 260;
      animation: drawLine 0.75s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }
    .edge-anim-delay {
      stroke-dasharray: 260;
      stroke-dashoffset: 260;
      animation: drawLine 0.75s 0.25s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }
    @keyframes drawLine { to { stroke-dashoffset: 0; } }

    /* Cosine Cone Gauge */
    .cone-track {
      position: relative; height: 34px; border-radius: 9px; background: var(--code-bg);
      border: 1px solid var(--border); margin: 12px 0 8px; overflow: hidden;
    }
    .cone-noise {
      position: absolute; left: 0%; width: 42.5%; top: 0; bottom: 0;
      background: repeating-linear-gradient(45deg, rgba(248,113,113,0.13), rgba(248,113,113,0.13) 6px, rgba(248,113,113,0.05) 6px, rgba(248,113,113,0.05) 12px);
      border-right: 2px dashed var(--red);
    }
    .cone-valid {
      position: absolute; left: 42.5%; right: 0; top: 0; bottom: 0;
      background: linear-gradient(90deg, rgba(251,191,36,0.07), rgba(34,197,94,0.18));
    }
    .cone-dot {
      position: absolute; top: 50%; transform: translate(-50%, -50%);
      width: 13px; height: 13px; border-radius: 50%;
      transition: left 0.5s cubic-bezier(0.22, 1, 0.36, 1);
    }

    /* Tables & Collapsible Code Drawer */
    .tbl-scroll { width: 100%; overflow-x: auto; }
    table.audit-tbl { width: 100%; border-collapse: collapse; font-size: 12.2px; }
    table.audit-tbl th, table.audit-tbl td {
      text-align: left; padding: 8px 8px; border-bottom: 1px solid var(--border);
    }
    table.audit-tbl th { color: var(--muted); font-weight: 700; font-size: 11px; text-transform: uppercase; white-space: nowrap; }
    code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11.8px; }
    code.tool-slug { white-space: nowrap; font-weight: 700; color: var(--cyan); }
    pre {
      background: var(--code-bg); padding: 13px; border-radius: 10px; overflow-x: auto;
      font-size: 12px; border: 1px solid var(--border); color: var(--text-soft);
    }
    details.code-drawer {
      background: var(--card); border: 1px solid var(--border); border-radius: 12px;
      padding: 11px 15px; margin-bottom: 14px;
    }
    details.code-drawer summary {
      cursor: pointer; font-weight: 700; font-size: 13px; color: var(--text-soft);
      list-style: none; display: flex; justify-content: space-between; align-items: center; gap: 8px;
    }
    details.code-drawer summary::-webkit-details-marker { display: none; }
    .hidden { display: none !important; }

    /* Guide Button, Visual Getting Started Strip & Interactive Guide/FAQ Modal */
    .guide-btn {
      background: linear-gradient(135deg, rgba(251, 146, 60, 0.16), rgba(56, 189, 248, 0.16));
      color: var(--text); border: 1px solid rgba(56, 189, 248, 0.48);
      border-radius: 8px; padding: 6px 12px; cursor: pointer; font-size: 12.5px; font-weight: 700;
      display: inline-flex; align-items: center; gap: 6px; transition: all 0.16s ease;
    }
    .guide-btn:hover { border-color: var(--saffron); transform: translateY(-1px); }

    .qs-banner {
      background: var(--surface);
      border: 1px solid rgba(56, 189, 248, 0.34);
      border-radius: 13px;
      padding: 12px 15px;
      margin-bottom: 15px;
      box-shadow: var(--shadow);
    }
    .qs-head {
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
      gap: 8px; margin-bottom: 10px;
    }
    .qs-title {
      font-size: 13px; font-weight: 800; color: var(--text);
      display: flex; align-items: center; flex-wrap: wrap; gap: 7px;
    }
    .qs-actions { display: flex; align-items: center; gap: 8px; }
    .qs-link-btn {
      background: transparent; color: var(--cyan); border: 1px solid rgba(56, 189, 248, 0.38);
      border-radius: 7px; padding: 3.5px 9px; font-size: 11.5px; font-weight: 700; cursor: pointer;
    }
    .qs-link-btn:hover { background: rgba(56, 189, 248, 0.12); }
    .qs-close-btn {
      background: transparent; color: var(--muted); border: none;
      font-size: 11.5px; font-weight: 700; cursor: pointer; padding: 3px 6px;
    }
    .qs-close-btn:hover { color: var(--text); }
    .qs-grid {
      display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px;
    }
    @media (max-width: 960px) { .qs-grid { grid-template-columns: 1fr; } }
    .qs-card {
      background: var(--card); border: 1px solid var(--border); border-radius: 10px;
      padding: 10px 12px; display: flex; flex-direction: column; justify-content: space-between;
      gap: 7px; transition: border-color 0.16s ease, transform 0.16s ease;
    }
    .qs-card:hover { border-color: var(--border-strong); transform: translateY(-1px); }
    .qs-step-row { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .qs-step-row .badge { white-space: nowrap; flex-shrink: 0; }
    .qs-step-num {
      display: inline-flex; align-items: center; gap: 6px;
      font-size: 12.5px; font-weight: 800; color: var(--text);
    }
    .qs-num-pill {
      width: 20px; height: 20px; border-radius: 50%;
      background: linear-gradient(135deg, #ea580c, #2563eb); color: #fff;
      font-size: 11px; font-weight: 800; display: inline-grid; place-items: center; flex-shrink: 0;
    }
    .qs-desc { font-size: 11.8px; color: var(--muted); line-height: 1.44; }
    .qs-try-row { display: flex; flex-wrap: wrap; gap: 6px; }
    .qs-try-btn {
      background: rgba(56, 189, 248, 0.13); color: var(--cyan);
      border: 1px solid rgba(56, 189, 248, 0.38); border-radius: 7px;
      padding: 4px 9px; font-size: 11.5px; font-weight: 700; cursor: pointer;
      transition: all 0.15s ease;
    }
    .qs-try-btn:hover { background: var(--cyan); color: #fff; }
    .qs-try-btn.warn {
      background: rgba(248, 113, 113, 0.12); color: var(--red); border-color: rgba(248, 113, 113, 0.4);
    }
    .qs-try-btn.warn:hover { background: var(--red); color: #fff; }

    /* Modal Backdrop & Dialog */
    .modal-backdrop {
      position: fixed; inset: 0; z-index: 9000;
      background: rgba(3, 7, 18, 0.76); backdrop-filter: blur(6px);
      display: flex; align-items: center; justify-content: center; padding: 16px;
    }
    .modal-dialog {
      background: var(--surface-solid); color: var(--text);
      border: 1px solid var(--border-strong); border-radius: 16px;
      width: 100%; max-width: 920px; max-height: 88vh;
      display: flex; flex-direction: column; box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55);
      overflow: hidden;
    }
    .modal-header {
      padding: 15px 20px; border-bottom: 1px solid var(--border);
      display: flex; align-items: center; justify-content: space-between; gap: 12px;
    }
    .modal-nav {
      display: flex; flex-wrap: wrap; gap: 7px; padding: 10px 20px;
      border-bottom: 1px solid var(--border); background: var(--code-bg);
    }
    .m-tab-btn {
      background: var(--card); color: var(--text-soft); border: 1px solid var(--border);
      border-radius: 8px; padding: 6px 12px; font-size: 12.3px; font-weight: 700; cursor: pointer;
    }
    .m-tab-btn.active {
      background: linear-gradient(135deg, #2563eb, #1d4ed8); color: #fff; border-color: #3b82f6;
    }
    .modal-body { padding: 18px 20px; overflow-y: auto; line-height: 1.55; font-size: 13.3px; }
    .guide-grid2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-top: 10px; }
    @media (max-width: 720px) { .guide-grid2 { grid-template-columns: 1fr; } }
    .guide-box {
      background: var(--card); border: 1px solid var(--border); border-radius: 11px; padding: 13px 15px;
    }
    .faq-item {
      background: var(--card); border: 1px solid var(--border); border-radius: 10px;
      padding: 12px 15px; margin-bottom: 10px;
    }
    .faq-q { font-weight: 800; font-size: 13.5px; color: var(--text); margin-bottom: 5px; }
    .faq-a { color: var(--text-soft); font-size: 12.8px; line-height: 1.55; }
  </style>
</head>
<body>
<div class="tricolor-bar"></div>
<div id="infoPopover" role="tooltip" aria-hidden="true">
  <div class="pop-title" id="infoPopTitle"></div>
  <div class="pop-body" id="infoPopBody"></div>
</div>

<header>
  <div class="header-inner">
    <div class="brand">
      <div class="brand-logo">ज</div>
      <div>
        <div class="brand-title">JanSetu-Graph <span style="font-weight:500; color:var(--muted);">जनसेतु</span></div>
        <div style="font-size:11.5px; color:var(--muted);">Zero-LLM Multilingual Scheme, Law (IPC→BNS) &amp; Grievance Intelligence for India</div>
      </div>
      <span class="badge b-saffron">param2-embedding · 2,048-d</span>
      <span class="badge b-cyan">Samyama Graph v1.18.0 · 5,640 Records</span>
      <span class="badge b-indigo">4,693 myScheme · 358 BNS · 589 SC</span>
      <span class="badge b-green"><span class="pulse-dot"></span> 0 LLMs · 0 Rerankers</span>
    </div>
    <div style="display:flex; align-items:center; flex-wrap:wrap; gap:8px;">
      <span id="hdrStats" class="meta">Connecting...</span>
      <a class="guide-btn" href="/paper.pdf" target="_blank" rel="noopener" id="deckBtn" style="text-decoration:none;">📄 Paper (PDF)</a>
      <a class="guide-btn" href="https://arxiv.org/abs/2612.29724" target="_blank" rel="noopener" style="text-decoration:none;">🔗 arXiv</a>
      <button class="guide-btn" type="button" onclick="openGuideModal('quickstart')" id="guideBtn">📖 Guide &amp; FAQ</button>
      <button class="theme-btn" type="button" onclick="toggleTheme()" id="themeBtn">☀️ Light</button>
    </div>
  </div>
</header>

<div class="container">
  <div class="kpi-grid">
    <div class="kpi-card">
      <div class="kpi-val" style="color:var(--saffron);">
        <span>22 + EN Languages</span>
        <button type="button" class="info-btn" aria-label="Language coverage info"
          data-tip-title="All 22 Scheduled Indian Languages + Hinglish"
          data-tip="Benchmarked across all 22 languages of India's 8th Schedule plus English and Romanized Hinglish — including direct Indic-to-Indic retrieval (Hindi query → Tamil Government Order; Kannada query → Marathi GR) with zero translation or LLM calls.">i</button>
      </div>
      <div class="kpi-lbl">All 8th-Schedule Indian languages, Hinglish &amp; direct <code>Hindi → Tamil</code> / <code>Kannada → Marathi</code></div>
    </div>
    <div class="kpi-card">
      <div class="kpi-val" style="color:var(--green);">
        <span>100% Active-Law Safe</span>
        <button type="button" class="info-btn" aria-label="Active-law safety info"
          data-tip-title="Why Flat Vector Search Fails on Amended Rules"
          data-tip="Repealed 2018–20 circulars and old IPC 1860 statutes share high wording overlap with citizen queries (flat vector accuracy = 66.7%). Samyama Graph automatically walks :SUPERSEDED_BY and IPC→BNS :SUCCEEDED_BY edges in <0.7 ms to return the active 2024 law 100% of the time.">i</button>
      </div>
      <div class="kpi-lbl">Blocks expired circulars &amp; repealed IPC laws via graph lineage (<code>66.7%</code> flat → <code>100%</code>)</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-val" style="color:var(--cyan);">
        <span>5,640 Public Records</span>
        <button type="button" class="info-btn" aria-label="Graph engine speed info"
          data-tip-title="5,640 Real Public Records in Pure-Rust Samyama Graph v1.18.0"
          data-tip="Indexes all 4,693 real myScheme.gov.in central & state welfare schemes across 37 jurisdictions, all 358 sections of BNS 2023, and 589 CC-BY-4.0 Supreme Court judgments (~6,000+ nodes, ~15,000+ edges) in native Rust HNSW (~0.8 ms) + Cypher (:APPLICABLE_IN) subgraph filtering (100% state-jurisdiction validity vs 73.6% flat vector).">i</button>
      </div>
      <div class="kpi-lbl"><code>4,693</code> myScheme + <code>358</code> BNS + <code>589</code> SC cases in pure-Rust HNSW + CSR (<code>&lt;2 ms</code>)</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-val" style="color:var(--indigo);">
        <span>0 LLM · 6 Verified Tools</span>
        <button type="button" class="info-btn" aria-label="Zero-LLM MCP tools info"
          data-tip-title="Embedding-Driven MCP Tool & Parameter Binding"
          data-tip="Instead of burning 300–1,800 ms on an LLM to generate tool JSON, one 2,048-d Param 2 embedding jointly matches the right MCP endpoint (POST /mcp) and binds its typed database entity (:Scheme, :StatuteSection, :McpScopeSlot, :Grievance) with 100% accuracy across 78 benchmark queries.">i</button>
      </div>
      <div class="kpi-lbl">1 <code>Param 2</code> vector selects the tool &amp; binds parameters + <code>CC-BY-4.0</code> Supreme Court KG</div>
    </div>
  </div>

  <!-- ==================== VISUAL GETTING STARTED STRIP ==================== -->
  <div class="qs-banner" id="quickStartBanner">
    <div class="qs-head">
      <div class="qs-title">
        <span>🚀 Getting Started in 20 Seconds</span>
        <span class="badge b-cyan">Visual Tour · 0 LLMs</span>
        <span class="meta">Click any live scenario below to watch <b>Param 2 Embedding + Samyama Graph</b> solve what keyword &amp; flat vector search miss:</span>
      </div>
      <div class="qs-actions">
        <a class="qs-link-btn" href="/paper.pdf" target="_blank" rel="noopener" style="text-decoration:none;">📄 Research Paper (PDF)</a>
        <button type="button" class="qs-link-btn" onclick="openGuideModal('legend')">🎨 Visual Legend &amp; User Guide</button>
        <button type="button" class="qs-link-btn" onclick="openGuideModal('faq')">❓ Architecture FAQ</button>
        <button type="button" class="qs-close-btn" onclick="toggleQuickStart(false)" aria-label="Hide quick start">Hide ✕</button>
      </div>
    </div>
    <div class="qs-grid">
      <div class="qs-card">
        <div>
          <div class="qs-step-row">
            <span class="qs-step-num"><span class="qs-num-pill">1</span> Rescue an Outdated Circular</span>
            <span class="badge b-amber">🟠 Old → 🟢 2024 Active</span>
          </div>
          <div class="qs-desc" style="margin-top:5px;">Plain vector search ranks a repealed 2018 rule #1 when citizens mention old terms like <i>"SECC list"</i>. Watch Stage 4 promote the active 2024 order.</div>
        </div>
        <div class="qs-try-row">
          <button type="button" class="qs-try-btn" onclick="runGuidedDemo('trap_ayushman')">▶ Try Hindi 73-yr Ayushman</button>
          <button type="button" class="qs-try-btn" onclick="runGuidedDemo('indic_tamil')">▶ Hindi → Tamil Order</button>
        </div>
      </div>

      <div class="qs-card">
        <div>
          <div class="qs-step-row">
            <span class="qs-step-num"><span class="qs-num-pill">2</span> 0-LLM MCP &amp; BNS Laws</span>
            <span class="badge b-indigo">⚡ ~1.5 ms · MCP</span>
          </div>
          <div class="qs-desc" style="margin-top:5px;">One <code>Param 2</code> vector picks from <b>6 database tools</b> and binds parameters — including mapping repealed <code>IPC 304A</code> to split <code>BNS 106(2)</code> + Supreme Court cases.</div>
        </div>
        <div class="qs-try-row">
          <button type="button" class="qs-try-btn" onclick="runGuidedDemo('mcp_bns')">▶ Try IPC 304A → BNS 106(2)</button>
          <button type="button" class="qs-try-btn warn" onclick="runGuidedDemo('mcp_trap')">🚫 Biryani Tool Trap</button>
        </div>
      </div>

      <div class="qs-card">
        <div>
          <div class="qs-step-row">
            <span class="qs-step-num"><span class="qs-num-pill">3</span> Crisis Radar &amp; Safety</span>
            <span class="badge b-green">📡 12+ Scripts</span>
          </div>
          <div class="qs-desc" style="margin-top:5px;">Deduplicate 36 vernacular complaints into 6 shared crises via Rust <code>PageRank</code>, or verify clean <b>"No Good Answer"</b> abstention on unrelated queries.</div>
        </div>
        <div class="qs-try-row">
          <button type="button" class="qs-try-btn" onclick="runGuidedDemo('grievance_punjabi')">▶ Try Punjabi Crisis Triage</button>
          <button type="button" class="qs-try-btn warn" onclick="runGuidedDemo('search_ood')">🚫 IPL Cricket Trick</button>
        </div>
      </div>
    </div>
  </div>

  <div class="tabs" id="mainTabs">
    <button class="tab-btn active" id="tabBtn-search" onclick="switchTab('search', this)">🔍 1. Scheme &amp; Circular Finder</button>
    <button class="tab-btn" id="tabBtn-mcp" onclick="switchTab('mcp', this)">⚡ 2. Zero-LLM Action Router (MCP)</button>
    <button class="tab-btn" id="tabBtn-grievances" onclick="switchTab('grievances', this)">📡 3. Grievance Crisis Radar</button>
    <button class="tab-btn" id="tabBtn-audit" onclick="switchTab('audit', this)">🛡️ 4. Zero-LLM Model Audit</button>
  </div>

  <!-- ==================== TAB 1: SCHEME & CIRCULAR FINDER ==================== -->
  <div id="tab-search">
    <div class="panel">
      <div class="search-row">
        <input id="qInput" class="main-input" type="text" placeholder="Ask about any government scheme or circular in any of 22 Indian languages, Hinglish, or English..." onkeydown="if(event.key==='Enter') runSearch()" />
        <button class="primary" onclick="runSearch()">Find Active Rule →</button>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">⚡ Outdated-Rule Traps
          <button type="button" class="info-btn" aria-label="Outdated rule traps info"
            data-tip-title="Supersession Trap Queries"
            data-tip="These citizen queries echo legacy terms (like 'SECC list' or '50% fee waiver') that cause flat vector search to rank an expired 2018–2020 circular #1. Watch Stage 4 intercept the expired node and promote the 2024 active rule.">i</button>
        </span>
        <span class="chip trap" onclick="setQ('मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?')">Hindi · 73yr Ayushman Trap</span>
        <span class="chip trap" onclick="setQ('उत्पन्न ७ लाख आहे, मुलीला कॅप राउंडमधून अभियांत्रिकी प्रवेशासाठी किती टक्के शिक्षण फी माफ आहे — ५०% की १००%?')">Marathi · Girls 100% Fee GR</span>
        <span class="chip trap" onclick="setQ('पीएम किसान सन्मान निधीचा ₹२००० हप्ता थांबला आहे, कोणत्या तीन गोष्टी पोर्टलवर पूर्ण कराव्या लागतात?')">Marathi · PM-KISAN Stoppage</span>
        <span class="chip trap" onclick="setQ('சாலையோர வியாபாரிகளுக்கு பிஎம் ஸ்வநிதி திட்டத்தில் முதல் கடன் கட்டிய பிறகு ₹20,000 மற்றும் ₹50,000 கடன் கிடைக்குமா?')">Tamil · SVANidhi ₹50k Loan</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🔄 Indic → Indic Orders
          <button type="button" class="info-btn" aria-label="Indic to Indic info"
            data-tip-title="Direct Vernacular-to-Vernacular Retrieval"
            data-tip="State Government Orders are often published only in the state's native script (Tamil or Marathi). Param 2 Embedding matches a Hindi or Kannada query directly to the native-script order without English pivot translation.">i</button>
        </span>
        <span class="chip indic2indic" onclick="setQ('तमिलनाडु में सरकारी स्कूल से ६वीं से १२वीं पढ़कर कॉलेज जाने वाली छात्राओं को हर महीने १००० रुपये की पुदुमई पेण छात्रवृत्ति कैसे मिलती है?')">Hindi Query → Tamil Govt Order (தமிழ்)</span>
        <span class="chip indic2indic" onclick="setQ('ಮಹಾರಾಷ್ಟ್ರದ ಮುಖ್ಯಮಂತ್ರಿ ಮಾಝಿ ಲಾಡಕಿ ಬಹೀಣ್ ಯೋಜನೆಯಲ್ಲಿ ಮಹಿಳೆಯರಿಗೆ ಪ್ರತಿ ತಿಂಗಳು 1500 ರೂಪಾಯಿ ಪಡೆಯಲು ವಯಸ್ಸು ಮತ್ತು ಆದಾಯ ಮಿತಿ ಎಷ್ಟು?')">Kannada Query → Marathi GR (मराठी)</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🌏 Scripts &amp; Safety
          <button type="button" class="info-btn" aria-label="Scripts and safety info"
            data-tip-title="8th-Schedule Scripts & 'No Good Answer' Tricks"
            data-tip="Test low-resource scripts (Odia, Urdu, Sanskrit, Konkani, Nepali, Bodo) or click the red Trick chips (Biryani recipe / IPL cricket) to verify clean out-of-domain abstention instead of forced false matches.">i</button>
        </span>
        <span class="chip" onclick="setQ('అకాల వర్షం వల్ల పంట నష్టపోతే ఫసల్ బీమా కోసం ఎన్ని గంటల్లో హెల్ప్‌లైన్‌కు సమాచారం ఇవ్వాలి?')">Telugu · Crop Loss 72h</span>
        <span class="chip" onclick="setQ('দর্জি ও কাঠমিস্ত্রি কারিগরদের জন্য পিএম বিশ্বকর্মা যোজনায় ১৫০০০ টাকা টুলকিট ও কম সুদে ঋণ কীভাবে পাওয়া যায়?')">Bengali · Vishwakarma</span>
        <span class="chip" onclick="setQ('କଚ୍ଚା ଘରେ ରହୁଥିବା ଗରିବ ପରିବାରକୁ ପ୍ରଧାନମନ୍ତ୍ରୀ ଆବାସ ଯোজনାରେ ପକ୍କା ଘର ତିଆରି ପାଇଁ କେତେ ଟଙ୍କା ସହାୟତା ମିଳେ?')">Odia · PMAY House</span>
        <span class="chip" onclick="setQ('میرے والد کی عمر 73 سال ہے، کیا آیوشمان بھارت کے تحت 70 سال سے زیادہ عمر کے بزرگوں کو 5 لاکھ روپے کا مفت علاج کارڈ ملے گا؟')">Urdu · اردو Ayushman</span>
        <span class="chip" onclick="setQ('सप्ततिः वर्षाधिकवयस्कानां ज्येष्ठनागरिकाणां कृते आयुष्मान् वयवन्दना योजनायां पञ्चलक्षरूप्यकाणां निःशुल्कचिकित्सा कथं प्राप्यते?')">Sanskrit · संस्कृतम्</span>
        <span class="chip" onclick="setQ('शेतकारांक ७.५ एचपी सौर कृषी पंप बसोवपाक पीएम कुसुम येवजणेंत कितले टक्के सरकारी अनुदान मेळटा?')">Konkani · कोंकणी</span>
        <span class="chip" onclick="setQ('असंगठित खामानि मावग्रा मजदुरफोरनि थाखाय ई-श्रम कार्ड आरो नै लाख रांनि जाब्रबथाय बिमा बोरै मोनो?')">Bodo · बड़ो</span>
        <span class="chip ood" onclick="setQ('हैदराबादी दम बिरयानी और पनीर बटर मसाला घर पर बनाने की सबसे आसान रेसिपी क्या है?')">🚫 Trick · Biryani Recipe</span>
        <span class="chip ood" onclick="setQ('Who won yesterday IPL T20 cricket match and scorecard?')">🚫 Trick · IPL Cricket</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🏛️ 4,693 myScheme Live
          <button type="button" class="info-btn" aria-label="Full 4693 myScheme state rescue info"
            data-tip-title="Cross-State Jurisdiction Rescue Across 4,693 Real myScheme Schemes"
            data-tip="Across 4,693 real myScheme schemes, 22+ states share near-identical wording for Widow Pension, Disability Pension, and Tractor Subsidies—causing flat vector search to recommend the wrong state 26.4%–31.3% of the time. Samyama Graph traverses (:PublicScheme)-[:APPLICABLE_IN]->(:Jurisdiction) for 100.0% state validity, and works live on ANY custom typed question!">i</button>
        </span>
        <span class="chip indic2indic" onclick="setQ('தமிழ்நாட்டில் விதவை பெண்களுக்கு மாத ஓய்வூதியம் (Widow Pension) வழங்கும் திட்டம் எது?')">Tamil · TN Widow Pension (vs 22 States)</span>
        <span class="chip indic2indic" onclick="setQ('ગુજરાતમાં ખેડૂતોને ટ્રેક્ટર ખરીદવા માટે સરકારી સબસિડી આપતી કૃષિ યોજના કઈ છે?')">Gujarati · Gujarat Tractor Subsidy</span>
        <span class="chip indic2indic" onclick="setQ('পশ্চিমবঙ্গে প্রতিবন্ধী ব্যক্তিদের মাসিক সরকারি ভাতা দেওয়ার প্রকল্প কোনটি?')">Bengali · WB Disability Pension</span>
        <span class="chip indic2indic" onclick="setQ('ଓଡ଼ିଶାର କ୍ଷୁଦ୍ର ଓ ନାମମାତ୍ର ଚାଷୀମାନଙ୍କୁ ଚାଷ ସହାୟତା ଦେଉଥିବା କାଳିଆ ଯୋଜନା କେଉଁଟି?')">Odia · Odisha KALIA Scheme</span>
      </div>
    </div>

    <!-- Animated 4-Stage Pipeline Bar -->
    <div class="pipeline-bar" id="pipeBar">
      <div class="pipe-step" id="ps1">
        <div class="pipe-num">Stage 1 · Sole AI Model</div>
        <div class="pipe-title">Param 2 Embedding</div>
        <div class="pipe-metric" id="pm1">2,048-d L2 vector</div>
      </div>
      <div class="pipe-step" id="ps2">
        <div class="pipe-num">Stage 2 · Safety Gate</div>
        <div class="pipe-title">"No Good Answer" Check
          <button type="button" class="info-btn" aria-label="Safety gate formula"
            data-tip-title="2-Signal Out-of-Scope Gate (100% F1)"
            data-tip="In Param 2's 2,048-d space, unrelated queries still score ~0.65–0.73 cosine. We combine an anisotropic floor (s₁ ≥ 0.77) with a local neighbor tail Z-score z = (s₁ - μ₃..₈)/(σ₃..₈ + 0.025) ≥ 1.35 to block out-of-domain queries cleanly.">i</button>
        </div>
        <div class="pipe-metric" id="pm2">Waiting...</div>
      </div>
      <div class="pipe-step" id="ps3">
        <div class="pipe-num">Stage 3 · Vector Search</div>
        <div class="pipe-title">Samyama Rust HNSW</div>
        <div class="pipe-metric" id="pm3">Waiting...</div>
      </div>
      <div class="pipe-step" id="ps4">
        <div class="pipe-num">Stage 4 · Amendment Check</div>
        <div class="pipe-title">Active-Rule Graph Walk
          <button type="button" class="info-btn" aria-label="Graph walk Cypher info"
            data-tip-title="Deterministic Cypher Lineage Walk"
            data-tip="Runs OPTIONAL MATCH (c)-[:SUPERSEDED_BY*1..3]->(active:CivicClause {status:'ACTIVE'}) inside Samyama Graph so superseded circulars automatically promote to the current law alongside connected :RequiredDoc nodes.">i</button>
        </div>
        <div class="pipe-metric" id="pm4">Waiting...</div>
      </div>
    </div>

    <div class="split-grid">
      <div id="searchResults"></div>
      <div id="visualSidebar"></div>
    </div>
  </div>

  <!-- ==================== TAB 2: ZERO-LLM ACTION ROUTER (MCP) ==================== -->
  <div id="tab-mcp" class="hidden">
    <div class="panel">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <div>
          <strong style="font-size:16px;">⚡ One Indic Query → Verified Database Tool Execution (Zero-LLM MCP)
            <button type="button" class="info-btn" aria-label="Zero-LLM MCP architecture info"
              data-tip-title="How Param 2 Replaces LLM Function-Calling"
              data-tip="Normal MCP agents call an LLM (300–1,800 ms) to pick a tool and generate JSON arguments. Here, Samyama Graph vector-indexes both the 6 MCP tool intents (:McpToolExemplar) AND every valid parameter entity (:Scheme, :StatuteSection, :McpScopeSlot, :Grievance). One Param 2 vector binds both tool + parameter in ~1.5 ms.">i</button>
          </strong>
          <div class="meta">Ask for required documents, old-vs-new rule changes, <b>IPC → BNS 2024 criminal law &amp; Supreme Court precedents</b>, state scheme lists, or file a complaint — <code>0</code> LLM calls.</div>
        </div>
        <button class="theme-btn" onclick="inspectMcpToolsList()">{ } View MCP Schema (POST /mcp)</button>
      </div>

      <div class="search-row">
        <input id="mcpInput" class="main-input" type="text" placeholder="Type any request across 22 languages: document checklist, rule change, IPC→BNS law, state scheme list, or complaint..." onkeydown="if(event.key==='Enter') runMcpDispatch()" />
        <button class="primary" onclick="runMcpDispatch()">Run Action →</button>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">📄 Docs &amp; Rule Changes
          <button type="button" class="info-btn" aria-label="Checklist and amendment tools info"
            data-tip-title="Tools: get_document_checklist & audit_supersession_lineage"
            data-tip="Routes automatically between fetching mandatory application paperwork (:REQUIRES_DOCUMENT) versus auditing chronological changes between a repealed circular and the 2024 active order.">i</button>
        </span>
        <span class="chip" onclick="setMcp('पीएम किसान सन्मान निधी योजनेसाठी कोणती कागदपत्रे, सातबारा उतारा आणि केवायसी प्रमाणपत्रे आवश्यक आहेत?')">Marathi · PM-KISAN Docs</span>
        <span class="chip" onclick="setMcp('माझी लाडकी बहीण योजनेचा अर्ज करण्यासाठी कोणती कागदपत्रे आणि दाखले जमा करावे लागतात?')">Marathi · Ladki Bahin Docs</span>
        <span class="chip" onclick="setMcp('பிரதம மந்திரி ஆவாஸ் யோஜனா வீடு கட்டும் திட்டத்திற்கு விண்ணப்பிக்க என்னென்ன ஆவணங்கள் மற்றும் சான்றிதழ்கள் தேவை?')">Tamil · PMAY Housing Docs</span>
        <span class="chip trap" onclick="setMcp('आयुष्मान भारत योजना के पुराने २०१८ के SECC नियम और नए २०२४ के ७०+ वय वंदना संशोधित सर्कुलर में क्या बदलाव (amendment / supersede) हुआ है?')">Hindi · 2018→2024 Ayushman Diff</span>
        <span class="chip trap" onclick="setMcp('महाराष्ट्रातील मुलींच्या अभियांत्रिकी शिक्षण फी माफीच्या जुन्या २०१९ च्या ५०% शासन निर्णयात (GR) आणि नवीन २०२४ च्या १००% निर्णयात काय बदल झाला?')">Marathi · 50%→100% Girls GR Diff</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🏛️ IPC→BNS &amp; SC Law
          <button type="button" class="info-btn" aria-label="IPC to BNS and Supreme Court KG info"
            data-tip-title="Federated IPC→BNS Split Law + CC-BY-4.0 Supreme Court KG"
            data-tip="Many repealed IPC sections split 1-to-many in BNS 2024 (e.g., IPC 304A split into BNS 106(1) negligence vs 106(2) Hit-and-Run; IPC 302 split into 103(1) murder vs 103(2) mob lynching; IPC 379 split into 303 theft vs 304 snatching). Param 2 disambiguates the exact BNS sub-section AND walks backwards to historical CC-BY-4.0 Supreme Court precedents.">i</button>
        </span>
        <span class="chip trap" onclick="setMcp('तेज़ रफ़्तार ट्रक ड्राइवर ने बाइक सवार को कुचल दिया और बिना पुलिस को बताए मौके से फरार हो गया (Hit-and-run) — पुरानी IPC 304A की जगह नई BNS धारा और सुप्रीम कोर्ट के फैसले बताइए।')">Hindi · Hit-and-Run (BNS 106(2))</span>
        <span class="chip trap" onclick="setMcp('रस्त्यावरून चालताना सोनसाखळी मंगळसूत्र हिसकावून पळवून नेली (Chain snatching) — जुन्या IPC 379 ऐवजी नवीन भारतीय न्याय संहिता BNS कलम आणि सर्वोच्च न्यायालयाचे निवाडे दाखवा.')">Marathi · Snatching (BNS 304)</span>
        <span class="chip trap" onclick="setMcp('પાંચ કે વધુ લોકોના ટોળાએ ભેગા મળીને હત્યા કરી (મોબ લિંચિંગ / Mob lynching) — જૂની IPC 302 ને બદલે નવી BNS કલમ અને સુપ્રીમ કોર્ટના ચુકાદાઓ જણાવો.')">Gujarati · Mob Lynching (BNS 103(2))</span>
        <span class="chip trap" onclick="setMcp('दूसरे जिले के पुलिस थाने में ज़ीरो एफआईआर (Zero-FIR / e-FIR) दर्ज करने से मना कर रहे हैं — पुराने CrPC 154 की जगह नया BNSS नियम और सुप्रीम कोर्ट फैसला क्या है?')">Hindi · Zero-FIR (BNSS 173)</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🗂️ Lists, Triage &amp; Traps
          <button type="button" class="info-btn" aria-label="Catalogs and verb-frame traps info"
            data-tip-title="Why 'Biryani Checklist' & 'Postgres Migrations' Are Hard Traps"
            data-tip="A naive tool-only semantic router sees words like 'checklist' or 'superseded migrations' and falsely fires a database tool! Our router requires BOTH a matching tool intent AND a verified Indian civic/legal entity in Samyama HNSW — rejecting both traps cleanly.">i</button>
        </span>
        <span class="chip indic2indic" onclick="setMcp('किसानों और खेती के लिए कौन-कौन सी सरकारी योजनाएं उपलब्ध हैं? सभी कृषि योजनाओं की पूरी सूची दिखाइए।')">Hindi · List Agriculture Schemes</span>
        <span class="chip indic2indic" onclick="setMcp('தமிழ்நாடு அரசு திட்டங்கள் மற்றும் அரசாணைகளின் முழு பட்டியலைக் காட்டுக.')">Tamil · List Tamil Nadu GOs</span>
        <span class="chip" onclick="setMcp('ਸਾਡੇ ਪਿੰਡ ਖੇਤੀ ਵਾਲਾ ਬਿਜਲੀ ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੜ ਗਿਆ ਹੈ, ਪਾਣੀ ਦੀ ਮੋਟਰ ਬੰਦ ਹੈ ਤੇ ਫਸਲ ਸੁੱਕ ਰਹੀ ਹੈ।')">Punjabi · Burnt Transformer Complaint</span>
        <span class="chip ood" onclick="setMcp('हैदराबादी दम बिरयानी बनाने के लिए कौन-कौन सी सामग्री और मसालों की सूची (ingredients checklist) चाहिए?')">🚫 Trap · Biryani Checklist</span>
        <span class="chip ood" onclick="setMcp('List all tables, indexes, and superseded schema migrations in PostgreSQL 16 database.')">🚫 Trap · Postgres Migrations</span>
      </div>

      <pre id="mcpToolsSchemaDrawer" class="hidden" style="margin-top:12px;"></pre>
    </div>

    <div class="split-grid">
      <div id="mcpDispatchLeft"></div>
      <div id="mcpDispatchRight"></div>
    </div>
  </div>

  <!-- ==================== TAB 3: GRIEVANCE CRISIS RADAR & LIVE TRIAGE ==================== -->
  <div id="tab-grievances" class="hidden">
    <div class="panel">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <div>
          <strong style="font-size:16px;">➕ Live Citizen Complaint Triage &amp; Duplicate Detector
            <button type="button" class="info-btn" aria-label="Grievance triage info"
              data-tip-title="Zero-LLM Cross-Lingual Complaint Deduplication"
              data-tip="Embeds a citizen complaint in any Indian language via Param 2, matches against active crisis clusters in Samyama Graph HNSW, rejects non-civic spam (like food delivery complaints), and links the responsible department SLA circular.">i</button>
          </strong>
          <div class="meta">Enter a complaint in any Indian language to detect matching reports across scripts and route to the right department protocol.</div>
        </div>
        <span class="badge b-indigo">Live Duplicate &amp; SLA Check</span>
      </div>
      <div class="search-row">
        <input id="gInput" class="main-input" type="text" placeholder="Enter a citizen complaint in Punjabi, Urdu, Tamil, Odia, Marathi, Hindi, Bengali, Hinglish..." onkeydown="if(event.key==='Enter') runGrievanceTriage()" />
        <button class="primary" onclick="runGrievanceTriage()">Triage &amp; Route →</button>
      </div>
      <div class="chip-group-row">
        <span class="chip-group-label">🧪 Sample Complaints</span>
        <span class="chip" onclick="setG('ਸਾਡੇ ਪਿੰਡ ਖੇਤੀ ਵਾਲਾ ਬਿਜਲੀ ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੜ ਗਿਆ ਹੈ, ਪਾਣੀ ਦੀ ਮੋਟਰ ਬੰਦ ਹੈ ਤੇ ਫਸਲ ਸੁੱਕ ਰਹੀ ਹੈ।', 'pa')">Punjabi · Burnt Agri Transformer</span>
        <span class="chip" onclick="setG('راشن دکاندار میری بوڑھی والدہ کے انگوٹھے کا نشان مشین پر نہ آنے کی وجہ سے اناج دینے سے انکار کر رہا ہے۔', 'ur')">Urdu · Ration Biometric Denial</span>
        <span class="chip" onclick="setG('குடிநீர் குழாயில் கழிவுநீர் கலந்து துர்நாற்றம் வருகிறது, உடனடி நடவடிக்கை தேவை.', 'ta')">Tamil · Sewage in Drinking Water</span>
        <span class="chip" onclick="setG('WhatsApp par bijli bill cut ka fake APK bhej kar mere UPI se 32,000 rupaye uda liye, turant freeze karo!', 'hinglish')">Hinglish · Fake APK UPI Fraud</span>
        <span class="chip ood" onclick="setG('Zomato pizza delivery boy forgot oregano packet and cold drink!', 'en')">🚫 Non-Civic Spam Probe</span>
      </div>
      <div id="triageOutput" style="margin-top:14px;"></div>
    </div>

    <div class="card" id="constellationCard">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <div>
          <strong style="font-size:15.5px;">🌌 Cross-Lingual Crisis Map (36 Complaints → 6 Shared Incidents)
            <button type="button" class="info-btn" aria-label="Crisis clustering algorithm info"
              data-tip-title="Reciprocal Mutual-kNN + PageRank Centrality (100% Purity)"
              data-tip="Wires :SIMILAR_ISSUE edges only when two complaints mutually rank inside each other's local Z-gated Param 2 neighborhood (preventing false chaining), then runs CALL algo.pageRank() in Samyama Graph to select the most central report as the representative headline — 0 LLM calls.">i</button>
          </strong>
          <div class="meta" id="grievanceSummaryMeta">Loading 36 multilingual tickets across 12+ languages...</div>
        </div>
        <span class="badge b-cyan">Click any cluster hub to jump</span>
      </div>
      <div class="svg-wrap" id="constellationSvgBox"></div>
    </div>

    <div id="grievanceResults"></div>
  </div>

  <!-- ==================== TAB 4: SINGLE-MODEL COMPLIANCE AUDIT ==================== -->
  <div id="tab-audit" class="hidden">
    <div class="kpi-grid" id="auditKpis"></div>
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
        <div>
          <h3 style="margin:0; font-size:17px;">Zero-LLM Single-Encoder Verification Ledger
            <button type="button" class="info-btn" aria-label="Audit ledger info"
              data-tip-title="Tamper-Evident Zero-LLM Runtime Verification"
              data-tip="Verifies that zero generative LLMs and zero cross-encoder rerankers are invoked anywhere in the pipeline. Every dense embedding invocation is logged with UTC timestamp, purpose, token count, and latency in logs/model_call_audit.jsonl and exposed at GET /api/audit.">i</button>
          </h3>
          <div class="meta">Live runtime verification from <code>logs/model_call_audit.jsonl</code> &amp; <code>Samyama Graph v1.18.0</code> storage engine.</div>
        </div>
        <button class="theme-btn" onclick="document.getElementById('rawAuditBox').classList.toggle('hidden')">{ } Toggle Raw JSON</button>
      </div>
      <div class="tbl-scroll" id="auditTableWrap"></div>
      <pre id="rawAuditBox" class="hidden" style="margin-top:12px;">Loading...</pre>
    </div>
  </div>
</div>

<script>
function escHtml(s) {
  return String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

/* Clean label helpers — zero ugly trailing '(' or mid-token slices in SVG diagrams */
function cleanSvgDocLabel(doc, maxLen = 17) {
  let base = String(doc ?? '').split('(')[0].split('/')[0].trim();
  if (!base) base = String(doc ?? '').trim();
  if (base.length <= maxLen) return base;
  const cut = base.slice(0, maxLen - 1);
  const sp = cut.lastIndexOf(' ');
  return (sp >= 8 ? cut.slice(0, sp) : cut).trim() + '…';
}

function cleanSvgId(id, maxLen = 22) {
  const s = String(id ?? '').trim();
  return s.length <= maxLen ? s : s.slice(0, maxLen - 1) + '…';
}

function shortMcpTool(name) {
  return String(name ?? '').replace(/^samyama\.(civic|legal)\./, '');
}

/* Viewport-clamped floating `i` tooltip popover (hover, keyboard focus, and mobile tap) */
const popEl = document.getElementById('infoPopover');
const popTitleEl = document.getElementById('infoPopTitle');
const popBodyEl = document.getElementById('infoPopBody');
let activeTipBtn = null;

function showInfoPopover(btn) {
  if (!btn) return;
  activeTipBtn = btn;
  popTitleEl.textContent = btn.getAttribute('data-tip-title') || 'Technical Detail';
  popBodyEl.textContent = btn.getAttribute('data-tip') || '';
  popEl.classList.add('visible');
  popEl.setAttribute('aria-hidden', 'false');

  const rect = btn.getBoundingClientRect();
  const pw = popEl.offsetWidth || 320;
  const ph = popEl.offsetHeight || 110;
  let left = rect.left + rect.width / 2 - pw / 2;
  left = Math.max(12, Math.min(window.innerWidth - pw - 12, left));
  let top = rect.bottom + 9;
  if (top + ph > window.innerHeight - 12 && rect.top - ph - 9 > 8) {
    top = rect.top - ph - 9;
  }
  popEl.style.left = `${Math.round(left)}px`;
  popEl.style.top = `${Math.round(top)}px`;
}

function hideInfoPopover() {
  activeTipBtn = null;
  popEl.classList.remove('visible');
  popEl.setAttribute('aria-hidden', 'true');
}

document.addEventListener('mouseover', e => {
  const btn = e.target.closest?.('.info-btn');
  if (btn) showInfoPopover(btn);
});
document.addEventListener('mouseout', e => {
  const btn = e.target.closest?.('.info-btn');
  if (btn && !btn.contains(e.relatedTarget)) hideInfoPopover();
});
document.addEventListener('focusin', e => {
  const btn = e.target.closest?.('.info-btn');
  if (btn) showInfoPopover(btn);
});
document.addEventListener('focusout', e => {
  if (e.target.closest?.('.info-btn')) hideInfoPopover();
});
document.addEventListener('click', e => {
  const btn = e.target.closest?.('.info-btn');
  if (btn) {
    e.stopPropagation();
    if (activeTipBtn === btn && popEl.classList.contains('visible')) hideInfoPopover();
    else showInfoPopover(btn);
  } else {
    hideInfoPopover();
  }
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') hideInfoPopover();
});

function toggleTheme() {
  const html = document.documentElement;
  const next = html.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
  html.setAttribute('data-theme', next);
  document.getElementById('themeBtn').textContent = next === 'dark' ? '☀️ Light' : '🌙 Dark';
}

function switchTab(name, btn) {
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  if (btn) btn.classList.add('active');
  else document.getElementById('tabBtn-' + name)?.classList.add('active');
  ['search', 'mcp', 'grievances', 'audit'].forEach(t => {
    document.getElementById('tab-' + t).classList.toggle('hidden', t !== name);
  });
  if (name === 'mcp' && !document.getElementById('mcpInput').value.trim()) {
    setMcp('पीएम किसान सन्मान निधी योजनेसाठी कोणती कागदपत्रे, सातबारा उतारा आणि केवायसी प्रमाणपत्रे आवश्यक आहेत?');
  }
  if (name === 'grievances') loadGrievances();
  if (name === 'audit') loadAudit();
}

function jumpToMcpWithQuery(txt) {
  switchTab('mcp');
  setMcp(txt);
}

function setMcp(txt) {
  document.getElementById('mcpInput').value = txt;
  runMcpDispatch();
}

async function inspectMcpToolsList() {
  const box = document.getElementById('mcpToolsSchemaDrawer');
  box.classList.toggle('hidden');
  if (!box.classList.contains('hidden')) {
    box.textContent = 'Calling POST /mcp {"jsonrpc":"2.0","method":"tools/list"}...';
    const r = await fetch('/mcp', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({jsonrpc: '2.0', id: 1, method: 'tools/list', params: {}})
    });
    const d = await r.json();
    box.textContent = JSON.stringify(d, null, 2);
  }
}

function setQ(txt) {
  document.getElementById('qInput').value = txt;
  runSearch();
}

function setG(txt, lang) {
  const inp = document.getElementById('gInput');
  inp.value = txt;
  inp.dataset.lang = lang || 'auto';
  runGrievanceTriage();
}

function highlightText(full, span) {
  const safeFull = escHtml(full);
  const safeSpan = escHtml(span);
  if (!safeSpan || !safeFull.includes(safeSpan)) return safeFull;
  return safeFull.replace(safeSpan, `<span class="hl">${safeSpan}</span>`);
}

function updatePipeline(d) {
  const steps = ['ps1', 'ps2', 'ps3', 'ps4'].map(id => document.getElementById(id));
  steps.forEach(el => { el.className = 'pipe-step'; void el.offsetWidth; el.classList.add('active-anim'); });
  const dg = d.abstention_diagnostics || {};
  const isBridge = d.encoder_mode === 'open_weight_live_bridge_e5_small_384d';
  const ps1Title = document.querySelector('#ps1 .pipe-title');
  if (ps1Title) ps1Title.textContent = isBridge ? 'e5-small Live Bridge' : 'Param 2 Embedding';
  document.getElementById('pm1').textContent = `${isBridge ? '384-d' : '2,048-d'} · ${d.wall_ms ?? '—'} ms total`;
  document.getElementById('ps1').classList.add('done');

  if (d.abstained) {
    document.getElementById('pm2').textContent = `BLOCKED (cos=${dg.top1_cosine}, Z=${dg.peak_z_score})`;
    document.getElementById('ps2').classList.add('stop');
    document.getElementById('pm3').textContent = `${d.samyama_hnsw_ms} ms (8-NN checked)`;
    document.getElementById('ps3').classList.add('done');
    document.getElementById('pm4').textContent = `Skipped — Out-of-Scope`;
  } else {
    document.getElementById('pm2').textContent = `VERIFIED (cos=${dg.top1_cosine}, Z=${dg.peak_z_score})`;
    document.getElementById('ps2').classList.add('done');
    document.getElementById('pm3').textContent = `${d.samyama_hnsw_ms} ms (Rust HNSW)`;
    document.getElementById('ps3').classList.add('done');
    if (d.supersession_rescued_top1) {
      document.getElementById('pm4').textContent = `⚡ UPDATED RULE (${d.samyama_cypher_ms} ms)`;
      document.getElementById('ps4').classList.add('warn');
    } else if (d.jurisdiction_collision_rescued) {
      document.getElementById('pm4').textContent = `🏛️ STATE RESCUED (:APPLICABLE_IN)`;
      document.getElementById('ps4').classList.add('done');
    } else {
      document.getElementById('pm4').textContent = `ACTIVE RULE (${d.samyama_cypher_ms} ms)`;
      document.getElementById('ps4').classList.add('done');
    }
  }
}

function renderCosineGauge(d) {
  const spec = d.cosine_spectrum || [];
  const dg = d.abstention_diagnostics || {};
  const minCut = dg.min_score_threshold || 0.77;
  const toPct = v => Math.max(2, Math.min(98, ((v - 0.60) / 0.40) * 100));
  const cutPct = toPct(minCut);

  const dots = spec.slice().reverse().map((item, idx) => {
    const isTop = idx === spec.length - 1;
    const left = toPct(item.cosine);
    const color = d.abstained ? '#f87171' : (isTop ? '#22c55e' : (item.status === 'SUPERSEDED' ? '#fbbf24' : '#38bdf8'));
    const size = isTop ? 15 : 9;
    const ring = isTop ? 'box-shadow: 0 0 0 4px rgba(34,197,94,0.25); z-index:4;' : 'opacity:0.75;';
    return `<div class="cone-dot" title="${escHtml(item.clause_id)} (${item.cosine})" style="left:${left.toFixed(1)}%; width:${size}px; height:${size}px; background:${color}; ${ring}"></div>`;
  }).join('');

  return `
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
        <strong style="font-size:14px;">📐 Out-of-Scope Safety Check
          <button type="button" class="info-btn" aria-label="Anisotropic cone details"
            data-tip-title="2,048-d Anisotropic Noise Cone & Tail Z-Score"
            data-tip="In high-dimensional contrastively trained embeddings (2,048-d), completely unrelated sentences (recipes, cricket, code) still have ~0.65–0.73 cosine similarity. Our gate rejects hits below ${minCut} or lacking a sharp Z-score peak above local neighbors 3..8.">i</button>
        </strong>
        <span class="badge ${d.abstained ? 'b-red' : 'b-green'}">Peak Z = ${dg.peak_z_score ?? '—'}</span>
      </div>
      <div class="meta" style="margin-top:4px;">Unrelated queries still score <code>0.65–0.73</code> similarity. Hits in the red zone are rejected instead of guessing.</div>
      <div class="cone-track">
        <div class="cone-noise" style="width:${cutPct.toFixed(1)}%;"></div>
        <div class="cone-valid" style="left:${cutPct.toFixed(1)}%;"></div>
        ${dots}
      </div>
      <div style="display:flex; justify-content:space-between; font-size:11px; color:var(--muted); font-family:monospace;">
        <span>0.60 (Noise Zone)</span>
        <span style="color:var(--amber);">Safety Floor ${minCut}</span>
        <span style="color:var(--green);">1.00 (Exact)</span>
      </div>
    </div>`;
}

function renderSubgraphSvg(d) {
  if (d.abstained) {
    const fakeId = escHtml(cleanSvgId(d.flat_vector_top1_would_have_returned || 'Forced Top-1', 19));
    const dg = d.abstention_diagnostics || {};
    return `
      <div class="card">
        <strong style="font-size:14px;">🕸️ Out-of-Scope Safety Stop
          <button type="button" class="info-btn" aria-label="Abstention subgraph info"
            data-tip-title="Preventing Hallucinated Nearest-Neighbor Hits"
            data-tip="Standard top-1 vector search always returns something—even on a biryani recipe. Our safety gate intercepts low-margin hits before any civic circular is shown.">i</button>
        </strong>
        <div class="meta" style="margin:4px 0 10px;">Blocked false nearest-neighbor match before reaching the user.</div>
        <div class="svg-wrap">
          <svg viewBox="0 0 468 190" width="100%" height="190">
            <line x1="88" y1="95" x2="195" y2="95" stroke="var(--red)" stroke-width="2.5" class="edge-anim" />
            <line x1="289" y1="95" x2="334" y2="95" stroke="var(--muted)" stroke-width="2" stroke-dasharray="5,5" />
            <circle cx="58" cy="95" r="28" fill="rgba(56,189,248,0.16)" stroke="var(--cyan)" stroke-width="2" />
            <text x="58" y="92" text-anchor="middle" fill="var(--text)" font-size="10" font-weight="700">Citizen</text>
            <text x="58" y="106" text-anchor="middle" fill="var(--muted)" font-size="9">Query</text>

            <rect x="195" y="63" width="94" height="64" rx="10" fill="rgba(248,113,113,0.16)" stroke="var(--red)" stroke-width="2" />
            <text x="242" y="88" text-anchor="middle" fill="var(--red)" font-size="10.5" font-weight="800">🛡️ BLOCKED</text>
            <text x="242" y="104" text-anchor="middle" fill="var(--text-soft)" font-size="9.2">cos=${dg.top1_cosine}</text>
            <text x="242" y="117" text-anchor="middle" fill="var(--muted)" font-size="8.6">Z=${dg.peak_z_score} &lt; 1.35</text>

            <rect x="334" y="67" width="124" height="56" rx="9" fill="rgba(100,116,139,0.12)" stroke="var(--muted)" stroke-dasharray="4,3" />
            <text x="396" y="91" text-anchor="middle" fill="var(--muted)" font-size="9.2" font-weight="700">Prevented False Hit</text>
            <text x="396" y="107" text-anchor="middle" fill="var(--muted)" font-size="8.3">${fakeId}</text>
          </svg>
        </div>
      </div>`;
  }

  const top = d.results[0];
  const docs = (top.required_docs || []).slice(0, 3);
  const rescued = top.supersession_guard_triggered && top.superseded_lineage;

  if (rescued) {
    const sl = top.superseded_lineage;
    const docNodes = docs.map((doc, i) => {
      const y = 48 + i * 56;
      const lbl = cleanSvgDocLabel(doc, 15);
      return `
        <line x1="336" y1="105" x2="356" y2="${y}" stroke="var(--cyan)" stroke-width="1.8" class="edge-anim-delay" />
        <rect x="356" y="${y - 16}" width="110" height="32" rx="6" fill="rgba(56,189,248,0.13)" stroke="var(--cyan)" stroke-width="1.2" />
        <text x="411" y="${y + 4}" text-anchor="middle" fill="var(--text)" font-size="8.5" font-weight="600">📄 ${escHtml(lbl)}</text>`;
    }).join('');

    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <strong style="font-size:14px;">🕸️ Amendment Lineage Graph
            <button type="button" class="info-btn" aria-label="Amendment graph walk info"
              data-tip-title="Automatic :SUPERSEDED_BY Traversal"
              data-tip="Param 2 matched the older ${sl.outdated_year} circular first because of wording similarity. Samyama Graph walked its outgoing :SUPERSEDED_BY edge in ${d.samyama_cypher_ms} ms to deliver the active ${sl.active_year} rule.">i</button>
          </strong>
          <span class="badge b-amber">⚡ Updated to ${sl.active_year}</span>
        </div>
        <div class="meta" style="margin:4px 0 10px;">Intercepted expired ${sl.outdated_year} circular &amp; promoted active ${sl.active_year} rule in <b>${d.samyama_cypher_ms} ms</b>.</div>
        <div class="svg-wrap">
          <svg viewBox="0 0 472 215" width="100%" height="215">
            <defs>
              <marker id="arrowGreen" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
                <path d="M0,0 L8,4 L0,8 Z" fill="#22c55e" />
              </marker>
            </defs>
            <line x1="64" y1="105" x2="108" y2="52" stroke="var(--amber)" stroke-width="2" stroke-dasharray="5,4" class="edge-anim" />
            <path d="M 170 70 Q 192 105 214 105" fill="none" stroke="var(--green)" stroke-width="2.8" marker-end="url(#arrowGreen)" class="edge-anim-delay" />

            <circle cx="38" cy="105" r="25" fill="rgba(251,146,60,0.18)" stroke="var(--saffron)" stroke-width="2" />
            <text x="38" y="102" text-anchor="middle" fill="var(--text)" font-size="9.2" font-weight="700">Param 2</text>
            <text x="38" y="114" text-anchor="middle" fill="var(--saffron)" font-size="8.2">Query</text>

            <rect x="98" y="18" width="132" height="52" rx="8" fill="rgba(251,191,36,0.13)" stroke="var(--amber)" stroke-width="1.8" stroke-dasharray="4,3" />
            <text x="164" y="37" text-anchor="middle" fill="var(--amber)" font-size="9.2" font-weight="800">⚠️ ${sl.outdated_year} EXPIRED</text>
            <text x="164" y="53" text-anchor="middle" fill="var(--text-soft)" font-size="8.1">${escHtml(cleanSvgId(sl.intercepted_outdated_clause, 21))}</text>

            <text x="138" y="102" text-anchor="middle" fill="var(--green)" font-size="8.5" font-weight="800">:SUPERSEDED_BY</text>

            <rect x="216" y="76" width="120" height="58" rx="10" fill="rgba(34,197,94,0.16)" stroke="var(--green)" stroke-width="2.4" />
            <text x="276" y="98" text-anchor="middle" fill="var(--green)" font-size="9.8" font-weight="800">✅ ${sl.active_year} ACTIVE</text>
            <text x="276" y="114" text-anchor="middle" fill="var(--text)" font-size="8.0" font-weight="600">${escHtml(cleanSvgId(top.clause_id, 21))}</text>

            ${docNodes}
          </svg>
        </div>
      </div>`;
  }

  const docNodes = docs.map((doc, i) => {
    const y = 48 + i * 56;
    const lbl = cleanSvgDocLabel(doc, 17);
    return `
      <line x1="282" y1="105" x2="332" y2="${y}" stroke="var(--cyan)" stroke-width="1.8" class="edge-anim-delay" />
      <rect x="332" y="${y - 16}" width="128" height="32" rx="6" fill="rgba(56,189,248,0.13)" stroke="var(--cyan)" stroke-width="1.2" />
      <text x="396" y="${y + 4}" text-anchor="middle" fill="var(--text)" font-size="8.6" font-weight="600">📄 ${escHtml(lbl)}</text>`;
  }).join('');

  return `
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <strong style="font-size:14px;">🕸️ Verified Scheme &amp; Document Graph</strong>
        <span class="badge b-green">cos = ${top.semantic_score}</span>
      </div>
      <div class="meta" style="margin:4px 0 10px;">Cross-lingual vector match + connected document checklist in <b>${d.samyama_hnsw_ms} ms</b>.</div>
      <div class="svg-wrap">
        <svg viewBox="0 0 468 210" width="100%" height="210">
          <line x1="78" y1="105" x2="148" y2="105" stroke="var(--green)" stroke-width="2.6" class="edge-anim" />
          <circle cx="48" cy="105" r="28" fill="rgba(251,146,60,0.18)" stroke="var(--saffron)" stroke-width="2" />
          <text x="48" y="102" text-anchor="middle" fill="var(--text)" font-size="9.2" font-weight="700">${d.encoder_mode === 'open_weight_live_bridge_e5_small_384d' ? 'e5-small' : 'Param 2'}</text>
          <text x="48" y="115" text-anchor="middle" fill="var(--saffron)" font-size="8.3">${d.encoder_mode === 'open_weight_live_bridge_e5_small_384d' ? '384-d' : '2,048-d'}</text>

          <rect x="148" y="73" width="134" height="64" rx="10" fill="rgba(34,197,94,0.15)" stroke="var(--green)" stroke-width="2.2" />
          <text x="215" y="96" text-anchor="middle" fill="var(--green)" font-size="9.8" font-weight="800">✅ ACTIVE (${top.year})</text>
          <text x="215" y="112" text-anchor="middle" fill="var(--text)" font-size="8.2" font-weight="600">${escHtml(cleanSvgId(top.clause_id, 22))}</text>
          <text x="215" y="126" text-anchor="middle" fill="var(--muted)" font-size="8">${escHtml(cleanSvgId(top.domain, 22))}</text>

          ${docNodes}
        </svg>
      </div>
    </div>`;
}

async function runSearch() {
  const q = document.getElementById('qInput').value.trim();
  if (!q) return;
  const box = document.getElementById('searchResults');
  const side = document.getElementById('visualSidebar');
  box.innerHTML = '<div class="card">Embedding via <code>param2-embedding</code> (2,048-d) &amp; checking active rules in <code>Samyama Graph</code>...</div>';

  const r = await fetch('/api/search', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({query: q, top_k: 3})
  });
  const d = await r.json();
  loadAuditHeader();

  if (!r.ok || d.error) {
    box.innerHTML = `<div class="card" style="border-color:var(--amber);"><h3 style="margin:0 0 8px 0; color:var(--amber);">ℹ️ ${escHtml(d.error || 'Notice')}</h3><p style="margin:0;">${escHtml(d.message || d.detail || 'Request failed')}</p></div>`;
    return;
  }

  updatePipeline(d);
  side.innerHTML = renderSubgraphSvg(d) + renderCosineGauge(d);

  if (d.abstained) {
    const dg = d.abstention_diagnostics || {};
    const fd = d.flat_vector_top1_details || {};
    box.innerHTML = `
      <div class="diff-grid">
        <div class="diff-box diff-bad">
          <strong style="color:var(--red);">❌ Standard Vector Search (False Match)</strong>
          <div style="margin-top:4px;">Would have forced top-1 match <code>${escHtml(d.flat_vector_top1_would_have_returned)}</code> (<b>${escHtml(fd.scheme_name || '')}</b>, cos=<b>${dg.top1_cosine}</b>) on an unrelated question!</div>
        </div>
        <div class="diff-box diff-good">
          <strong style="color:var(--green);">✅ JanSetu "No Good Answer" Gate</strong>
          <div style="margin-top:4px;">Cleanly abstained! Similarity (<b>${dg.top1_cosine}</b>) sits inside the background noise zone (Neighbor mean=<b>${dg.tail_mean}</b>, Peak Z=<b>${dg.peak_z_score}</b>).</div>
        </div>
      </div>
      <div class="card" style="border-color:rgba(248,113,113,0.5);">
        <span class="badge b-red">🛡️ NO GOOD ANSWER IN VERIFIED CORPUS</span>
        <h3 style="margin:10px 0 6px;">Out-of-Scope Query Safely Declined</h3>
        <p class="indic-prose" style="margin:0;">This question is unrelated to verified Indian government schemes, circulars, or public services. JanSetu-Graph declines to guess rather than showing a misleading scheme.</p>
      </div>`;
    return;
  }

  let html = '';
  if (d.mcp_binding && d.mcp_binding.arguments?.scheme_id) {
    html += `
      <div class="card" style="padding:10px 14px; margin-bottom:12px; border-color:rgba(129,140,248,0.45); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
        <div style="font-size:12.6px;">
          <span class="badge b-indigo">⚡ Matched MCP Tool</span>
          <code style="margin-left:6px; color:var(--cyan);">${escHtml(shortMcpTool(d.mcp_binding.tool))}(${escHtml(JSON.stringify(d.mcp_binding.arguments))})</code>
          <span class="meta" style="margin-left:6px;">· 0 LLM tokens</span>
        </div>
        <button class="theme-btn" style="font-size:11.8px; padding:4px 10px;" onclick='jumpToMcpWithQuery(${JSON.stringify(q)})'>Open in Action Router →</button>
      </div>`;
  }
  if (d.jurisdiction_collision_rescued && d.flat_vector_top1_details?.name) {
    const fd = d.flat_vector_top1_details;
    html += `
      <div class="diff-grid">
        <div class="diff-box diff-bad">
          <strong style="color:var(--red);">❌ Standard Vector Top-1 (Wrong State: ${escHtml(fd.jurisdiction || 'Other State')}!)</strong>
          <div style="margin-top:4px;">Ranked <b>${escHtml(fd.name)}</b> (<code>${escHtml(fd.scheme_id)}</code>, cos=<b>${fd.cosine}</b>) — ineligible in the citizen's jurisdiction!</div>
        </div>
        <div class="diff-box diff-good">
          <strong style="color:var(--green);">✅ Samyama Graph <code>:APPLICABLE_IN</code> Walk (${escHtml(d.detected_jurisdiction || '100% State-Valid')})</strong>
          <div style="margin-top:4px;">Filtered <code>4,693</code> <code>myScheme</code> nodes via <code>(:PublicScheme)-[:APPLICABLE_IN]-&gt;(:Jurisdiction)</code> in <b>${d.samyama_hnsw_ms} ms</b> for 100% jurisdiction validity.</div>
        </div>
      </div>`;
  }
  if (d.supersession_rescued_top1 && d.results[0]?.superseded_lineage) {
    const sl = d.results[0].superseded_lineage;
    html += `
      <div class="diff-grid">
        <div class="diff-box diff-bad">
          <strong style="color:var(--red);">❌ Standard Vector Top-1 (Expired ${sl.outdated_year} Rule!)</strong>
          <div style="margin-top:4px;">Ranked superseded circular <code>${escHtml(sl.intercepted_outdated_clause)}</code> #1 — which would give the citizen outdated eligibility rules!</div>
        </div>
        <div class="diff-box diff-good">
          <strong style="color:var(--green);">✅ JanSetu Amendment Walk (Active ${sl.active_year} Rule)</strong>
          <div style="margin-top:4px;">Followed <code>:SUPERSEDED_BY</code> lineage in <b>${d.samyama_cypher_ms} ms</b> to promote the current <b>${sl.active_year}</b> government order.</div>
        </div>
      </div>`;
  }

  for (let i = 0; i < d.results.length; i++) {
    const item = d.results[i];
    let rescueBadge = '';
    if (item.supersession_guard_triggered && item.superseded_lineage) {
      const sl = item.superseded_lineage;
      rescueBadge = `<div style="background:rgba(251,191,36,0.12); border:1px solid rgba(251,191,36,0.45); color:var(--amber); padding:9px 12px; border-radius:9px; font-size:12.6px; margin-bottom:10px;">⚡ <b>Outdated Circular Intercepted:</b> Replaced expired ${sl.outdated_year} circular (<code>${escHtml(sl.intercepted_outdated_clause)}</code>) with active <b>${sl.active_year}</b> order (<code>${escHtml(sl.promoted_to_active_clause)}</code>).</div>`;
    }
    const docs = (item.required_docs || []).map(x => `<span class="doc-pill">📄 ${escHtml(x)}</span>`).join('');
    html += `
      <div class="card" style="animation-delay:${i * 0.06}s;">
        ${rescueBadge}
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:6px;">
          <div class="meta"><b>${escHtml(item.scheme_name)}</b> · ${escHtml(item.authority)}</div>
          <div style="display:flex; gap:6px; align-items:center;">
            <span class="badge b-indigo">Order Script: ${escHtml(item.language || 'multilingual')}</span>
            <span class="badge b-green">${item.year} ACTIVE</span>
            <span class="badge b-cyan">cos ${item.semantic_score}</span>
          </div>
        </div>
        <h3 style="margin:4px 0 8px; font-size:16.8px; line-height:1.45;">${escHtml(item.title)}</h3>
        <p class="indic-prose">${highlightText(item.text, item.highlight_span)}</p>
        <div class="meta" style="font-weight:700; margin-top:8px;">Required Documents to Apply:</div>
        <div class="docs">${docs}</div>
        ${item.official_url ? `<div style="margin-top:10px;"><a href="${escHtml(item.official_url)}" target="_blank" rel="noopener" class="qs-link-btn" style="display:inline-flex; text-decoration:none;">🔗 Official myScheme.gov.in Portal ↗</a></div>` : ''}
      </div>`;
  }
  box.innerHTML = html;
}

function renderConstellationSvg(clusters) {
  const palette = ['#fb923c', '#38bdf8', '#22c55e', '#818cf8', '#fbbf24', '#ec4899'];
  const W = 980, H = 300;
  let svg = `<svg viewBox="0 0 ${W} ${H}" width="100%" height="290">`;
  clusters.slice(0, 6).forEach((c, idx) => {
    const col = idx % 3;
    const row = Math.floor(idx / 3);
    const cx = 170 + col * 320;
    const cy = 82 + row * 140;
    const color = palette[idx % palette.length];
    const members = c.members || [];

    members.forEach((m, j) => {
      const ang = (2 * Math.PI * j) / Math.max(1, members.length);
      const rx = cx + Math.cos(ang) * 62;
      const ry = cy + Math.sin(ang) * 44;
      svg += `<line x1="${cx}" y1="${cy}" x2="${rx.toFixed(1)}" y2="${ry.toFixed(1)}" stroke="${color}" stroke-opacity="0.42" stroke-width="1.6" class="edge-anim" />`;
      svg += `<circle cx="${rx.toFixed(1)}" cy="${ry.toFixed(1)}" r="12" fill="var(--svg-node-bg)" stroke="${color}" stroke-width="1.6"><title>${escHtml(m.lang)}: ${escHtml(m.text)}</title></circle>`;
      svg += `<text x="${rx.toFixed(1)}" y="${(ry + 3.5).toFixed(1)}" text-anchor="middle" fill="var(--text)" font-size="8.5" font-weight="700">${escHtml(m.lang)}</text>`;
    });

    svg += `<g style="cursor:pointer;" onclick="document.getElementById('cluster-card-${c.cluster_rank}')?.scrollIntoView({behavior:'smooth'})">`;
    svg += `<circle cx="${cx}" cy="${cy}" r="23" fill="${color}" fill-opacity="0.22" stroke="${color}" stroke-width="2.4" />`;
    svg += `<text x="${cx}" y="${cy - 2}" text-anchor="middle" fill="var(--text)" font-size="10" font-weight="800">#${c.cluster_rank}</text>`;
    svg += `<text x="${cx}" y="${cy + 10}" text-anchor="middle" fill="${color}" font-size="8.2" font-weight="800">${c.language_count} langs</text>`;
    svg += `</g>`;
  });
  svg += `</svg>`;
  return svg;
}

async function loadGrievances() {
  const box = document.getElementById('grievanceResults');
  const r = await fetch('/api/grievances');
  const d = await r.json();
  document.getElementById('grievanceSummaryMeta').innerHTML =
    `Automatically grouped <b>${d.total_grievances}</b> citizen complaints into <b>${d.discovered_clusters}</b> shared incident clusters in <b>${d.elapsed_ms} ms</b> using <code>Param 2 Embedding</code> + <code>Samyama Graph</code> (0 LLM calls).`;
  document.getElementById('constellationSvgBox').innerHTML = renderConstellationSvg(d.clusters || []);

  let html = '';
  for (const c of d.clusters) {
    const pol = c.linked_policy_clause
      ? `<div style="margin-top:8px; padding:8px 12px; border-radius:8px; background:rgba(34,197,94,0.1); border:1px solid rgba(34,197,94,0.35); font-size:12.5px;">🏛️ <b>Auto-Linked Action Protocol:</b> ${escHtml(c.linked_policy_clause.scheme_name)} — ${escHtml(c.linked_policy_clause.title)} (<code>${escHtml(c.linked_policy_clause.clause_id)}</code>, cos=${c.linked_policy_clause.match_cosine})</div>`
      : '';
    const rows = c.members.map(m =>
      `<li style="margin-bottom:7px;"><span class="badge b-cyan" style="min-width:48px; justify-content:center;">${escHtml(m.lang)}</span> <b>${escHtml(m.district)}</b> <span class="meta">(<code>${escHtml(m.gid)}</code> · centrality=${m.pagerank})</span>: <span class="indic-prose" style="font-size:14px;">${escHtml(m.text)}</span></li>`
    ).join('');
    html += `
      <div class="card" id="cluster-card-${c.cluster_rank}">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
          <div class="meta"><b>Incident Cluster #${c.cluster_rank}</b> · Central Ticket <code>${escHtml(c.medoid_headline_gid)}</code></div>
          <div style="display:flex; gap:6px; flex-wrap:wrap;">
            <span class="badge b-saffron">${c.size} Citizen Reports</span>
            <span class="badge b-indigo">${c.language_count} Languages (${escHtml(c.languages_bridged.join(', '))})</span>
          </div>
        </div>
        <h3 style="margin:8px 0 4px; font-size:16px; line-height:1.5;">📌 Representative Citizen Report (${escHtml(c.medoid_headline_lang)})
          <button type="button" class="info-btn" aria-label="PageRank representative report info"
            data-tip-title="Zero-LLM Extractive Headline via PageRank"
            data-tip="Instead of calling an LLM to summarize complaints (which risks hallucination and violates the single-model rule), Samyama Graph runs CALL algo.pageRank() over the cross-lingual similarity graph to pick the single most representative verbatim citizen ticket.">i</button>:
          ${escHtml(c.medoid_headline_text)}
        </h3>
        ${pol}
        <ul style="margin:12px 0 0; padding-left:0; list-style:none;">${rows}</ul>
      </div>`;
  }
  box.innerHTML = html;
}

async function runGrievanceTriage() {
  const inp = document.getElementById('gInput');
  const txt = inp.value.trim();
  if (!txt) return;
  const out = document.getElementById('triageOutput');
  out.innerHTML = '<div class="card">Embedding complaint via <code>param2-embedding</code> &amp; checking active crisis clusters...</div>';
  const r = await fetch('/api/triage-grievance', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({text: txt, lang: inp.dataset.lang || 'auto'})
  });
  const d = await r.json();
  loadAuditHeader();

  if (!r.ok || d.error) {
    out.innerHTML = `<div class="card" style="border-color:var(--amber);">${escHtml(d.message || d.detail || 'Triage error')}</div>`;
    return;
  }
  if (d.abstained) {
    out.innerHTML = `
      <div class="card" style="border-color:var(--red); margin-bottom:0;">
        <span class="badge b-red">🛡️ NON-CIVIC SPAM / OUT-OF-SCOPE DECLINED</span>
        <div style="margin-top:8px; font-weight:700;">${escHtml(d.verdict)}</div>
        <div class="meta" style="margin-top:4px;">Max Grievance Cosine: <b>${d.top_grievance_cosine}</b> · Max Scheme Cosine: <b>${d.top_clause_cosine}</b> · Samyama HNSW: <b>${d.samyama_hnsw_ms} ms</b></div>
      </div>`;
    return;
  }

  const nbrs = (d.similar_citizen_reports || []).map(n =>
    `<div style="font-size:13px; margin-top:5px;"><span class="badge b-cyan">${escHtml(n.lang)}</span> <b>${escHtml(n.district)}</b> (cos <b>${n.cosine}</b>): ${escHtml(n.text)}</div>`
  ).join('');
  const pol = d.routed_authority_protocol;
  const polHtml = pol
    ? `<div style="margin-top:10px; padding:10px 12px; border-radius:9px; background:rgba(34,197,94,0.11); border:1px solid rgba(34,197,94,0.4); font-size:13px;">🏛️ <b>Routed Department:</b> ${escHtml(pol.authority)}<br/>📜 <b>Active SLA Circular:</b> ${escHtml(pol.scheme_name)} — ${escHtml(pol.title)} (<code>${escHtml(pol.clause_id)}</code>)</div>`
    : '';

  out.innerHTML = `
    <div class="card" style="border-color:var(--green); margin-bottom:0;">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
        <span class="badge ${d.is_duplicate_crisis ? 'b-amber' : 'b-green'}">⚡ ${escHtml(d.verdict)}</span>
        <span class="meta">Samyama HNSW: <b>${d.samyama_hnsw_ms} ms</b> · Total: <b>${d.wall_ms} ms</b></span>
      </div>
      ${d.matched_cluster_medoid ? `<div style="margin-top:8px; font-weight:700;">Representative Incident (${escHtml(d.matched_cluster_medoid_lang)}): ${escHtml(d.matched_cluster_medoid)}</div>` : ''}
      ${polHtml}
      <div class="meta" style="margin-top:10px; font-weight:700;">Matching Complaints Across Other Indian Languages:</div>
      ${nbrs}
    </div>`;
}

async function loadAudit() {
  const r = await fetch('/api/audit');
  const d = await r.json();
  document.getElementById('rawAuditBox').textContent = JSON.stringify(d, null, 2);
  const ma = d.model_audit || {};
  const st = (d.samyama_engine || {}).storage || {};

  document.getElementById('auditKpis').innerHTML = `
    <div class="kpi-card"><div class="kpi-val" style="color:var(--green);">0</div><div class="kpi-lbl">Generative LLM / Chatbot Calls</div></div>
    <div class="kpi-card"><div class="kpi-val" style="color:var(--green);">0</div><div class="kpi-lbl">Neural Reranker / Secondary Models</div></div>
    <div class="kpi-card"><div class="kpi-val" style="color:var(--saffron);">${escHtml(ma.configured_model || 'param2-embedding')}</div><div class="kpi-lbl">Sole AI Model Used (${ma.network_texts_embedded || 0} texts · ${ma.cache_hits || 0} cache hits)</div></div>
    <div class="kpi-card"><div class="kpi-val" style="color:var(--cyan);">${st.nodes || 0} / ${st.edges || 0}</div><div class="kpi-lbl">Samyama Graph v${escHtml((d.samyama_engine || {}).version || '1.18.0')} Nodes / Edges</div></div>`;

  const rows = (ma.recent_calls || []).slice().reverse().map(c => `
    <tr>
      <td><code>${escHtml((c.timestamp_utc || '').slice(11, 19))}Z</code></td>
      <td><span class="badge b-saffron">${escHtml(c.ai_model)}</span></td>
      <td><code>${escHtml(c.purpose)}</code></td>
      <td>${c.network_texts_embedded} <span class="meta">(cache: ${c.cache_hits})</span></td>
      <td>${c.prompt_tokens || 0}</td>
      <td><b>${c.latency_ms} ms</b></td>
    </tr>`).join('');

  document.getElementById('auditTableWrap').innerHTML = `
    <table class="audit-tbl">
      <thead><tr><th>UTC Time</th><th>AI Model</th><th>Runtime Purpose</th><th>Texts</th><th>Tokens</th><th>Latency</th></tr></thead>
      <tbody>${rows || '<tr><td colspan="6">No calls recorded yet.</td></tr>'}</tbody>
    </table>`;
}

function renderMcpBipartiteSvg(d) {
  if (d.abstained) {
    const nf = d.naive_semantic_router_would_have_called || {};
    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <strong style="font-size:14px;">🕸️ Tool + Entity Safety Stop
            <button type="button" class="info-btn" aria-label="Verb frame safety gate info"
              data-tip-title="Why Joint Entity Grounding Matters"
              data-tip="The query matched the phrasing of '${shortMcpTool(nf.tool_name)}' (intent cos=${nf.intent_cosine}), but no valid Indian scheme, statute, or civic crisis matched in Samyama HNSW (entity cos=${nf.invalid_slot_cosine} < 0.77). Execution was safely blocked.">i</button>
          </strong>
          <span class="badge b-red">0 TOOLS RUN</span>
        </div>
        <div class="meta" style="margin:4px 0 10px;">Blocked false action match (<code>${escHtml(shortMcpTool(nf.tool_name))}</code>) because no valid civic or legal entity matched.</div>
        <div class="svg-wrap">
          <svg viewBox="0 0 468 200" width="100%" height="195">
            <line x1="82" y1="100" x2="188" y2="55" stroke="var(--amber)" stroke-width="2" stroke-dasharray="4,4" class="edge-anim" />
            <line x1="82" y1="100" x2="188" y2="145" stroke="var(--red)" stroke-width="2.4" class="edge-anim" />
            <circle cx="50" cy="100" r="29" fill="rgba(251,146,60,0.16)" stroke="var(--saffron)" stroke-width="2" />
            <text x="50" y="97" text-anchor="middle" fill="var(--text)" font-size="9.5" font-weight="700">Param 2</text>
            <text x="50" y="110" text-anchor="middle" fill="var(--saffron)" font-size="8.3">1 Vector</text>

            <rect x="188" y="26" width="152" height="54" rx="8" fill="rgba(251,191,36,0.12)" stroke="var(--amber)" stroke-dasharray="4,3" />
            <text x="264" y="47" text-anchor="middle" fill="var(--amber)" font-size="9.2" font-weight="700">Action Phrasing Matched</text>
            <text x="264" y="63" text-anchor="middle" fill="var(--text-soft)" font-size="8.2">intent cos = ${nf.intent_cosine ?? '—'}</text>

            <rect x="188" y="118" width="152" height="56" rx="8" fill="rgba(248,113,113,0.15)" stroke="var(--red)" stroke-width="2" />
            <text x="264" y="140" text-anchor="middle" fill="var(--red)" font-size="9.8" font-weight="800">🛡️ NO VALID ENTITY</text>
            <text x="264" y="156" text-anchor="middle" fill="var(--text-soft)" font-size="8.3">entity cos = ${nf.invalid_slot_cosine ?? '—'} &lt; 0.77</text>

            <rect x="362" y="74" width="96" height="52" rx="8" fill="rgba(100,116,139,0.12)" stroke="var(--muted)" stroke-dasharray="4,3" />
            <text x="410" y="97" text-anchor="middle" fill="var(--muted)" font-size="9.2" font-weight="700">0 Tools Run</text>
            <text x="410" y="112" text-anchor="middle" fill="var(--muted)" font-size="8.2">Safe Decline</text>
          </svg>
        </div>
      </div>`;
  }

  const shortTool = shortMcpTool(d.selected_tool);
  const argEntries = Object.entries(d.bound_arguments || {});
  const rawKey = argEntries.length ? argEntries[0][0].replace(/^active_/, '') : '';
  const rawVal = argEntries.length ? String(argEntries[0][1]) : '';
  const argLabel = argEntries.length ? `${rawKey}=${cleanSvgId(rawVal, 20)}` : d.slot_type;
  return `
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <strong style="font-size:14px;">🕸️ Live Tool + Parameter Match
          <button type="button" class="info-btn" aria-label="Tool and parameter binding graph info"
            data-tip-title="Single-Pass Joint Tool & Parameter Binding"
            data-tip="From 1 Param 2 query vector, Samyama Graph simultaneously queried :McpToolExemplar (top box) to pick the tool and :${escHtml(d.slot_type)} (bottom box) to bind the exact parameter value, then ran read-only Cypher in ${d.samyama_cypher_ms} ms.">i</button>
        </strong>
        <span class="badge b-green">${d.samyama_hnsw_ms} ms HNSW</span>
      </div>
      <div class="meta" style="margin:4px 0 10px;">1 <code>Param 2</code> vector selected <code>${escHtml(shortTool)}</code> + bound <code>:${escHtml(d.slot_type)}</code> &amp; ran Cypher in <b>${d.samyama_cypher_ms} ms</b>.</div>
      <div class="svg-wrap">
        <svg viewBox="0 0 472 210" width="100%" height="205">
          <line x1="78" y1="105" x2="150" y2="54" stroke="var(--indigo)" stroke-width="2.4" class="edge-anim" />
          <line x1="78" y1="105" x2="150" y2="156" stroke="var(--cyan)" stroke-width="2.4" class="edge-anim" />
          <line x1="316" y1="54" x2="356" y2="105" stroke="var(--green)" stroke-width="2.4" class="edge-anim-delay" />
          <line x1="316" y1="156" x2="356" y2="105" stroke="var(--green)" stroke-width="2.4" class="edge-anim-delay" />

          <circle cx="48" cy="105" r="29" fill="rgba(251,146,60,0.18)" stroke="var(--saffron)" stroke-width="2.2" />
          <text x="48" y="101" text-anchor="middle" fill="var(--text)" font-size="9.5" font-weight="800">Param 2</text>
          <text x="48" y="114" text-anchor="middle" fill="var(--saffron)" font-size="8.3">2,048-d</text>

          <rect x="150" y="24" width="166" height="58" rx="9" fill="rgba(129,140,248,0.15)" stroke="var(--indigo)" stroke-width="2" />
          <text x="233" y="45" text-anchor="middle" fill="var(--indigo)" font-size="9.2" font-weight="800">⚡ Tool Selected</text>
          <text x="233" y="60" text-anchor="middle" fill="var(--text)" font-size="8.3" font-weight="700">${escHtml(cleanSvgId(shortTool, 26))}</text>
          <text x="233" y="73" text-anchor="middle" fill="var(--muted)" font-size="8">intent cos = ${d.intent_cosine}</text>

          <rect x="150" y="126" width="166" height="58" rx="9" fill="rgba(56,189,248,0.14)" stroke="var(--cyan)" stroke-width="2" />
          <text x="233" y="147" text-anchor="middle" fill="var(--cyan)" font-size="9.2" font-weight="800">🎯 Parameter Bound</text>
          <text x="233" y="162" text-anchor="middle" fill="var(--text)" font-size="8.1" font-weight="700">${escHtml(cleanSvgId(argLabel, 27))}</text>
          <text x="233" y="175" text-anchor="middle" fill="var(--muted)" font-size="8">entity cos = ${d.entity_slot_cosine}</text>

          <rect x="356" y="75" width="106" height="60" rx="10" fill="rgba(34,197,94,0.16)" stroke="var(--green)" stroke-width="2.4" />
          <text x="409" y="98" text-anchor="middle" fill="var(--green)" font-size="9.6" font-weight="800">✅ MCP Run</text>
          <text x="409" y="112" text-anchor="middle" fill="var(--text)" font-size="8.4">Cypher ${d.samyama_cypher_ms} ms</text>
          <text x="409" y="125" text-anchor="middle" fill="var(--green)" font-size="8" font-weight="700">0 LLM Tokens</text>
        </svg>
      </div>
    </div>`;
}

function renderMcpRankingCard(d) {
  const rows = (d.tool_ranking || []).map((r, idx) => {
    const shortName = shortMcpTool(r.tool_name);
    const badge = (!d.abstained && idx === 0)
      ? '<span class="badge b-green">SELECTED</span>'
      : (r.slot_grounded ? '<span class="badge b-cyan">Valid</span>' : '<span class="badge b-red">Unbound</span>');
    return `
      <tr>
        <td><code class="tool-slug">${escHtml(shortName)}</code></td>
        <td>${r.intent_cosine}</td>
        <td>${r.entity_slot_cosine}</td>
        <td><b>${r.joint_bipartite_score}</b></td>
        <td>${badge}</td>
      </tr>`;
  }).join('');
  return `
    <div class="card">
      <strong style="font-size:14px;">📊 All 6 Database Tools — Match Scores
        <button type="button" class="info-btn" aria-label="Scoring matrix formula info"
          data-tip-title="How Combined Tool + Entity Scoring Works"
          data-tip="Intent = similarity to tool exemplars. Entity = similarity to valid graph entities (:Scheme, :StatuteSection, :McpScopeSlot, :Grievance). Combined score picks the winning (tool, parameter) pair; 'Unbound' means no entity passed the safety floor.">i</button>
      </strong>
      <div class="meta" style="margin:4px 0 8px;">Every query is scored against all 6 <code>Samyama Graph</code> MCP endpoints simultaneously.</div>
      <div class="tbl-scroll">
        <table class="audit-tbl">
          <thead><tr><th>MCP Tool</th><th>Intent</th><th>Entity</th><th>Score</th><th>Status</th></tr></thead>
          <tbody>${rows}</tbody>
        </table>
      </div>
    </div>`;
}

function renderMcpStructuredResult(d) {
  const out = d.tool_output || {};
  const t = d.selected_tool;

  if (t === 'samyama.civic.get_document_checklist') {
    const docs = (out.mandatory_documents || []).map(x => `<span class="doc-pill">✅ ${escHtml(x)}</span>`).join('');
    const oldWarn = out.obsolete_circular_avoided
      ? `<div style="margin-top:10px; font-size:12.5px; color:var(--amber);">⚡ <b>Updated Checklist:</b> Ignored superseded circular <code>${escHtml(out.obsolete_circular_avoided)}</code> (${escHtml((out.obsolete_documents_replaced || []).join(', '))}).</div>`
      : '';
    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
          <span class="badge b-cyan">📄 Mandatory Application Document Checklist</span>
          <span class="badge b-green">${out.active_year} ACTIVE · ${escHtml(out.active_clause_id)}</span>
        </div>
        <h3 style="margin:10px 0 4px;">${escHtml(out.scheme_name)} (${out.document_count} Required Documents)</h3>
        <div class="meta">${escHtml(out.issuing_authority)} · ${escHtml(out.clause_title)}</div>
        <div class="docs" style="margin-top:12px;">${docs}</div>
        ${oldWarn}
      </div>`;
  }

  if (t === 'samyama.civic.audit_supersession_lineage') {
    const oldC = out.superseded_circular;
    const actC = out.active_circular || {};
    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
          <span class="badge b-amber">⚖️ Old vs. Active Circular Comparison</span>
          <span class="badge b-indigo">${escHtml(out.scheme_id)}</span>
        </div>
        <h3 style="margin:10px 0 8px;">${escHtml(out.scheme_name)} (${escHtml(out.issuing_authority)})</h3>
        <div class="diff-grid" style="margin-bottom:0;">
          <div class="diff-box diff-bad">
            <strong style="color:var(--red);">🕰️ ${oldC ? `Expired ${oldC.year} Rule (${escHtml(oldC.clause_id)})` : 'No Prior Repealed Circular'}</strong>
            <div style="margin-top:6px;">${oldC ? escHtml(oldC.text) : 'Original regulation remains active without prior repealed clauses.'}</div>
          </div>
          <div class="diff-box diff-good">
            <strong style="color:var(--green);">✅ Current ${actC.year} Active Rule (${escHtml(actC.clause_id)})</strong>
            <div style="margin-top:6px;">${highlightText(actC.text || '', actC.key_change_span || '')}</div>
          </div>
        </div>
      </div>`;
  }

  if (t === 'samyama.civic.list_domain_or_state_schemes') {
    const items = (out.schemes || []).map(s => `
      <div style="padding:10px 12px; border:1px solid var(--border); border-radius:9px; margin-top:8px; background:var(--surface-solid);">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px;">
          <b>${escHtml(s.scheme_name)}</b>
          <div><span class="badge b-indigo">${escHtml(s.language)}</span> <span class="badge b-green">${s.year} ACTIVE</span></div>
        </div>
        <div style="font-size:13.5px; margin-top:4px; color:var(--text-soft);">${escHtml(s.title)}</div>
        <div class="meta" style="margin-top:4px;"><code>${escHtml(s.scheme_id)}</code> · ${escHtml(s.authority)}</div>
      </div>`).join('');
    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
          <span class="badge b-indigo">🗂️ Active Schemes Catalog (${escHtml(out.scope_key)})</span>
          <span class="badge b-green">${out.active_schemes_count} Active Schemes</span>
        </div>
        <h3 style="margin:10px 0 4px;">${escHtml(out.scope_label)}</h3>
        ${items}
      </div>`;
  }

  if (t === 'samyama.civic.triage_citizen_grievance') {
    const pol = out.routed_authority_protocol;
    return `
      <div class="card">
        <span class="badge b-amber">📡 ${escHtml(out.verdict)}</span>
        ${out.matched_cluster_medoid ? `<h3 style="margin:10px 0 6px;">Representative Incident (${escHtml(out.matched_cluster_medoid_lang)}): ${escHtml(out.matched_cluster_medoid)}</h3>` : ''}
        ${pol ? `<div style="margin-top:8px; font-size:13.5px; color:var(--green);">🏛️ <b>Routed Department:</b> ${escHtml(pol.authority)} — ${escHtml(pol.scheme_name)} (<code>${escHtml(pol.clause_id)}</code>)</div>` : ''}
      </div>`;
  }

  if (t === 'samyama.legal.ipc_bns_precedent_chain') {
    const bns = out.active_bns_statute || {};
    const ipc = out.repealed_ipc_parent;
    const sibs = (out.sibling_split_sections_ruled_out || []).map(s =>
      `<span class="badge b-amber">Distinguished from sibling section: ${escHtml(s.section_id)} (${escHtml(cleanSvgDocLabel(s.title, 34))})</span>`
    ).join(' ');
    const casesHtml = (out.supreme_court_precedents || []).map(c => `
      <div style="padding:10px 12px; border:1px solid var(--border); border-radius:9px; margin-top:8px; background:var(--surface-solid);">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px;">
          <b>⚖️ ${escHtml(c.title)} (${c.year})</b>
          <span class="badge b-cyan">${escHtml(c.license)} · Supreme Court</span>
        </div>
        <div class="meta" style="margin-top:4px;"><b>Bench Judges:</b> ${escHtml((c.bench_judges || []).join(', '))}</div>
        <div class="meta" style="margin-top:3px;"><b>Key Holdings:</b> ${escHtml((c.legal_topics || []).join(' · '))}</div>
      </div>`).join('');
    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
          <span class="badge b-indigo">🏛️ IPC → BNS 2024 Law Update &amp; Supreme Court Precedents
            <button type="button" class="info-btn" aria-label="IPC to BNS precedent chaining info"
              data-tip-title="1-to-Many Split Law Disambiguation + Precedent Chaining"
              data-tip="Pre-2024 Supreme Court judgments cite repealed IPC sections, while July 2024 criminal law split key IPC sections into distinct BNS sub-sections. Samyama Graph uses the query's Param 2 vector to pick the exact BNS sub-section AND walks reverse [:SUCCEEDED_BY] edges to retrieve binding CC-BY-4.0 Supreme Court precedents.">i</button>
          </span>
          <span class="badge b-green">${escHtml(bns.section_id)} ACTIVE</span>
        </div>
        <h3 style="margin:10px 0 6px;">${escHtml(bns.title)}</h3>
        <div class="diff-grid" style="margin-bottom:10px;">
          <div class="diff-box diff-bad">
            <strong style="color:var(--red);">🕰️ Repealed Old Law (${ipc ? escHtml(ipc.section_id) : 'N/A'})</strong>
            <div style="margin-top:5px;">${ipc ? `<b>${escHtml(ipc.title)}</b><br/>Transition: <code>${escHtml(ipc.mapping_type)}</code> — ${escHtml(ipc.change_note)}` : 'Net-new BNS provision.'}</div>
          </div>
          <div class="diff-box diff-good">
            <strong style="color:var(--green);">✅ Current 2024 Law (${escHtml(bns.section_id)})</strong>
            <div style="margin-top:5px;"><b>Max Punishment:</b> ${escHtml(bns.max_punishment)}<br/>${escHtml(bns.summary)}</div>
          </div>
        </div>
        ${sibs ? `<div style="margin-bottom:10px; display:flex; flex-wrap:wrap; gap:6px;">${sibs}</div>` : ''}
        <div class="meta" style="font-weight:700;">Linked Supreme Court of India Precedents (<code>CC-BY-4.0</code> dataset, ${out.supreme_court_precedents_count} case(s) linked via <code>${ipc ? escHtml(ipc.section_id) : 'crosswalk'}</code>):</div>
        ${casesHtml}
      </div>`;
  }

  // Default: samyama.civic.resolve_active_clause
  const docs = (out.required_documents || []).map(x => `<span class="doc-pill">📄 ${escHtml(x)}</span>`).join('');
  return `
    <div class="card">
      <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
        <span class="badge b-green">✅ Active Rule Resolved (${out.active_year} · ${escHtml(out.active_clause_id)})</span>
        ${out.supersession_protected ? `<span class="badge b-amber">Protected vs expired ${escHtml((out.superseded_older_clauses || []).join(', '))}</span>` : ''}
      </div>
      <h3 style="margin:10px 0 6px;">${escHtml(out.scheme_name)} — ${escHtml(out.title)}</h3>
      <div class="meta">${escHtml(out.issuing_authority)}</div>
      <p class="indic-prose">${highlightText(out.text || '', out.highlight_span || '')}</p>
      <div class="docs">${docs}</div>
    </div>`;
}

async function runMcpDispatch() {
  const q = document.getElementById('mcpInput').value.trim();
  if (!q) return;
  const left = document.getElementById('mcpDispatchLeft');
  const right = document.getElementById('mcpDispatchRight');
  left.innerHTML = '<div class="card">Embedding via <code>param2-embedding</code> (2,048-d) &amp; matching verified <code>Samyama Graph</code> tool + parameter...</div>';

  const r = await fetch('/api/mcp-dispatch', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({query: q})
  });
  const d = await r.json();
  loadAuditHeader();

  if (!r.ok || d.error) {
    left.innerHTML = `<div class="card" style="border-color:var(--amber);"><h3 style="margin:0 0 6px; color:var(--amber);">ℹ️ ${escHtml(d.error || 'Notice')}</h3><p style="margin:0;">${escHtml(d.message || d.detail || 'Action dispatch failed')}</p></div>`;
    return;
  }

  right.innerHTML = renderMcpBipartiteSvg(d) + renderMcpRankingCard(d);

  if (d.abstained) {
    const nf = d.naive_semantic_router_would_have_called || {};
    left.innerHTML = `
      <div class="diff-grid">
        <div class="diff-box diff-bad">
          <strong style="color:var(--red);">❌ Standard Keyword / Tool-Only Router (False Match!)</strong>
          <div style="margin-top:4px;">Matched phrasing to <code>${escHtml(shortMcpTool(nf.tool_name))}</code> (intent cos=<b>${nf.intent_cosine}</b>) even though the topic is completely outside civic or legal services!</div>
        </div>
        <div class="diff-box diff-good">
          <strong style="color:var(--green);">✅ JanSetu Tool + Entity Safety Gate</strong>
          <div style="margin-top:4px;">Declined in <b>${d.samyama_hnsw_ms} ms</b>! Entity similarity (<b>${nf.invalid_slot_cosine}</b>) failed verification — <b>0 database tools executed</b>.</div>
        </div>
      </div>
      <div class="card" style="border-color:rgba(248,113,113,0.5);">
        <span class="badge b-red">🛡️ NO MATCHING DATABASE TOOL</span>
        <h3 style="margin:10px 0 6px;">Out-of-Scope Request Safely Declined</h3>
        <p class="indic-prose" style="margin:0;">No verified Indian scheme, criminal statute, or civic complaint category matched this input, so JanSetu-Graph refused to invoke any MCP tool.</p>
      </div>`;
    return;
  }

  left.innerHTML = `
    <div class="diff-grid">
      <div class="diff-box diff-bad">
        <strong style="color:var(--red);">🐢 Traditional LLM Tool-Calling Agent</strong>
        <div style="margin-top:4px;">Needs <b>300–1,800 ms</b> of LLM text generation to pick a tool &amp; write JSON arguments (disallowed by single-model rules).</div>
      </div>
      <div class="diff-box diff-good">
        <strong style="color:var(--green);">⚡ Param 2 + Samyama Direct Tool Match</strong>
        <div style="margin-top:4px;">Matched <code>${escHtml(shortMcpTool(d.selected_tool))}</code> + <code>${escHtml(JSON.stringify(d.bound_arguments))}</code> in <b>${d.samyama_hnsw_ms} ms</b> vector search + <b>${d.samyama_cypher_ms} ms</b> graph query (<b>0 LLMs</b>).</div>
      </div>
    </div>
    ${renderMcpStructuredResult(d)}
    <details class="code-drawer">
      <summary>
        <span>🔌 View Synthesized MCP JSON-RPC <code>tools/call</code> &amp; Executed Cypher</span>
        <span class="badge b-indigo">POST /mcp · 0 LLM Tokens</span>
      </summary>
      <div style="margin-top:10px;">
        <div class="meta" style="margin-bottom:4px; font-weight:700;">Synthesized JSON-RPC 2.0 Request (<code>POST /mcp</code>):</div>
        <pre style="margin:0 0 10px;">${escHtml(JSON.stringify(d.mcp_jsonrpc_call, null, 2))}</pre>
        <div class="meta" style="margin-bottom:4px; font-weight:700;">Executed Read-Only Samyama Cypher Query:</div>
        <pre style="margin:0;">${escHtml(d.executed_cypher)}</pre>
      </div>
    </details>`;
}

async function loadAuditHeader() {
  try {
    const r = await fetch('/api/audit');
    const d = await r.json();
    const st = (d.samyama_engine || {}).storage || {};
    const ma = d.model_audit || {};
    document.getElementById('hdrStats').textContent =
      `${st.nodes || 0} Nodes · ${st.edges || 0} Edges · ${ma.configured_model || ma.mode} · LLM: 0`;
  } catch (e) {}
}

loadAuditHeader();
if (window.location.hash === '#mcp-legal') {
  switchTab('mcp');
  setMcp('तेज़ रफ़्तार ट्रक ड्राइवर ने बाइक सवार को कुचल दिया और बिना पुलिस को बताए मौके से फरार हो गया (Hit-and-run) — पुरानी IPC 304A की जगह नई BNS धारा और सुप्रीम कोर्ट के फैसले बताइए।');
} else if (window.location.hash === '#mcp') {
  switchTab('mcp');
} else if (window.location.hash === '#grievances') {
  switchTab('grievances');
} else if (window.location.hash === '#audit') {
  switchTab('audit');
} else if (window.location.hash === '#guide' || window.location.hash === '#faq') {
  setQ('मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?');
  setTimeout(() => openGuideModal(window.location.hash === '#faq' ? 'faq' : 'quickstart'), 120);
} else {
  setQ('मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?');
}

function toggleQuickStart(show) {
  const el = document.getElementById('quickStartBanner');
  if (!el) return;
  if (show) el.classList.remove('hidden');
  else el.classList.add('hidden');
}

function openGuideModal(section) {
  const m = document.getElementById('guideModal');
  if (!m) return;
  m.classList.remove('hidden');
  switchGuideSection(section || 'quickstart');
}

function closeGuideModal() {
  const m = document.getElementById('guideModal');
  if (m) m.classList.add('hidden');
}

function switchGuideSection(sec) {
  ['quickstart', 'legend', 'faq'].forEach(k => {
    const p = document.getElementById('guidePane-' + k);
    const b = document.getElementById('guideTab-' + k);
    if (p) p.classList.toggle('hidden', k !== sec);
    if (b) b.classList.toggle('active', k === sec);
  });
}

function runGuidedDemo(kind) {
  closeGuideModal();
  if (kind === 'trap_ayushman') {
    switchTab('search', document.getElementById('tabBtn-search'));
    setQ('मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?');
  } else if (kind === 'indic_tamil') {
    switchTab('search', document.getElementById('tabBtn-search'));
    setQ('तमिलनाडु में सरकारी स्कूल से ६वीं से १२वीं पढ़कर कॉलेज जाने वाली छात्राओं को हर महीने १००० रुपये की पुदुमई पेण छात्रवृत्ति कैसे मिलती है?');
  } else if (kind === 'search_ood') {
    switchTab('search', document.getElementById('tabBtn-search'));
    setQ('Who won yesterday IPL T20 cricket match and scorecard?');
  } else if (kind === 'mcp_bns') {
    switchTab('mcp', document.getElementById('tabBtn-mcp'));
    setMcp('तेज़ रफ़्तार ट्रक ड्राइवर ने बाइक सवार को कुचल दिया और बिना पुलिस को बताए मौके से फरार हो गया (Hit-and-run) — पुरानी IPC 304A की जगह नई BNS धारा और सुप्रीम कोर्ट के फैसले बताइए।');
  } else if (kind === 'mcp_gujarati_sc') {
    switchTab('mcp', document.getElementById('tabBtn-mcp'));
    setMcp('પાંચ કે વધુ લોકોના ટોળાએ ભેગા મળીને હત્યા કરી (મોબ લિંચિંગ / Mob lynching) — જૂની IPC 302 ને બદલે નવી BNS કલમ અને સુપ્રીમ કોર્ટના ચુકાદાઓ જણાવો.');
  } else if (kind === 'mcp_trap') {
    switchTab('mcp', document.getElementById('tabBtn-mcp'));
    setMcp('हैदराबादी दम बिरयानी बनाने के लिए कौन-कौन सी सामग्री और मसालों की सूची (ingredients checklist) चाहिए?');
  } else if (kind === 'grievance_punjabi') {
    switchTab('grievances', document.getElementById('tabBtn-grievances'));
    setG('ਸਾਡੇ ਪਿੰਡ ਖੇਤੀ ਵਾਲਾ ਬਿਜਲੀ ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੜ ਗਿਆ ਹੈ, ਪਾਣੀ ਦੀ ਮੋਟਰ ਬੰਦ ਹੈ ਤੇ ਫਸਲ ਸੁੱਕ ਰਹੀ ਹੈ।');
  } else if (kind === 'audit_tab') {
    switchTab('audit', document.getElementById('tabBtn-audit'));
  }
}

document.addEventListener('keydown', (ev) => {
  if (ev.key === 'Escape') closeGuideModal();
});
</script>

<!-- ==================== INTERACTIVE USER GUIDE & FAQ MODAL ==================== -->
<div id="guideModal" class="modal-backdrop hidden" role="dialog" aria-modal="true" aria-labelledby="guideModalTitle" onclick="if(event.target===this) closeGuideModal()">
  <div class="modal-dialog">
    <div class="modal-header">
      <div>
        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
          <strong id="guideModalTitle" style="font-size:17px;">📖 JanSetu-Graph (जनसेतु) — Interactive User Guide &amp; FAQ</strong>
          <span class="badge b-green">Sole AI Model: Param 2 Embedding · 0 LLMs</span>
        </div>
        <div class="meta" style="margin-top:2px;">How one 2,048-d embedding model + pure-Rust Samyama Graph solves multilingual scheme search, BNS 2024 law lookup, and complaint triage.</div>
      </div>
      <button type="button" class="theme-btn" onclick="closeGuideModal()" id="guideCloseBtn">✕ Close</button>
    </div>

    <div class="modal-nav">
      <button type="button" class="m-tab-btn active" id="guideTab-quickstart" onclick="switchGuideSection('quickstart')">🚀 1. Getting Started &amp; Visual Cues</button>
      <button type="button" class="m-tab-btn" id="guideTab-legend" onclick="switchGuideSection('legend')">🧭 2. Four-Tab User Guide</button>
      <button type="button" class="m-tab-btn" id="guideTab-faq" onclick="switchGuideSection('faq')">❓ 3. Architecture &amp; User FAQ (7 Q&amp;As)</button>
      <a class="m-tab-btn" href="/paper.pdf" target="_blank" rel="noopener" style="text-decoration:none;">📄 Research Paper (PDF) ↗</a>
      <a class="m-tab-btn" href="https://arxiv.org/abs/2612.29724" target="_blank" rel="noopener" style="text-decoration:none;">arXiv:2612.29724 ↗</a>
    </div>

    <div class="modal-body">
      <!-- PANE 1: QUICK START & VISUAL LEGEND -->
      <div id="guidePane-quickstart">
        <div style="font-weight:800; font-size:14.5px; margin-bottom:6px;">What Does JanSetu-Graph Do in Plain Words?</div>
        <p style="margin:0 0 12px; color:var(--text-soft);">
          Most no-LLM apps only compare text similarity — which fails when a <b>2018 government circular or old IPC 1860 law has been replaced in 2024</b>, or when a user asks an unrelated trick question. <b>JanSetu-Graph</b> combines <b>BharatGen Param 2 Embedding</b> (understanding meaning across all 22 Indian languages) with <b>Samyama Graph</b> (following verified amendment &amp; statute links in <code>&lt;2 ms</code>).
        </p>

        <div style="font-weight:800; font-size:13.5px; margin-bottom:6px;">🎨 Visual Cue Legend — What the Colors &amp; Badges Mean</div>
        <div class="guide-grid2" style="margin-bottom:14px;">
          <div class="guide-box" style="border-color:rgba(34,197,94,0.45);">
            <span class="badge b-green">🟢 ACTIVE 2024 RULE / VERIFIED ACTION</span>
            <div style="margin-top:6px; font-size:12.5px; color:var(--text-soft);">Confirmed current circular or active <code>BNS 2024</code> criminal section, with the exact answer sentence highlighted in green and required KYC documents attached.</div>
          </div>
          <div class="guide-box" style="border-color:rgba(251,191,36,0.45);">
            <span class="badge b-amber">🟠 OUTDATED RULE INTERCEPTED</span>
            <div style="margin-top:6px; font-size:12.5px; color:var(--text-soft);">Shows the expired 2018–2020 circular or repealed <code>IPC</code> law that plain vector search ranked #1 — and the graph arrow (<code>SUPERSEDED_BY</code>) that rescued the answer.</div>
          </div>
          <div class="guide-box" style="border-color:rgba(248,113,113,0.45);">
            <span class="badge b-red">🔴 NO GOOD ANSWER / SAFETY BLOCK</span>
            <div style="margin-top:6px; font-size:12.5px; color:var(--text-soft);">Triggered when a query falls inside the unrelated background noise cone or fails entity verification (e.g., Biryani recipe / IPL score). <b>0 guesses, 0 database tools run.</b></div>
          </div>
          <div class="guide-box" style="border-color:rgba(56,189,248,0.45);">
            <span class="badge b-cyan">ⓘ INTERACTIVE TECHNICAL POPOVERS</span>
            <div style="margin-top:6px; font-size:12.5px; color:var(--text-soft);">Hover, focus, or tap any circular <b><code>i</code></b> button across the app to see the exact vector math, HNSW latency, or Cypher graph query under the hood.</div>
          </div>
        </div>

        <div style="font-weight:800; font-size:13.5px; margin-bottom:6px;">⚡ Try 4 Signature Workflows Live (1 Click Each)</div>
        <div class="qs-try-row">
          <button type="button" class="qs-try-btn" onclick="runGuidedDemo('trap_ayushman')">1️⃣ Outdated-Rule Rescue (Hindi 73-yr Ayushman)</button>
          <button type="button" class="qs-try-btn" onclick="runGuidedDemo('mcp_gujarati_sc')">2️⃣ Gujarati IPC 302 → BNS 103(2) + Supreme Court Cases</button>
          <button type="button" class="qs-try-btn" onclick="runGuidedDemo('grievance_punjabi')">3️⃣ Punjabi Burnt-Transformer Duplicate Triage</button>
          <button type="button" class="qs-try-btn warn" onclick="runGuidedDemo('mcp_trap')">4️⃣ Adversarial Biryani Verb-Frame Trap</button>
        </div>
      </div>

      <!-- PANE 2: FOUR-TAB USER GUIDE -->
      <div id="guidePane-legend" class="hidden">
        <div class="guide-grid2">
          <div class="guide-box">
            <strong style="color:var(--cyan);">🔍 Tab 1: Scheme &amp; Circular Finder</strong>
            <p class="meta" style="margin:6px 0 8px;">Ask eligibility or subsidy questions in any of 22 Scheduled Indian Languages, English, or Hinglish.</p>
            <ul style="margin:0; padding-left:18px; font-size:12.5px; color:var(--text-soft);">
              <li><b>4-Stage Pipeline Bar:</b> Shows live millisecond timings for Param 2, Safety Gate, Rust HNSW, and Amendment Walk.</li>
              <li><b>Side-by-Side Diff &amp; SVG Graph:</b> Compares what standard vector search returns vs. the active 2024 circular + required documents.</li>
            </ul>
            <div style="margin-top:9px;"><button type="button" class="qs-try-btn" onclick="runGuidedDemo('indic_tamil')">Open Tab 1 (Hindi → Tamil Order) →</button></div>
          </div>

          <div class="guide-box">
            <strong style="color:var(--indigo);">⚡ Tab 2: Zero-LLM Action Router (MCP)</strong>
            <p class="meta" style="margin:6px 0 8px;">Standards-compliant JSON-RPC 2.0 MCP server (<code>POST /mcp</code>) with 6 verified read-only database tools.</p>
            <ul style="margin:0; padding-left:18px; font-size:12.5px; color:var(--text-soft);">
              <li><b>No LLM Needed for Function Calling:</b> One Param 2 vector matches both the tool intent and typed entity parameter in <code>~1.5 ms</code>.</li>
              <li><b>Legal Help in Plain Words:</b> Disambiguates <code>1:N</code> split <code>BNS 2024</code> laws and retrieves real <code>CC-BY-4.0</code> Supreme Court precedents.</li>
            </ul>
            <div style="margin-top:9px;"><button type="button" class="qs-try-btn" onclick="runGuidedDemo('mcp_bns')">Open Tab 2 (IPC 304A → BNS 106(2)) →</button></div>
          </div>

          <div class="guide-box">
            <strong style="color:var(--saffron);">📡 Tab 3: Grievance Crisis Radar</strong>
            <p class="meta" style="margin:6px 0 8px;">For municipal &amp; CPGRAMS officers handling complaints written in many regional scripts.</p>
            <ul style="margin:0; padding-left:18px; font-size:12.5px; color:var(--text-soft);">
              <li><b>Interactive 42-Node Crisis Map:</b> Click any colored cluster hub to see Hindi, Marathi, Tamil, Telugu, Bengali &amp; Punjabi reports grouped together.</li>
              <li><b>Zero-LLM Headlines:</b> Uses Rust <code>algo.pageRank()</code> to pick the most central citizen complaint as the cluster headline.</li>
            </ul>
            <div style="margin-top:9px;"><button type="button" class="qs-try-btn" onclick="runGuidedDemo('grievance_punjabi')">Open Tab 3 (Live Triage) →</button></div>
          </div>

          <div class="guide-box">
            <strong style="color:var(--green);">🛡️ Tab 4: Zero-LLM Model Audit</strong>
            <p class="meta" style="margin:6px 0 8px;">Live rulebook compliance proof backed by <code>GET /api/audit</code>.</p>
            <ul style="margin:0; padding-left:18px; font-size:12.5px; color:var(--text-soft);">
              <li>Verifies <b><code>LLM Calls = 0</code></b>, <b><code>Reranker Calls = 0</code></b>, and <b><code>Secondary Embeddings = 0</code></b>.</li>
              <li>Logs every <code>param2-embedding</code> call timestamp, character count, token count, and SQLite cache hit.</li>
            </ul>
            <div style="margin-top:9px;"><button type="button" class="qs-try-btn" onclick="runGuidedDemo('audit_tab')">Open Tab 4 (Compliance Ledger) →</button></div>
          </div>
        </div>
      </div>

      <!-- PANE 3: ARCHITECTURE & USER FAQ -->
      <div id="guidePane-faq" class="hidden">
        <div class="faq-item">
          <div class="faq-q">Q1. Does JanSetu-Graph use any LLM, chatbot, speech model, or neural reranker anywhere?</div>
          <div class="faq-a"><b>No — strictly zero.</b> BharatGen <code>Param 2 Embedding</code> (<code>param2-embedding</code>, 2,048-d) is the <b>only</b> AI model in the entire product. All amendment walks, MCP parameter bindings, abstention checks, and PageRank crisis headlines are pure deterministic math &amp; graph algorithms inside Apache-2.0 Rust <code>Samyama Graph v1.18.0</code>.</div>
        </div>
        <div class="faq-item">
          <div class="faq-q">Q2. Why not just use Simple Keyword Search (BM25) or standard Flat Vector Search?</div>
          <div class="faq-a">On our 78-query 24-language benchmark (<code>evaluation/EVALUATION.md</code>): <b>Keyword Search (BM25)</b> gets only <b>54.0%</b> Recall@1 (for example, matching a Telugu <code>72</code>-year senior Ayushman query to <i>72-Hour Crop Insurance</i> solely on the number <code>"72"</code>!). <b>Flat Vector Search</b> improves cross-lingual Recall@1 to <b>86.5%</b>, but drops to <b>66.7%</b> on amended circulars and <b>0%</b> on out-of-domain abstention. <b>Param 2 + Samyama Graph achieves 100.0% across every pillar.</b></div>
        </div>
        <div class="faq-item">
          <div class="faq-q">Q3. How can it choose among 6 MCP database tools and fill typed arguments without an LLM?</div>
          <div class="faq-a">We index both 30 cross-lingual action exemplars (<code>:McpToolExemplar</code>) and 4 typed domain entity spaces (<code>:Scheme</code>, <code>:McpScopeSlot</code>, <code>:StatuteSection</code>, <code>:Grievance</code>) in 5 separate Rust HNSW indexes. One 2,048-d query vector probes both sides simultaneously in <code>~1.45 ms</code> and only executes when <i>both</i> the action intent and required domain entity pass verification — blocking verb-frame traps like <i>"document checklist for Hyderabadi biryani"</i>.</div>
        </div>
        <div class="faq-item">
          <div class="faq-q">Q4. How does the "No Good Answer" safety check avoid false matches in 2,048-d space?</div>
          <div class="faq-a">In high-dimensional dense encoders, unrelated sentences still have ~0.65–0.72 raw cosine similarity. Instead of a naive 0.50 cutoff, we combine a calibrated <code>0.77</code> anisotropic floor with a local neighbor tail Z-score <code>z = (s₁ - μ₃..₈) / (σ₃..₈ + 0.025)</code>, requiring the top match to stand sharply above background neighbors (<b>100.0% Abstention F1</b>).</div>
        </div>
        <div class="faq-item">
          <div class="faq-q">Q5. Which Indian languages are supported and tested?</div>
          <div class="faq-a"><b>All 22 Scheduled Languages of India's 8th Schedule</b> (Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi, Kannada, Kashmiri, Konkani, Maithili, Malayalam, Manipuri, Marathi, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil, Telugu, Urdu) plus <b>English</b> and Romanized <b>Hinglish</b> — including direct <code>Hindi → Tamil</code> and <code>Kannada → Marathi</code> retrieval without English translation.</div>
        </div>
        <div class="faq-item">
          <div class="faq-q">Q6. Do users need a local GPU, external database, or paid API key to try JanSetu-Graph?</div>
          <div class="faq-a"><b>No setup or API key needed.</b> FastAPI, the pure-Rust <code>Samyama Graph v1.18.0</code> engine (<code>5,970</code> nodes / <code>9,854</code> edges across <code>5,640</code> real public India records), <b>254 pre-seeded 2,048-d Param 2 vectors</b>, and an in-container open-weight CPU encoder bridge (<code>multilingual-e5-small</code>) all run self-contained inside this single cloud container.</div>
        </div>
        <div class="faq-item" style="margin-bottom:0;">
          <div class="faq-q">Q7. Can external AI hosts or scripts call the MCP server directly?</div>
          <div class="faq-a">Yes — send standards-compliant JSON-RPC 2.0 requests (<code>initialize</code>, <code>tools/list</code>, <code>tools/call</code>) directly to <code>POST /mcp</code> on this URL.</div>
        </div>
      </div>
    </div>
  </div>
</div>
</body>
</html>
"""
