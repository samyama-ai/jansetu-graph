"""Flagship Civic-DPI Interactive Web UI for JanSetu-Graph (BharatGen Param 2 Embeddathon 2026).

Pure zero-build HTML5 + CSS3 + SVG animations (0 external JS dependencies, 0 chatbots, 0 hidden speech/LLM models).
"""

UI_HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>JanSetu-Graph (जनसेतु) · Param 2 Embedding × Samyama Graph</title>
  <style>
    :root {
      --bg: #070b14;
      --bg-grad-1: rgba(251, 146, 60, 0.09);
      --bg-grad-2: rgba(56, 189, 248, 0.08);
      --bg-grad-3: rgba(34, 197, 94, 0.06);
      --surface: rgba(17, 25, 44, 0.86);
      --surface-solid: #11192c;
      --card: rgba(23, 34, 59, 0.92);
      --card-hover: rgba(30, 44, 76, 0.98);
      --border: rgba(148, 163, 184, 0.18);
      --border-strong: rgba(56, 189, 248, 0.42);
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
    }
    html[data-theme="light"] {
      --bg: #f8fafc;
      --bg-grad-1: rgba(251, 146, 60, 0.10);
      --bg-grad-2: rgba(14, 165, 233, 0.09);
      --bg-grad-3: rgba(22, 163, 74, 0.07);
      --surface: rgba(255, 255, 255, 0.92);
      --surface-solid: #ffffff;
      --card: #ffffff;
      --card-hover: #f1f5f9;
      --border: rgba(15, 23, 42, 0.12);
      --border-strong: rgba(2, 132, 199, 0.45);
      --text: #0f172a;
      --text-soft: #334155;
      --muted: #64748b;
      --saffron: #ea580c;
      --cyan: #0284c7;
      --indigo: #4f46e5;
      --green: #16a34a;
      --amber: #d97706;
      --red: #dc2626;
      --shadow: 0 10px 28px rgba(15, 23, 42, 0.07);
      --code-bg: #f1f5f9;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', 'Noto Sans', 'Noto Sans Devanagari', 'Noto Sans Tamil', 'Noto Sans Telugu', sans-serif;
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
      padding: 12px 24px;
    }
    .header-inner {
      max-width: 1360px;
      margin: 0 auto;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }
    .brand { display: flex; align-items: center; flex-wrap: wrap; gap: 10px; }
    .brand-logo {
      width: 34px; height: 34px; border-radius: 9px;
      background: linear-gradient(135deg, #fb923c, #2563eb);
      display: grid; place-items: center; color: #fff; font-weight: 800; font-size: 16px;
      box-shadow: 0 4px 14px rgba(251, 146, 60, 0.35);
    }
    .brand-title { font-size: 19px; font-weight: 800; letter-spacing: -0.02em; }
    .badge {
      display: inline-flex; align-items: center; gap: 5px;
      padding: 4px 10px; border-radius: 999px; font-size: 11.5px; font-weight: 700;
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
    .container { max-width: 1360px; margin: 0 auto; padding: 20px 24px 48px; }

    /* Hero KPI strip */
    .kpi-grid {
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin-bottom: 18px;
    }
    @media (max-width: 960px) { .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
    .kpi-card {
      background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
      padding: 13px 16px; box-shadow: var(--shadow);
      transition: transform 0.18s ease, border-color 0.18s ease;
    }
    .kpi-card:hover { transform: translateY(-2px); border-color: var(--border-strong); }
    .kpi-val { font-size: 21px; font-weight: 800; letter-spacing: -0.02em; margin-bottom: 2px; }
    .kpi-lbl { font-size: 12px; color: var(--muted); line-height: 1.35; }

    /* Navigation tabs */
    .tabs { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }
    .tab-btn {
      background: var(--surface); color: var(--text-soft); border: 1px solid var(--border);
      padding: 9px 14px; border-radius: 10px; cursor: pointer; font-weight: 700; font-size: 13px;
      display: inline-flex; align-items: center; gap: 7px; transition: all 0.18s ease;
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
      padding: 18px; margin-bottom: 16px; box-shadow: var(--shadow);
    }
    .search-row { display: flex; gap: 10px; }
    @media (max-width: 680px) { .search-row { flex-direction: column; } }
    input.main-input {
      flex: 1; background: var(--code-bg); color: var(--text); border: 1.5px solid var(--border);
      border-radius: 10px; padding: 14px 16px; font-size: 15.5px; line-height: 1.5;
      transition: border-color 0.18s ease, box-shadow 0.18s ease;
    }
    input.main-input:focus {
      outline: none; border-color: var(--cyan);
      box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.18);
    }
    button.primary {
      background: linear-gradient(135deg, #ea580c, #2563eb);
      color: #fff; border: none; border-radius: 10px; padding: 12px 24px;
      font-weight: 800; font-size: 14.5px; cursor: pointer; white-space: nowrap;
      box-shadow: 0 6px 18px rgba(37, 99, 235, 0.3);
      transition: transform 0.15s ease, opacity 0.15s ease;
    }
    button.primary:hover { transform: translateY(-1px); opacity: 0.96; }

    .chip-group-row { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; margin-top: 11px; }
    .chip-group-label {
      font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em;
      color: var(--muted); margin-right: 4px; min-width: 155px;
    }
    .chip {
      background: var(--card); color: var(--text-soft); border: 1px solid var(--border);
      padding: 5px 11px; border-radius: 999px; font-size: 12px; font-weight: 600;
      cursor: pointer; transition: all 0.16s ease;
    }
    .chip:hover { border-color: var(--cyan); color: var(--text); transform: translateY(-1px); }
    .chip.trap { border-color: rgba(251, 191, 36, 0.42); }
    .chip.indic2indic { border-color: rgba(129, 140, 248, 0.48); }
    .chip.ood { border-color: rgba(248, 113, 113, 0.45); color: var(--red); }

    /* Animated 4-stage pipeline trace */
    .pipeline-bar {
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin-bottom: 16px;
    }
    @media (max-width: 860px) { .pipeline-bar { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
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
    .pipe-title { font-size: 13px; font-weight: 700; margin: 2px 0; }
    .pipe-metric { font-size: 11.5px; color: var(--cyan); font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }

    /* Split workspace: Results left + Visual Subgraph & Cosine Spectrum right */
    .split-grid {
      display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 16px; align-items: start;
    }
    .split-grid > div { min-width: 0; }
    @media (max-width: 1040px) { .split-grid { grid-template-columns: 1fr; } }

    .card {
      background: var(--card); border: 1px solid var(--border); border-radius: 14px;
      padding: 18px; margin-bottom: 14px; box-shadow: var(--shadow);
      animation: fadeSlideUp 0.32s cubic-bezier(0.22, 1, 0.36, 1) both;
    }
    @keyframes fadeSlideUp {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Side-by-side comparison diff banner */
    .diff-grid {
      display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 10px; margin-bottom: 14px;
    }
    @media (max-width: 680px) { .diff-grid { grid-template-columns: 1fr; } }
    .diff-box {
      min-width: 0; overflow-wrap: anywhere;
      border-radius: 11px; padding: 12px 14px; font-size: 12.8px; line-height: 1.5;
    }
    .diff-bad { background: rgba(248, 113, 113, 0.09); border: 1px solid rgba(248, 113, 113, 0.4); }
    .diff-good { background: rgba(34, 197, 94, 0.10); border: 1px solid rgba(34, 197, 94, 0.45); }

    .indic-prose { line-height: 1.78; font-size: 15px; color: var(--text-soft); margin: 8px 0 12px; }
    .hl {
      background: rgba(34, 197, 94, 0.20); border-bottom: 2px solid var(--green);
      padding: 2px 5px; border-radius: 4px; color: var(--text); font-weight: 600;
    }
    .docs { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 10px; }
    .doc-pill {
      background: var(--surface-solid); border: 1px solid var(--border);
      padding: 5px 10px; border-radius: 7px; font-size: 12px; color: var(--cyan); font-weight: 600;
    }
    .meta { font-size: 12px; color: var(--muted); }

    /* SVG Animations */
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
      animation: drawLine 0.75s 0.28s cubic-bezier(0.22, 1, 0.36, 1) forwards;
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

    table.audit-tbl { width: 100%; border-collapse: collapse; font-size: 12.5px; }
    table.audit-tbl th, table.audit-tbl td {
      text-align: left; padding: 9px 10px; border-bottom: 1px solid var(--border);
    }
    table.audit-tbl th { color: var(--muted); font-weight: 700; font-size: 11.5px; text-transform: uppercase; }
    code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 12px; overflow-wrap: anywhere; }
    pre {
      background: var(--code-bg); padding: 14px; border-radius: 10px; overflow-x: auto;
      font-size: 12.5px; border: 1px solid var(--border); color: var(--text-soft);
    }
    .hidden { display: none !important; }
  </style>
</head>
<body>
<div class="tricolor-bar"></div>
<header>
  <div class="header-inner">
    <div class="brand">
      <div class="brand-logo">ज</div>
      <div>
        <div class="brand-title">JanSetu-Graph <span style="font-weight:500; color:var(--muted);">जनसेतु</span></div>
        <div style="font-size:11.5px; color:var(--muted);">Cross-Lingual Civic Scheme, Amendment Lineage &amp; Grievance Graph for India</div>
      </div>
      <span class="badge b-saffron">param2-embedding · 2,048-d</span>
      <span class="badge b-cyan">Samyama Graph v1.18.0 (Rust HNSW + CSR)</span>
      <span class="badge b-indigo">Zero-LLM MCP Server (POST /mcp)</span>
      <span class="badge b-green"><span class="pulse-dot"></span> ZERO-LLM · ZERO-RERANKER</span>
    </div>
    <div style="display:flex; align-items:center; gap:10px;">
      <span id="hdrStats" class="meta">Connecting...</span>
      <button class="theme-btn" onclick="toggleTheme()" id="themeBtn">☀️ Light</button>
    </div>
  </div>
</header>

<div class="container">
  <div class="kpi-grid">
    <div class="kpi-card">
      <div class="kpi-val" style="color:var(--saffron);">22 + EN Languages</div>
      <div class="kpi-lbl">All 8th-Schedule Indian languages + Hinglish &amp; direct Indic→Indic (<code>Hindi → Tamil</code>, <code>Kannada → Marathi</code>)</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-val" style="color:var(--green);">100% Rescue</div>
      <div class="kpi-lbl"><code>:SUPERSEDED_BY</code> Cypher traversal intercepts expired 2018–20 circulars (<code>66.7%</code> flat vector → <code>100%</code>)</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-val" style="color:var(--cyan);">~0.20 ms HNSW</div>
      <div class="kpi-lbl">Pure-Rust in-memory HNSW + CSR property graph &amp; <code>algo.pageRank()</code> medoids (zero neural weights)</div>
    </div>
    <div class="kpi-card">
      <div class="kpi-val" style="color:var(--indigo);">0 LLM · 6 MCP Tools</div>
      <div class="kpi-lbl">Zero-LLM Bipartite <code>Param 2 → Samyama MCP</code> + federated <code>IPC→BNS</code> &amp; <code>CC-BY-4.0</code> Supreme Court KG</div>
    </div>
  </div>

  <div class="tabs">
    <button class="tab-btn active" id="tabBtn-search" onclick="switchTab('search', this)">🔍 1. Cross-Lingual Scheme &amp; Amendment Graph</button>
    <button class="tab-btn" id="tabBtn-mcp" onclick="switchTab('mcp', this)">⚡ 2. Zero-LLM Multilingual MCP Agent (Param 2 → Samyama MCP)</button>
    <button class="tab-btn" id="tabBtn-grievances" onclick="switchTab('grievances', this)">📡 3. Multilingual Grievance Crisis Radar &amp; Triage</button>
    <button class="tab-btn" id="tabBtn-audit" onclick="switchTab('audit', this)">🛡️ 4. Single-Model Compliance Audit</button>
  </div>

  <!-- ==================== TAB 1: SEARCH & AMENDMENT GRAPH ==================== -->
  <div id="tab-search">
    <div class="panel">
      <div class="search-row">
        <input id="qInput" class="main-input" type="text" placeholder="Ask in any of 22 Indian languages, Hinglish, or English (e.g. Hindi query -> Tamil / Marathi / Central circular)..." onkeydown="if(event.key==='Enter') runSearch()" />
        <button class="primary" onclick="runSearch()">Traverse Graph →</button>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">⚡ Supersession Traps:</span>
        <span class="chip trap" onclick="setQ('मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?')">Hindi · 73yr Ayushman SECC Trap</span>
        <span class="chip trap" onclick="setQ('उत्पन्न ७ लाख आहे, मुलीला कॅप राउंडमधून अभियांत्रिकी प्रवेशासाठी किती टक्के शिक्षण फी माफ आहे — ५०% की १००%?')">Marathi · Girls 100% Fee GR Trap</span>
        <span class="chip trap" onclick="setQ('पीएम किसान सन्मान निधीचा ₹२००० हप्ता थांबला आहे, कोणत्या तीन गोष्टी पोर्टलवर पूर्ण कराव्या लागतात?')">Marathi · PM-KISAN Stoppage Trap</span>
        <span class="chip trap" onclick="setQ('சாலையோர வியாபாரிகளுக்கு பிஎம் ஸ்வநிதி திட்டத்தில் முதல் கடன் கட்டிய பிறகு ₹20,000 மற்றும் ₹50,000 கடன் கிடைக்குமா?')">Tamil · SVANidhi ₹50k 3-Tranche</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🔄 Indic → Indic Orders:</span>
        <span class="chip indic2indic" onclick="setQ('तमिलनाडु में सरकारी स्कूल से ६वीं से १२वीं पढ़कर कॉलेज जाने वाली छात्राओं को हर महीने १००० रुपये की पुदुमई पेण छात्रवृत्ति कैसे मिलती है?')">Hindi Query → Tamil Govt Order (தமிழ்)</span>
        <span class="chip indic2indic" onclick="setQ('ಮಹಾರಾಷ್ಟ್ರದ ಮುಖ್ಯಮಂತ್ರಿ ಮಾಝಿ ಲಾಡಕಿ ಬಹೀಣ್ ಯೋಜನೆಯಲ್ಲಿ ಮಹಿಳೆಯರಿಗೆ ಪ್ರತಿ ತಿಂಗಳು 1500 ರೂಪಾಯಿ ಪಡೆಯಲು ವಯಸ್ಸು ಮತ್ತು ಆದಾಯ ಮಿತಿ ಎಷ್ಟು?')">Kannada Query → Marathi GR (मराठी)</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🌏 8th-Schedule Scripts:</span>
        <span class="chip" onclick="setQ('అకాల వర్షం వల్ల పంట నష్టపోతే ఫసల్ బీమా కోసం ఎన్ని గంటల్లో హెల్ప్‌లైన్‌కు సమాచారం ఇవ్వాలి?')">Telugu · Crop Loss 72h</span>
        <span class="chip" onclick="setQ('দর্জি ও কাঠমিস্ত্রি কারিগরদের জন্য পিএম বিশ্বকর্মা যোজনায় ১৫০০০ টাকা টুলকিট ও কম সুদে ঋণ কীভাবে পাওয়া যায়?')">Bengali · Vishwakarma</span>
        <span class="chip" onclick="setQ('କଚ୍ଚା ଘରେ ରହୁଥିବା ଗରିବ ପରିବାରକୁ ପ୍ରଧାନମନ୍ତ୍ରୀ ଆବାସ ଯোজনାରେ ପକ୍କା ଘର ତିଆରି ପାଇଁ କେତେ ଟଙ୍କା ସହାୟତା ମିଳେ?')">Odia · PMAY House</span>
        <span class="chip" onclick="setQ('میرے والد کی عمر 73 سال ہے، کیا آیوشمان بھارت کے تحت 70 سال سے زیادہ عمر کے بزرگوں کو 5 لاکھ روپے کا مفت علاج کارڈ ملے گا؟')">Urdu · اردو Ayushman</span>
        <span class="chip" onclick="setQ('सप्ततिः वर्षाधिकवयस्कानां ज्येष्ठनागरिकाणां कृते आयुष्मान् वयवन्दना योजनायां पञ्चलक्षरूप्यकाणां निःशुल्कचिकित्सा कथं प्राप्यते?')">Sanskrit · संस्कृतम्</span>
        <span class="chip" onclick="setQ('शेतकारांक ७.५ एचपी सौर कृषी पंप बसोवपाक पीएम कुसुम येवजणेंत कितले टक्के सरकारी अनुदान मेळटा?')">Konkani · कोंकणी Solar</span>
        <span class="chip" onclick="setQ('छोरीको उच्च शिक्षाको लागि हुलाक कार्यालयमा सुकन्या समृद्धि योजना खाता खोल्दा कति प्रतिशत ब्याज पाइन्छ?')">Nepali · नेपाली</span>
        <span class="chip" onclick="setQ('असंगठित खामानि मावग्रा मजदुरफोरनि थाखाय ई-श्रम कार्ड आरो नै लाख रांनि जाब्रबथाय बिमा बोरै मोनो?')">Bodo · बड़ो e-Shram</span>
        <span class="chip ood" onclick="setQ('हैदराबादी दम बिरयानी और पनीर बटर मसाला घर पर बनाने की सबसे आसान रेसिपी क्या है?')">🚫 Trick · Hindi Biryani</span>
        <span class="chip ood" onclick="setQ('Who won yesterday IPL T20 cricket match and scorecard?')">🚫 Trick · IPL Cricket</span>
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
        <div class="pipe-num">Stage 2 · Abstention Gate</div>
        <div class="pipe-title">2-Signal Cone &amp; Z-Gate</div>
        <div class="pipe-metric" id="pm2">Waiting...</div>
      </div>
      <div class="pipe-step" id="ps3">
        <div class="pipe-num">Stage 3 · Vector Index</div>
        <div class="pipe-title">Samyama Rust HNSW</div>
        <div class="pipe-metric" id="pm3">Waiting...</div>
      </div>
      <div class="pipe-step" id="ps4">
        <div class="pipe-num">Stage 4 · Cypher Lineage</div>
        <div class="pipe-title">:SUPERSEDED_BY Walk</div>
        <div class="pipe-metric" id="pm4">Waiting...</div>
      </div>
    </div>

    <div class="split-grid">
      <div id="searchResults"></div>
      <div id="visualSidebar"></div>
    </div>
  </div>

  <!-- ==================== TAB 2: ZERO-LLM SAMYAMA MCP AGENT ==================== -->
  <div id="tab-mcp" class="hidden">
    <div class="panel">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <div>
          <strong style="font-size:16px;">⚡ Zero-LLM Cross-Lingual Samyama MCP Router &amp; JSON-RPC 2.0 Executor</strong>
          <div class="meta">One <code>param2-embedding</code> (2,048-d) vector jointly selects the typed <code>Samyama Graph</code> MCP endpoint <b>and</b> binds its required graph parameter slot (<code>:Scheme</code>, <code>:McpScopeSlot</code>, <code>:Grievance</code>) in <b>&lt;1 ms</b> — zero LLM JSON function-calling!</div>
        </div>
        <button class="theme-btn" onclick="inspectMcpToolsList()">{ } Live POST /mcp (tools/list)</button>
      </div>

      <div class="search-row">
        <input id="mcpInput" class="main-input" type="text" placeholder="Type ANY intent in 22 Indian languages: eligibility, document checklist, amendment diff, state/sector scheme list, or complaint..." onkeydown="if(event.key==='Enter') runMcpDispatch()" />
        <button class="primary" onclick="runMcpDispatch()">Dispatch MCP Tool →</button>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">📄 Document Checklists:</span>
        <span class="chip" onclick="setMcp('पीएम किसान सन्मान निधी योजनेसाठी कोणती कागदपत्रे, सातबारा उतारा आणि केवायसी प्रमाणपत्रे आवश्यक आहेत?')">Marathi · PM-KISAN Docs</span>
        <span class="chip" onclick="setMcp('माझी लाडकी बहीण योजनेचा अर्ज करण्यासाठी कोणती कागदपत्रे आणि दाखले जमा करावे लागतात?')">Marathi · Ladki Bahin Docs</span>
        <span class="chip" onclick="setMcp('பிரதம மந்திரி ஆவாஸ் யோஜனா வீடு கட்டும் திட்டத்திற்கு விண்ணப்பிக்க என்னென்ன ஆவணங்கள் மற்றும் சான்றிதழ்கள் தேவை?')">Tamil · PMAY Housing Docs</span>
        <span class="chip" onclick="setMcp('सुकन्या समृद्धि योजना खाता डाकघर में खोलने के लिए कौन-कौन से ज़रूरी दस्तावेज़ और प्रमाणपत्र (documents checklist) लगते हैं?')">Hindi · Sukanya Docs</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">⚖️ Amendment Lineage:</span>
        <span class="chip trap" onclick="setMcp('आयुष्मान भारत योजना के पुराने २०१८ के SECC नियम और नए २०२४ के ७०+ वय वंदना संशोधित सर्कुलर में क्या बदलाव (amendment / supersede) हुआ है?')">Hindi · 2018→2024 Ayushman Diff</span>
        <span class="chip trap" onclick="setMcp('महाराष्ट्रातील मुलींच्या अभियांत्रिकी शिक्षण फी माफीच्या जुन्या २०१९ च्या ५०% शासन निर्णयात (GR) आणि नवीन २०२४ च्या १००% निर्णयात काय बदल झाला?')">Marathi · 50%→100% Girls GR Diff</span>
        <span class="chip trap" onclick="setMcp('What changed between the old 2020 PM SVANidhi circular and the new 2024 3-tranche ₹50,000 superseding guideline?')">English · SVANidhi ₹50k Diff</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🗂️ Sector/State Catalog:</span>
        <span class="chip indic2indic" onclick="setMcp('किसानों और खेती के लिए कौन-कौन सी सरकारी योजनाएं उपलब्ध हैं? सभी कृषि योजनाओं की पूरी सूची दिखाइए।')">Hindi · List Agriculture Schemes</span>
        <span class="chip indic2indic" onclick="setMcp('महाराष्ट्र राज्य शासनाच्या महिला व विद्यार्थिनींसाठी सर्व शासकीय योजनांची संपूर्ण यादी दाखवा.')">Marathi · List Maharashtra Schemes</span>
        <span class="chip indic2indic" onclick="setMcp('தமிழ்நாடு அரசு திட்டங்கள் மற்றும் அரசாணைகளின் முழு பட்டியலைக் காட்டுக.')">Tamil · List Tamil Nadu GOs</span>
        <span class="chip indic2indic" onclick="setMcp('ఆరోగ్య మరియు చౌక మందుల రంగానికి సంబంధించిన అన్ని ప్రభుత్వ పథకాల జాబితా చెప్పండి.')">Telugu · List Healthcare Schemes</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🏛️ IPC→BNS + SC Cases:</span>
        <span class="chip trap" onclick="setMcp('तेज़ रफ़्तार ट्रक ड्राइवर ने बाइक सवार को कुचल दिया और बिना पुलिस को बताए मौके से फरार हो गया (Hit-and-run) — पुरानी IPC 304A की जगह नई BNS धारा और सुप्रीम कोर्ट के फैसले बताइए।')">Hindi · Hit-and-Run (IPC 304A→BNS 106(2))</span>
        <span class="chip trap" onclick="setMcp('रस्त्यावरून चालताना सोनसाखळी मंगळसूत्र हिसकावून पळवून नेली (Chain snatching) — जुन्या IPC 379 ऐवजी नवीन भारतीय न्याय संहिता BNS कलम आणि सर्वोच्च न्यायालयाचे निवाडे दाखवा.')">Marathi · Snatching (IPC 379→BNS 304)</span>
        <span class="chip trap" onclick="setMcp('પાંચ કે વધુ લોકોના ટોળાએ ભેગા મળીને હત્યા કરી (મોબ લિંચિંગ / Mob lynching) — જૂની IPC 302 ને બદલે નવી BNS કલમ અને સુપ્રીમ કોર્ટના ચુકાદાઓ જણાવો.')">Gujarati · Mob Lynching (IPC 302→BNS 103(2))</span>
        <span class="chip trap" onclick="setMcp('दूसरे जिले के पुलिस थाने में ज़ीरो एफआईआर (Zero-FIR / e-FIR) दर्ज करने से मना कर रहे हैं — पुराने CrPC 154 की जगह नया BNSS नियम और सुप्रीम कोर्ट फैसला क्या है?')">Hindi · Zero-FIR (CrPC 154→BNSS 173)</span>
      </div>

      <div class="chip-group-row">
        <span class="chip-group-label">🔀 Rule / Triage / Traps:</span>
        <span class="chip" onclick="setMcp('ಮಹಾರಾಷ್ಟ್ರದ ಮುಖ್ಯಮಂತ್ರಿ ಮಾಝಿ ಲಾಡಕಿ ಬಹೀಣ್ ಯೋಜನೆಯಲ್ಲಿ ಮಹಿಳೆಯರಿಗೆ ಪ್ರತಿ ತಿಂಗಳು 1500 ರೂಪಾಯಿ ಪಡೆಯಲು ವಯಸ್ಸು ಮತ್ತು ಆದಾಯ ಮಿತಿ ಎಷ್ಟು?')">Kannada→Marathi · Active Rule</span>
        <span class="chip" onclick="setMcp('ਸਾਡੇ ਪਿੰਡ ਖੇਤੀ ਵਾਲਾ ਬਿਜਲੀ ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੜ ਗਿਆ ਹੈ, ਪਾਣੀ ਦੀ ਮੋਟਰ ਬੰਦ ਹੈ ਤੇ ਫਸਲ ਸੁੱਕ ਰਹੀ ਹੈ।')">Punjabi · Grievance Triage</span>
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

  <!-- ==================== TAB 2: GRIEVANCE CRISIS RADAR & LIVE TRIAGE ==================== -->
  <div id="tab-grievances" class="hidden">
    <div class="panel">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <div>
          <strong style="font-size:16px;">➕ Live Vernacular Citizen Grievance Triage &amp; Duplicate Detector</strong>
          <div class="meta">Type or pick a complaint in any Indian language — <code>param2-embedding</code> + <code>Samyama Graph</code> detects cross-lingual duplicates and routes to the active SLA circular with 0 LLM calls.</div>
        </div>
        <span class="badge b-indigo">Real-Time Ephemeral Triage</span>
      </div>
      <div class="search-row">
        <input id="gInput" class="main-input" type="text" placeholder="Enter a citizen grievance in Punjabi, Urdu, Tamil, Odia, Marathi, Hindi, Bengali, Hinglish..." onkeydown="if(event.key==='Enter') runGrievanceTriage()" />
        <button class="primary" onclick="runGrievanceTriage()">Triage &amp; Route →</button>
      </div>
      <div class="chip-group-row">
        <span class="chip-group-label">🧪 Test Live Triage:</span>
        <span class="chip" onclick="setG('ਸਾਡੇ ਪਿੰਡ ਖੇਤੀ ਵਾਲਾ ਬਿਜਲੀ ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੜ ਗਿਆ ਹੈ, ਪਾਣੀ ਦੀ ਮੋਟਰ ਬੰਦ ਹੈ ਤੇ ਫਸਲ ਸੁੱਕ ਰਹੀ ਹੈ।', 'pa')">Punjabi · Burnt Agri Transformer</span>
        <span class="chip" onclick="setG('راشن دکاندار میری بوڑھی والدہ کے انگوٹھے کا نشان مشین پر نہ آنے کی وجہ سے اناج دینے سے انکار کر رہا ہے۔', 'ur')">Urdu · Senior Ration Biometric Denial</span>
        <span class="chip" onclick="setG('குடிநீர் குழாயில் கழிவுநீர் கலந்து துர்நாற்றம் வருகிறது, உடனடி நடவடிக்கை தேவை.', 'ta')">Tamil · Sewage in Drinking Water</span>
        <span class="chip" onclick="setG('WhatsApp par bijli bill cut ka fake APK bhej kar mere UPI se 32,000 rupaye uda liye, turant freeze karo!', 'hinglish')">Hinglish · Fake APK UPI Fraud</span>
        <span class="chip ood" onclick="setG('Zomato pizza delivery boy forgot oregano packet and cold drink!', 'en')">🚫 Non-Civic Spam Probe</span>
      </div>
      <div id="triageOutput" style="margin-top:14px;"></div>
    </div>

    <div class="card" id="constellationCard">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
        <div>
          <strong style="font-size:15.5px;">🌌 Cross-Lingual Crisis Constellation (<code>:SIMILAR_ISSUE</code> Mutual-kNN + <code>CALL algo.pageRank()</code> Medoids)</strong>
          <div class="meta" id="grievanceSummaryMeta">Loading 36 multilingual tickets across 12+ languages...</div>
        </div>
        <span class="badge b-cyan">Click any cluster hub to jump</span>
      </div>
      <div class="svg-wrap" id="constellationSvgBox"></div>
    </div>

    <div id="grievanceResults"></div>
  </div>

  <!-- ==================== TAB 3: MODEL-CALL COMPLIANCE AUDIT ==================== -->
  <div id="tab-audit" class="hidden">
    <div class="kpi-grid" id="auditKpis"></div>
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
        <div>
          <h3 style="margin:0;">BharatGen Embeddathon Single-Model Audit Ledger</h3>
          <div class="meta">Live runtime verification from <code>logs/model_call_audit.jsonl</code> &amp; <code>Samyama Graph v1.18.0</code> storage engine.</div>
        </div>
        <button class="theme-btn" onclick="document.getElementById('rawAuditBox').classList.toggle('hidden')">{ } Toggle Raw JSON</button>
      </div>
      <div id="auditTableWrap"></div>
      <pre id="rawAuditBox" class="hidden" style="margin-top:12px;">Loading...</pre>
    </div>
  </div>
</div>

<script>
function escHtml(s) {
  return String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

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
  document.getElementById('pm1').textContent = `2,048-d · wall ${d.wall_ms ?? '—'} ms`;
  document.getElementById('ps1').classList.add('done');

  if (d.abstained) {
    document.getElementById('pm2').textContent = `ABSTAINED (cos=${dg.top1_cosine}, Z=${dg.peak_z_score})`;
    document.getElementById('ps2').classList.add('stop');
    document.getElementById('pm3').textContent = `${d.samyama_hnsw_ms} ms (8-NN probed)`;
    document.getElementById('ps3').classList.add('done');
    document.getElementById('pm4').textContent = `Skipped — Out-of-Domain`;
  } else {
    document.getElementById('pm2').textContent = `PASS (cos=${dg.top1_cosine}, Z=${dg.peak_z_score})`;
    document.getElementById('ps2').classList.add('done');
    document.getElementById('pm3').textContent = `${d.samyama_hnsw_ms} ms (2,048-d HNSW)`;
    document.getElementById('ps3').classList.add('done');
    if (d.supersession_rescued_top1) {
      document.getElementById('pm4').textContent = `⚡ RESCUED (${d.samyama_cypher_ms} ms)`;
      document.getElementById('ps4').classList.add('warn');
    } else {
      document.getElementById('pm4').textContent = `ACTIVE VERIFIED (${d.samyama_cypher_ms} ms)`;
      document.getElementById('ps4').classList.add('done');
    }
  }
}

function renderCosineGauge(d) {
  const spec = d.cosine_spectrum || [];
  const dg = d.abstention_diagnostics || {};
  const minCut = dg.min_score_threshold || 0.77;
  // Map [0.60, 1.00] -> [0%, 100%]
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
        <strong style="font-size:14px;">📐 2,048-d Anisotropic Cosine &amp; Z-Score Gate</strong>
        <span class="badge ${d.abstained ? 'b-red' : 'b-green'}">Z = ${dg.peak_z_score ?? '—'}</span>
      </div>
      <div class="meta" style="margin-top:4px;">In <code>param2-embedding</code> 2,048-d space, unrelated queries cluster around <code>0.65–0.73</code>. Our 2-signal gate cleanly separates noise from verified civic matches (<code>≥ ${minCut}</code>).</div>
      <div class="cone-track">
        <div class="cone-noise" style="width:${cutPct.toFixed(1)}%;"></div>
        <div class="cone-valid" style="left:${cutPct.toFixed(1)}%;"></div>
        ${dots}
      </div>
      <div style="display:flex; justify-content:space-between; font-size:11px; color:var(--muted); font-family:monospace;">
        <span>0.60 (Anisotropic Noise Cone)</span>
        <span style="color:var(--amber);">Threshold ${minCut}</span>
        <span style="color:var(--green);">1.00 (Exact)</span>
      </div>
    </div>`;
}

function renderSubgraphSvg(d) {
  if (d.abstained) {
    const fakeId = escHtml(d.flat_vector_top1_would_have_returned || 'Forced Top-1');
    const dg = d.abstention_diagnostics || {};
    return `
      <div class="card">
        <strong style="font-size:14px;">🕸️ Deterministic Abstention Subgraph</strong>
        <div class="meta" style="margin:4px 0 10px;">Blocked false nearest-neighbor match before reaching citizen UI.</div>
        <div class="svg-wrap">
          <svg viewBox="0 0 460 190" width="100%" height="190">
            <line x1="88" y1="95" x2="225" y2="95" stroke="#f87171" stroke-width="2.5" class="edge-anim" />
            <line x1="255" y1="95" x2="365" y2="95" stroke="#64748b" stroke-width="2" stroke-dasharray="5,5" />
            <circle cx="62" cy="95" r="28" fill="rgba(56,189,248,0.16)" stroke="#38bdf8" stroke-width="2" />
            <text x="62" y="92" text-anchor="middle" fill="#f8fafc" font-size="10.5" font-weight="700">Citizen</text>
            <text x="62" y="106" text-anchor="middle" fill="#94a3b8" font-size="9.5">Query</text>

            <rect x="195" y="63" width="90" height="64" rx="10" fill="rgba(248,113,113,0.18)" stroke="#f87171" stroke-width="2" />
            <text x="240" y="88" text-anchor="middle" fill="#f87171" font-size="11" font-weight="800">🛡️ GATE STOP</text>
            <text x="240" y="104" text-anchor="middle" fill="#fca5a5" font-size="9.5">cos=${dg.top1_cosine}</text>
            <text x="240" y="117" text-anchor="middle" fill="#fca5a5" font-size="9">Z=${dg.peak_z_score} &lt; 1.35</text>

            <rect x="330" y="67" width="118" height="56" rx="9" fill="rgba(100,116,139,0.14)" stroke="#64748b" stroke-dasharray="4,3" />
            <text x="389" y="91" text-anchor="middle" fill="#94a3b8" font-size="9.5" font-weight="700">Blocked False Hit</text>
            <text x="389" y="107" text-anchor="middle" fill="#64748b" font-size="8.5">${fakeId.slice(0,18)}</text>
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
      return `
        <line x1="330" y1="105" x2="358" y2="${y}" stroke="#38bdf8" stroke-width="1.8" class="edge-anim-delay" />
        <rect x="358" y="${y - 16}" width="100" height="32" rx="6" fill="rgba(56,189,248,0.12)" stroke="#38bdf8" stroke-width="1.2" />
        <text x="408" y="${y + 4}" text-anchor="middle" fill="#e2e8f0" font-size="8.6" font-weight="600">📄 ${escHtml(doc.slice(0, 14))}</text>`;
    }).join('');

    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <strong style="font-size:14px;">🕸️ Live Samyama <code>:SUPERSEDED_BY</code> Graph Walk</strong>
          <span class="badge b-amber">⚡ Amendment Rescued</span>
        </div>
        <div class="meta" style="margin:4px 0 10px;">Intercepted expired ${sl.outdated_year} node &amp; traversed to active ${sl.active_year} resolution in <b>${d.samyama_cypher_ms} ms</b>.</div>
        <div class="svg-wrap">
          <svg viewBox="0 0 464 215" width="100%" height="215">
            <defs>
              <marker id="arrowGreen" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
                <path d="M0,0 L8,4 L0,8 Z" fill="#22c55e" />
              </marker>
            </defs>
            <line x1="68" y1="105" x2="114" y2="52" stroke="#fbbf24" stroke-width="2" stroke-dasharray="5,4" class="edge-anim" />
            <path d="M 176 70 Q 198 105 224 105" fill="none" stroke="#22c55e" stroke-width="2.8" marker-end="url(#arrowGreen)" class="edge-anim-delay" />

            <circle cx="42" cy="105" r="26" fill="rgba(251,146,60,0.18)" stroke="#fb923c" stroke-width="2" />
            <text x="42" y="102" text-anchor="middle" fill="#f8fafc" font-size="9.5" font-weight="700">Param 2</text>
            <text x="42" y="114" text-anchor="middle" fill="#fdba74" font-size="8.5">Query</text>

            <rect x="104" y="18" width="128" height="52" rx="8" fill="rgba(251,191,36,0.13)" stroke="#fbbf24" stroke-width="1.8" stroke-dasharray="4,3" />
            <text x="168" y="37" text-anchor="middle" fill="#fbbf24" font-size="9.5" font-weight="800">⚠️ ${sl.outdated_year} SUPERSEDED</text>
            <text x="168" y="53" text-anchor="middle" fill="#cbd5e1" font-size="8.5">${escHtml(sl.intercepted_outdated_clause.slice(0,19))}</text>

            <text x="142" y="102" text-anchor="middle" fill="#22c55e" font-size="8.8" font-weight="800">:SUPERSEDED_BY</text>

            <rect x="226" y="76" width="104" height="58" rx="10" fill="rgba(34,197,94,0.18)" stroke="#22c55e" stroke-width="2.4" />
            <text x="278" y="98" text-anchor="middle" fill="#22c55e" font-size="10" font-weight="800">✅ ${sl.active_year} ACTIVE</text>
            <text x="278" y="114" text-anchor="middle" fill="#f8fafc" font-size="8.0">${escHtml(top.clause_id.slice(0,18))}</text>

            ${docNodes}
          </svg>
        </div>
      </div>`;
  }

  const docNodes = docs.map((doc, i) => {
    const y = 48 + i * 56;
    return `
      <line x1="274" y1="105" x2="334" y2="${y}" stroke="#38bdf8" stroke-width="1.8" class="edge-anim-delay" />
      <rect x="334" y="${y - 16}" width="120" height="32" rx="6" fill="rgba(56,189,248,0.12)" stroke="#38bdf8" stroke-width="1.2" />
      <text x="394" y="${y + 4}" text-anchor="middle" fill="#e2e8f0" font-size="8.8" font-weight="600">📄 ${escHtml(doc.slice(0, 17))}</text>`;
  }).join('');

  return `
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <strong style="font-size:14px;">🕸️ Verified Samyama Civic Knowledge Subgraph</strong>
        <span class="badge b-green">cos = ${top.semantic_score}</span>
      </div>
      <div class="meta" style="margin:4px 0 10px;">Direct cross-lingual HNSW + multi-hop document provenance in <b>${d.samyama_hnsw_ms} ms</b>.</div>
      <div class="svg-wrap">
        <svg viewBox="0 0 464 210" width="100%" height="210">
          <line x1="80" y1="105" x2="158" y2="105" stroke="#22c55e" stroke-width="2.6" class="edge-anim" />
          <circle cx="50" cy="105" r="28" fill="rgba(251,146,60,0.18)" stroke="#fb923c" stroke-width="2" />
          <text x="50" y="102" text-anchor="middle" fill="#f8fafc" font-size="9.5" font-weight="700">Param 2</text>
          <text x="50" y="115" text-anchor="middle" fill="#fdba74" font-size="8.5">2,048-d</text>

          <rect x="158" y="73" width="116" height="64" rx="10" fill="rgba(34,197,94,0.16)" stroke="#22c55e" stroke-width="2.2" />
          <text x="216" y="96" text-anchor="middle" fill="#22c55e" font-size="10" font-weight="800">✅ ACTIVE (${top.year})</text>
          <text x="216" y="112" text-anchor="middle" fill="#f8fafc" font-size="8.5">${escHtml(top.clause_id.slice(0,18))}</text>
          <text x="216" y="126" text-anchor="middle" fill="#94a3b8" font-size="8">${escHtml(top.domain.slice(0,18))}</text>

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
  box.innerHTML = '<div class="card">Embedding via <code>param2-embedding</code> (2,048-d) &amp; traversing <code>Samyama Graph</code>...</div>';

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
          <strong style="color:var(--red);">❌ Standard Flat Vector Search (Hallucinated Match)</strong>
          <div style="margin-top:4px;">Would have forced top-1 cosine match <code>${escHtml(d.flat_vector_top1_would_have_returned)}</code> (<b>${escHtml(fd.scheme_name || '')}</b>, cos=<b>${dg.top1_cosine}</b>) on an unrelated query!</div>
        </div>
        <div class="diff-box diff-good">
          <strong style="color:var(--green);">✅ Param 2 + Samyama 2-Signal Gate</strong>
          <div style="margin-top:4px;">Cleanly abstained! Top-1 cosine (<b>${dg.top1_cosine}</b>) sits inside the 2,048-d background cone (Tail μ=<b>${dg.tail_mean}</b>, Peak Z=<b>${dg.peak_z_score}</b>).</div>
        </div>
      </div>
      <div class="card" style="border-color:rgba(248,113,113,0.5);">
        <span class="badge b-red">🛡️ NO GOOD ANSWER IN CIVIC CORPUS</span>
        <h3 style="margin:10px 0 6px;">Deterministic Out-of-Domain Abstention</h3>
        <p class="indic-prose" style="margin:0;">This query falls outside Indian government schemes, state resolutions, and banking/civic circulars. In compliance with the zero-LLM rule, JanSetu-Graph refuses to fabricate or force a misleading top-1 result.</p>
      </div>`;
    return;
  }

  let html = '';
  if (d.mcp_binding && d.mcp_binding.arguments?.scheme_id) {
    html += `
      <div class="card" style="padding:11px 15px; margin-bottom:12px; border-color:rgba(129,140,248,0.45); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
        <div style="font-size:12.8px;">
          <span class="badge b-indigo">⚡ Samyama MCP Endpoint</span>
          <code style="margin-left:6px; color:var(--cyan);">${escHtml(d.mcp_binding.tool)}(${escHtml(JSON.stringify(d.mcp_binding.arguments))})</code>
          <span class="meta" style="margin-left:6px;">· 0 LLM tokens</span>
        </div>
        <button class="theme-btn" style="font-size:11.8px; padding:4px 10px;" onclick='jumpToMcpWithQuery(${JSON.stringify(q)})'>Inspect in Zero-LLM MCP Router →</button>
      </div>`;
  }
  if (d.supersession_rescued_top1 && d.results[0]?.superseded_lineage) {
    const sl = d.results[0].superseded_lineage;
    html += `
      <div class="diff-grid">
        <div class="diff-box diff-bad">
          <strong style="color:var(--red);">❌ Standard Flat Vector Top-1 (Outdated Rule!)</strong>
          <div style="margin-top:4px;">Ranked expired <b>${sl.outdated_year}</b> circular <code>${escHtml(sl.intercepted_outdated_clause)}</code> #1 — giving the citizen obsolete eligibility rules!</div>
        </div>
        <div class="diff-box diff-good">
          <strong style="color:var(--green);">✅ Samyama <code>:SUPERSEDED_BY</code> Amendment Rescue</strong>
          <div style="margin-top:4px;">Walked <code>(:CivicClause)-[:SUPERSEDED_BY*1..3]->(:CivicClause {status:'ACTIVE'})</code> in <b>${d.samyama_cypher_ms} ms</b> to promote the active <b>${sl.active_year}</b> rule!</div>
        </div>
      </div>`;
  }

  for (let i = 0; i < d.results.length; i++) {
    const item = d.results[i];
    let rescueBadge = '';
    if (item.supersession_guard_triggered && item.superseded_lineage) {
      const sl = item.superseded_lineage;
      rescueBadge = `<div style="background:rgba(251,191,36,0.12); border:1px solid rgba(251,191,36,0.45); color:var(--amber); padding:9px 12px; border-radius:9px; font-size:12.8px; margin-bottom:10px;">⚡ <b>Supersession Lineage Guard:</b> Intercepted outdated ${sl.outdated_year} circular (<code>${escHtml(sl.intercepted_outdated_clause)}</code>) → promoted active <b>${sl.active_year}</b> resolution (<code>${escHtml(sl.promoted_to_active_clause)}</code>).</div>`;
    }
    const docs = (item.required_docs || []).map(x => `<span class="doc-pill">📄 ${escHtml(x)}</span>`).join('');
    html += `
      <div class="card" style="animation-delay:${i * 0.07}s;">
        ${rescueBadge}
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:6px;">
          <div class="meta"><b>${escHtml(item.scheme_name)}</b> · ${escHtml(item.authority)}</div>
          <div style="display:flex; gap:6px; align-items:center;">
            <span class="badge b-indigo">Doc Lang: ${escHtml(item.language || 'multilingual')}</span>
            <span class="badge b-green">${item.year} ACTIVE</span>
            <span class="badge b-cyan">cos ${item.semantic_score}</span>
          </div>
        </div>
        <h3 style="margin:4px 0 8px; font-size:17px; line-height:1.45;">${escHtml(item.title)}</h3>
        <p class="indic-prose">${highlightText(item.text, item.highlight_span)}</p>
        <div class="meta" style="font-weight:700; margin-top:8px;">Required Citizen Documents (<code>:REQUIRES_DOCUMENT</code>):</div>
        <div class="docs">${docs}</div>
      </div>`;
  }
  box.innerHTML = html;
}

function renderConstellationSvg(clusters) {
  const palette = ['#fb923c', '#38bdf8', '#22c55e', '#a78bfa', '#fbbf24', '#f472b6'];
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
      svg += `<line x1="${cx}" y1="${cy}" x2="${rx.toFixed(1)}" y2="${ry.toFixed(1)}" stroke="${color}" stroke-opacity="0.38" stroke-width="1.5" class="edge-anim" />`;
      svg += `<circle cx="${rx.toFixed(1)}" cy="${ry.toFixed(1)}" r="12" fill="rgba(15,23,42,0.9)" stroke="${color}" stroke-width="1.6"><title>${escHtml(m.lang)}: ${escHtml(m.text)}</title></circle>`;
      svg += `<text x="${rx.toFixed(1)}" y="${(ry + 3.5).toFixed(1)}" text-anchor="middle" fill="#e2e8f0" font-size="8.5" font-weight="700">${escHtml(m.lang)}</text>`;
    });

    svg += `<g style="cursor:pointer;" onclick="document.getElementById('cluster-card-${c.cluster_rank}')?.scrollIntoView({behavior:'smooth'})">`;
    svg += `<circle cx="${cx}" cy="${cy}" r="23" fill="${color}" fill-opacity="0.22" stroke="${color}" stroke-width="2.4" />`;
    svg += `<text x="${cx}" y="${cy - 2}" text-anchor="middle" fill="#fff" font-size="10" font-weight="800">#${c.cluster_rank}</text>`;
    svg += `<text x="${cx}" y="${cy + 10}" text-anchor="middle" fill="${color}" font-size="8.2" font-weight="700">${c.language_count} langs</text>`;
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
    `Grouped <b>${d.total_grievances}</b> vernacular complaints into <b>${d.discovered_clusters}</b> cross-lingual crisis clusters in <b>${d.elapsed_ms} ms</b> via <code>Param 2 Embedding</code> + <code>Samyama Graph</code> PageRank medoids (0 LLM calls).`;
  document.getElementById('constellationSvgBox').innerHTML = renderConstellationSvg(d.clusters || []);

  let html = '';
  for (const c of d.clusters) {
    const pol = c.linked_policy_clause
      ? `<div style="margin-top:8px; padding:8px 12px; border-radius:8px; background:rgba(34,197,94,0.1); border:1px solid rgba(34,197,94,0.35); font-size:12.5px;">🏛️ <b>Auto-Linked Government SLA Protocol:</b> ${escHtml(c.linked_policy_clause.scheme_name)} — ${escHtml(c.linked_policy_clause.title)} (<code>${escHtml(c.linked_policy_clause.clause_id)}</code>, cos=${c.linked_policy_clause.match_cosine})</div>`
      : '';
    const rows = c.members.map(m =>
      `<li style="margin-bottom:7px;"><span class="badge b-cyan" style="min-width:48px; justify-content:center;">${escHtml(m.lang)}</span> <b>${escHtml(m.district)}</b> <span class="meta">(<code>${escHtml(m.gid)}</code> · PR=${m.pagerank})</span>: <span class="indic-prose" style="font-size:14px;">${escHtml(m.text)}</span></li>`
    ).join('');
    html += `
      <div class="card" id="cluster-card-${c.cluster_rank}">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
          <div class="meta"><b>Crisis Cluster #${c.cluster_rank}</b> · Medoid <code>${escHtml(c.medoid_headline_gid)}</code></div>
          <div style="display:flex; gap:6px;">
            <span class="badge b-saffron">${c.size} Citizen Reports</span>
            <span class="badge b-indigo">${c.language_count} Languages (${escHtml(c.languages_bridged.join(', '))})</span>
          </div>
        </div>
        <h3 style="margin:8px 0 4px; font-size:16.5px; line-height:1.5;">📌 Extractive PageRank Medoid (${escHtml(c.medoid_headline_lang)}): ${escHtml(c.medoid_headline_text)}</h3>
        ${pol}
        <ul style="margin:12px 0 0; padding-left:18px; list-style:none;">${rows}</ul>
      </div>`;
  }
  box.innerHTML = html;
}

async function runGrievanceTriage() {
  const inp = document.getElementById('gInput');
  const txt = inp.value.trim();
  if (!txt) return;
  const out = document.getElementById('triageOutput');
  out.innerHTML = '<div class="card">Embedding complaint via <code>param2-embedding</code> &amp; matching cross-lingual crisis clusters...</div>';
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
        <span class="badge b-red">🛡️ NON-CIVIC / OUT-OF-SCOPE REJECTED</span>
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
    ? `<div style="margin-top:10px; padding:10px 12px; border-radius:9px; background:rgba(34,197,94,0.11); border:1px solid rgba(34,197,94,0.4); font-size:13px;">🏛️ <b>Auto-Routed Department:</b> ${escHtml(pol.authority)}<br/>📜 <b>Active Action Protocol:</b> ${escHtml(pol.scheme_name)} — ${escHtml(pol.title)} (<code>${escHtml(pol.clause_id)}</code>)</div>`
    : '';

  out.innerHTML = `
    <div class="card" style="border-color:var(--green); margin-bottom:0;">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
        <span class="badge ${d.is_duplicate_crisis ? 'b-amber' : 'b-green'}">⚡ ${escHtml(d.verdict)}</span>
        <span class="meta">Samyama HNSW: <b>${d.samyama_hnsw_ms} ms</b> · Total: <b>${d.wall_ms} ms</b></span>
      </div>
      ${d.matched_cluster_medoid ? `<div style="margin-top:8px; font-weight:700;">Canonical Medoid (${escHtml(d.matched_cluster_medoid_lang)}): ${escHtml(d.matched_cluster_medoid)}</div>` : ''}
      ${polHtml}
      <div class="meta" style="margin-top:10px; font-weight:700;">Cross-Lingual Duplicate Tickets Matched in Samyama HNSW:</div>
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
    <div class="kpi-card"><div class="kpi-val" style="color:var(--saffron);">${escHtml(ma.configured_model || 'param2-embedding')}</div><div class="kpi-lbl">Sole AI Model Observed (${ma.network_texts_embedded || 0} texts · ${ma.cache_hits || 0} cache hits)</div></div>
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
          <strong style="font-size:14px;">🕸️ Bipartite Tool × Entity Open-Set Gate</strong>
          <span class="badge b-red">NO_MATCHING_TOOL</span>
        </div>
        <div class="meta" style="margin:4px 0 10px;">Blocked false verb-frame match (<code>${escHtml((nf.tool_name || '').split('.').pop())}</code>) because no typed Samyama entity slot passed grounding.</div>
        <div class="svg-wrap">
          <svg viewBox="0 0 464 200" width="100%" height="195">
            <line x1="84" y1="100" x2="195" y2="55" stroke="#fbbf24" stroke-width="2" stroke-dasharray="4,4" class="edge-anim" />
            <line x1="84" y1="100" x2="195" y2="145" stroke="#f87171" stroke-width="2.4" class="edge-anim" />
            <circle cx="52" cy="100" r="30" fill="rgba(251,146,60,0.16)" stroke="#fb923c" stroke-width="2" />
            <text x="52" y="97" text-anchor="middle" fill="#f8fafc" font-size="9.5" font-weight="700">Param 2</text>
            <text x="52" y="110" text-anchor="middle" fill="#fdba74" font-size="8.5">1 Vector</text>

            <rect x="195" y="26" width="142" height="54" rx="8" fill="rgba(251,191,36,0.12)" stroke="#fbbf24" stroke-dasharray="4,3" />
            <text x="266" y="47" text-anchor="middle" fill="#fbbf24" font-size="9.5" font-weight="700">Verb Intent Match Only</text>
            <text x="266" y="63" text-anchor="middle" fill="#cbd5e1" font-size="8.3">cos=${nf.intent_cosine ?? '—'} (Unbound!)</text>

            <rect x="195" y="118" width="142" height="56" rx="8" fill="rgba(248,113,113,0.16)" stroke="#f87171" stroke-width="2" />
            <text x="266" y="140" text-anchor="middle" fill="#f87171" font-size="10" font-weight="800">🛡️ SLOT GATE STOP</text>
            <text x="266" y="156" text-anchor="middle" fill="#fca5a5" font-size="8.5">Entity cos=${nf.invalid_slot_cosine ?? '—'} &lt; 0.77</text>

            <rect x="362" y="74" width="90" height="52" rx="8" fill="rgba(100,116,139,0.14)" stroke="#64748b" stroke-dasharray="4,3" />
            <text x="407" y="97" text-anchor="middle" fill="#94a3b8" font-size="9.2" font-weight="700">0 MCP Calls</text>
            <text x="407" y="112" text-anchor="middle" fill="#64748b" font-size="8.2">Safe Abstain</text>
          </svg>
        </div>
      </div>`;
  }

  const shortTool = (d.selected_tool || '').split('.').pop();
  const argEntries = Object.entries(d.bound_arguments || {});
  const argLabel = argEntries.length ? `${argEntries[0][0]}=${String(argEntries[0][1]).slice(0, 18)}` : d.slot_type;
  return `
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <strong style="font-size:14px;">🕸️ Zero-LLM Bipartite MCP Dispatch Graph</strong>
        <span class="badge b-green">${d.samyama_hnsw_ms} ms HNSW</span>
      </div>
      <div class="meta" style="margin:4px 0 10px;">Single 2,048-d <code>Param 2</code> vector jointly bound <code>:McpTool</code> + <code>:${escHtml(d.slot_type)}</code> &amp; ran Cypher in <b>${d.samyama_cypher_ms} ms</b>.</div>
      <div class="svg-wrap">
        <svg viewBox="0 0 468 210" width="100%" height="205">
          <line x1="80" y1="105" x2="156" y2="54" stroke="#818cf8" stroke-width="2.4" class="edge-anim" />
          <line x1="80" y1="105" x2="156" y2="156" stroke="#38bdf8" stroke-width="2.4" class="edge-anim" />
          <line x1="312" y1="54" x2="354" y2="105" stroke="#22c55e" stroke-width="2.4" class="edge-anim-delay" />
          <line x1="312" y1="156" x2="354" y2="105" stroke="#22c55e" stroke-width="2.4" class="edge-anim-delay" />

          <circle cx="48" cy="105" r="30" fill="rgba(251,146,60,0.18)" stroke="#fb923c" stroke-width="2.2" />
          <text x="48" y="101" text-anchor="middle" fill="#f8fafc" font-size="9.5" font-weight="800">Param 2</text>
          <text x="48" y="114" text-anchor="middle" fill="#fdba74" font-size="8.3">2,048-d</text>

          <rect x="156" y="24" width="156" height="58" rx="9" fill="rgba(129,140,248,0.16)" stroke="#818cf8" stroke-width="2" />
          <text x="234" y="45" text-anchor="middle" fill="#a5b4fc" font-size="9.2" font-weight="800">⚡ :McpTool Selected</text>
          <text x="234" y="60" text-anchor="middle" fill="#f8fafc" font-size="8.4" font-weight="700">${escHtml(shortTool.slice(0, 23))}</text>
          <text x="234" y="73" text-anchor="middle" fill="#cbd5e1" font-size="8">intent cos = ${d.intent_cosine}</text>

          <rect x="156" y="126" width="156" height="58" rx="9" fill="rgba(56,189,248,0.15)" stroke="#38bdf8" stroke-width="2" />
          <text x="234" y="147" text-anchor="middle" fill="#38bdf8" font-size="9.2" font-weight="800">🎯 :${escHtml(d.slot_type)} Slot Bound</text>
          <text x="234" y="162" text-anchor="middle" fill="#f8fafc" font-size="8.3" font-weight="700">${escHtml(argLabel)}</text>
          <text x="234" y="175" text-anchor="middle" fill="#cbd5e1" font-size="8">entity cos = ${d.entity_slot_cosine}</text>

          <rect x="354" y="75" width="104" height="60" rx="10" fill="rgba(34,197,94,0.18)" stroke="#22c55e" stroke-width="2.4" />
          <text x="406" y="98" text-anchor="middle" fill="#22c55e" font-size="9.8" font-weight="800">✅ JSON-RPC</text>
          <text x="406" y="112" text-anchor="middle" fill="#f8fafc" font-size="8.5">Cypher ${d.samyama_cypher_ms} ms</text>
          <text x="406" y="125" text-anchor="middle" fill="#86efac" font-size="8">0 LLM Tokens</text>
        </svg>
      </div>
    </div>`;
}

function renderMcpRankingCard(d) {
  const rows = (d.tool_ranking || []).map((r, idx) => {
    const shortName = r.tool_name.replace('samyama.civic.', '');
    const badge = (!d.abstained && idx === 0)
      ? '<span class="badge b-green">DISPATCHED</span>'
      : (r.slot_grounded ? '<span class="badge b-cyan">Grounded</span>' : '<span class="badge b-red">Slot Unbound</span>');
    return `
      <tr>
        <td><code>${escHtml(shortName)}</code></td>
        <td>${r.intent_cosine}</td>
        <td>${r.entity_slot_cosine}</td>
        <td><b>${r.joint_bipartite_score}</b></td>
        <td>${badge}</td>
      </tr>`;
  }).join('');
  return `
    <div class="card">
      <strong style="font-size:14px;">📊 6-Endpoint Bipartite Scoring Matrix</strong>
      <div class="meta" style="margin:4px 0 8px;">Joint score combines <code>:McpToolExemplar</code> intent cosine with schema-constrained entity/scope/statute HNSW grounding.</div>
      <table class="audit-tbl">
        <thead><tr><th>MCP Endpoint</th><th>Intent</th><th>Slot</th><th>Joint</th><th>Gate</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>`;
}

function renderMcpStructuredResult(d) {
  const out = d.tool_output || {};
  const t = d.selected_tool;

  if (t === 'samyama.civic.get_document_checklist') {
    const docs = (out.mandatory_documents || []).map(x => `<span class="doc-pill">✅ ${escHtml(x)}</span>`).join('');
    const oldWarn = out.obsolete_circular_avoided
      ? `<div style="margin-top:10px; font-size:12.5px; color:var(--amber);">⚡ <b>Supersession-Safe Checklist:</b> Avoided legacy circular <code>${escHtml(out.obsolete_circular_avoided)}</code> (${escHtml((out.obsolete_documents_replaced || []).join(', '))}).</div>`
      : '';
    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
          <span class="badge b-cyan">📄 Authoritative :REQUIRES_DOCUMENT Projection</span>
          <span class="badge b-green">${out.active_year} ACTIVE · ${escHtml(out.active_clause_id)}</span>
        </div>
        <h3 style="margin:10px 0 4px;">${escHtml(out.scheme_name)} — Mandatory Document Checklist (${out.document_count})</h3>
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
          <span class="badge b-amber">⚖️ Statutory :SUPERSEDED_BY* Amendment Audit</span>
          <span class="badge b-indigo">${escHtml(out.scheme_id)}</span>
        </div>
        <h3 style="margin:10px 0 8px;">${escHtml(out.scheme_name)} (${escHtml(out.issuing_authority)})</h3>
        <div class="diff-grid" style="margin-bottom:0;">
          <div class="diff-box diff-bad">
            <strong style="color:var(--red);">🕰️ ${oldC ? `${oldC.year} SUPERSEDED (${escHtml(oldC.clause_id)})` : 'No Prior Repealed Circular'}</strong>
            <div style="margin-top:6px;">${oldC ? escHtml(oldC.text) : 'Original regulation remains active without prior repealed clauses.'}</div>
          </div>
          <div class="diff-box diff-good">
            <strong style="color:var(--green);">✅ ${actC.year} ACTIVE (${escHtml(actC.clause_id)})</strong>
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
          <span class="badge b-indigo">🗂️ Typed Scope Catalog (${escHtml(out.scope_key)})</span>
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
        ${out.matched_cluster_medoid ? `<h3 style="margin:10px 0 6px;">Extractive Medoid (${escHtml(out.matched_cluster_medoid_lang)}): ${escHtml(out.matched_cluster_medoid)}</h3>` : ''}
        ${pol ? `<div style="margin-top:8px; font-size:13.5px; color:var(--green);">🏛️ <b>Routed SLA Authority:</b> ${escHtml(pol.authority)} — ${escHtml(pol.scheme_name)} (<code>${escHtml(pol.clause_id)}</code>)</div>` : ''}
      </div>`;
  }

  if (t === 'samyama.legal.ipc_bns_precedent_chain') {
    const bns = out.active_bns_statute || {};
    const ipc = out.repealed_ipc_parent;
    const sibs = (out.sibling_split_sections_ruled_out || []).map(s =>
      `<span class="badge b-amber">Ruled out split sibling: ${escHtml(s.section_id)} (${escHtml(s.title.slice(0, 34))})</span>`
    ).join(' ');
    const casesHtml = (out.supreme_court_precedents || []).map(c => `
      <div style="padding:10px 12px; border:1px solid var(--border); border-radius:9px; margin-top:8px; background:var(--surface-solid);">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px;">
          <b>⚖️ ${escHtml(c.title)} (${c.year})</b>
          <span class="badge b-cyan">${escHtml(c.license)} · Supreme Court</span>
        </div>
        <div class="meta" style="margin-top:4px;"><b>Bench Judges:</b> ${escHtml((c.bench_judges || []).join(', '))}</div>
        <div class="meta" style="margin-top:3px;"><b>Holdings / Topics:</b> ${escHtml((c.legal_topics || []).join(' · '))}</div>
      </div>`).join('');
    return `
      <div class="card">
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
          <span class="badge b-indigo">🏛️ Non-Bijective IPC→BNS Statutory Crosswalk + Prior Case Chain</span>
          <span class="badge b-green">${escHtml(bns.section_id)} ACTIVE</span>
        </div>
        <h3 style="margin:10px 0 6px;">${escHtml(bns.title)}</h3>
        <div class="diff-grid" style="margin-bottom:10px;">
          <div class="diff-box diff-bad">
            <strong style="color:var(--red);">🕰️ Repealed Legacy Statute (${ipc ? escHtml(ipc.section_id) : 'N/A'})</strong>
            <div style="margin-top:5px;">${ipc ? `<b>${escHtml(ipc.title)}</b><br/>Mode: <code>${escHtml(ipc.mapping_type)}</code> — ${escHtml(ipc.change_note)}` : 'Net-new BNS codification.'}</div>
          </div>
          <div class="diff-box diff-good">
            <strong style="color:var(--green);">✅ Active 2024 Statute (${escHtml(bns.section_id)})</strong>
            <div style="margin-top:5px;"><b>Max Punishment:</b> ${escHtml(bns.max_punishment)}<br/>${escHtml(bns.summary)}</div>
          </div>
        </div>
        ${sibs ? `<div style="margin-bottom:10px; display:flex; flex-wrap:wrap; gap:6px;">${sibs}</div>` : ''}
        <div class="meta" style="font-weight:700;">Chained Historical Supreme Court of India Precedents (<code>legal-judgments-graph-kg</code>, ${out.supreme_court_precedents_count} cases via reverse <code>[:SUCCEEDED_BY]</code>):</div>
        ${casesHtml}
      </div>`;
  }

  // Default: samyama.civic.resolve_active_clause
  const docs = (out.required_documents || []).map(x => `<span class="doc-pill">📄 ${escHtml(x)}</span>`).join('');
  return `
    <div class="card">
      <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
        <span class="badge b-green">✅ Active Rule Resolved (${out.active_year} · ${escHtml(out.active_clause_id)})</span>
        ${out.supersession_protected ? `<span class="badge b-amber">Protected vs ${escHtml((out.superseded_older_clauses || []).join(', '))}</span>` : ''}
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
  left.innerHTML = '<div class="card">Embedding via <code>param2-embedding</code> (2,048-d) &amp; matching <code>Samyama Graph</code> MCP endpoints + typed entity slots...</div>';

  const r = await fetch('/api/mcp-dispatch', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({query: q})
  });
  const d = await r.json();
  loadAuditHeader();

  if (!r.ok || d.error) {
    left.innerHTML = `<div class="card" style="border-color:var(--amber);"><h3 style="margin:0 0 6px; color:var(--amber);">ℹ️ ${escHtml(d.error || 'Notice')}</h3><p style="margin:0;">${escHtml(d.message || d.detail || 'MCP dispatch failed')}</p></div>`;
    return;
  }

  right.innerHTML = renderMcpBipartiteSvg(d) + renderMcpRankingCard(d);

  if (d.abstained) {
    const nf = d.naive_semantic_router_would_have_called || {};
    left.innerHTML = `
      <div class="diff-grid">
        <div class="diff-box diff-bad">
          <strong style="color:var(--red);">❌ Tool-Only Semantic Router (Verb-Frame Trap!)</strong>
          <div style="margin-top:4px;">Matched verb pattern to <code>${escHtml(nf.tool_name)}</code> (intent cos=<b>${nf.intent_cosine}</b>) despite zero valid Indian civic entity!</div>
        </div>
        <div class="diff-box diff-good">
          <strong style="color:var(--green);">✅ Samyama Bipartite Tool × Entity Gate</strong>
          <div style="margin-top:4px;">Rejected in <b>${d.samyama_hnsw_ms} ms</b>! Entity slot cosine (<b>${nf.invalid_slot_cosine}</b>) failed domain grounding — <b>0 MCP tools executed</b>.</div>
        </div>
      </div>
      <div class="card" style="border-color:rgba(248,113,113,0.5);">
        <span class="badge b-red">🛡️ NO_MATCHING_MCP_TOOL</span>
        <h3 style="margin:10px 0 6px;">Deterministic MCP Tool Abstention</h3>
        <p class="indic-prose" style="margin:0;">${escHtml(d.verdict)}</p>
      </div>`;
    return;
  }

  left.innerHTML = `
    <div class="diff-grid">
      <div class="diff-box diff-bad">
        <strong style="color:var(--red);">🐢 Traditional LLM Function-Calling Agent</strong>
        <div style="margin-top:4px;">Requires <b>300–1,800 ms</b> autoregressive JSON token decoding (forbidden under Zero-LLM rule &amp; brittle on low-resource Indic scripts).</div>
      </div>
      <div class="diff-box diff-good">
        <strong style="color:var(--green);">⚡ Param 2 + Samyama Bipartite MCP Dispatch</strong>
        <div style="margin-top:4px;">Selected <code>${escHtml(d.selected_tool)}</code> + bound <code>${escHtml(JSON.stringify(d.bound_arguments))}</code> in <b>${d.samyama_hnsw_ms} ms</b> HNSW + <b>${d.samyama_cypher_ms} ms</b> Cypher (<b>0 LLM calls</b>).</div>
      </div>
    </div>
    ${renderMcpStructuredResult(d)}
    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:8px;">
        <strong style="font-size:13.5px;">🔌 Synthesized MCP JSON-RPC 2.0 <code>tools/call</code> &amp; Executed Read-Only Cypher</strong>
        <span class="badge b-indigo">POST /mcp Compatible</span>
      </div>
      <pre style="margin:0 0 10px;">${escHtml(JSON.stringify(d.mcp_jsonrpc_call, null, 2))}</pre>
      <div class="meta" style="margin-bottom:4px; font-weight:700;">Compiled Read-Only Samyama Cypher Procedure:</div>
      <pre style="margin:0;">${escHtml(d.executed_cypher)}</pre>
    </div>`;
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
} else {
  setQ('मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?');
}
</script>
</body>
</html>
"""
