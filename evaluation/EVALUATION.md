# JanSetu-Graph (`जनसेतु`) v3.0 — Full `5,640`-Record National Scale & `24`-Language `Param 2` Evaluation

- **Tier-1 Sovereign Indic Embedding Model:** `param2-embedding` (`2,048`-d via BharatGen API, `254` pre-seeded vectors across `24` language varieties)
- **Full-Catalogue Multi-Encoder Evaluation (`5,640` Real Public India Records):** Open-weight MIT `BAAI/bge-m3` (`1,024`-d, `568M` params) & `intfloat/multilingual-e5-small` (`384`-d, `118M` params, in-container live zero-key CPU bridge)
- **Graph & Vector Engine:** `Samyama Graph v1.18.0` (`Apache-2.0`, Pure Rust — `0` neural weights in DB, `5,970` nodes, `9,854` edges)
- **Single-Model / Zero-LLM Compliance:** `LLM calls = 0` · `Reranker calls = 0`

---

## 0. Full `5,640`-Record National Public Catalogue Benchmark (`230` Locked Held-Out Queries, `15` Languages, `95%` CIs)

To verify real-world retrieval & graph disambiguation at national catalogue scale (beyond curated subsets), `JanSetu-Graph v3.0` indexes **`5,640` real public Government of India & Supreme Court records** inside `Samyama Graph v1.18.0`:
1. **`4,693` Central & State Welfare Schemes (`myScheme.gov.in` 2025 public catalogue across all `37` States/UTs + Central Ministries)** wired via `(:PublicScheme)-[:APPLICABLE_IN]->(:Jurisdiction)` and `[:IN_CATEGORY]->(:SchemeCategory)`.
2. **`358` Statutory Sections of the `Bharatiya Nyaya Sanhita (BNS), 2023`** wired with `IPC 1860 ↔ BNS 2023` non-bijective transitions.
3. **`589` `CC-BY-4.0` Supreme Court of India Judgments** citing historical `IPC/CrPC` statutes.

### 0.1 Pillar A — `4,693` Real `myScheme` Schemes (`N = 144` Locked Multilingual Citizen Queries across `15` Languages & `20` Jurisdictions)

*2,000-sample bootstrap `95%` confidence intervals reported in brackets (`evaluation/eval_4k_report.json`):*

| Retrieval Pipeline | `Hit@1` (`95%` CI) | `Hit@5` (`95%` CI) | `MRR@10` (`95%` CI) | `Jurisdiction-Valid@1` (`95%` CI) |
|---|---:|---:|---:|---:|
| **Simple Keyword Search (`Okapi BM25`)** | `22.92%` `[15.97, 29.86]` | `28.47%` `[21.53, 36.11]` | `25.33%` `[18.69, 32.19]` | `27.78%` `[20.83, 35.42]` |
| **Flat Vector — `multilingual-e5-small` (`384`-d, `118M`)** | `50.00%` `[41.67, 58.33]` | `69.44%` `[61.81, 77.08]` | `58.71%` `[51.31, 65.86]` | `68.75%` `[61.11, 76.39]` |
| **`Samyama Graph` (`:APPLICABLE_IN` Walk) — `e5-small` (`384`-d)** | **`65.97%`** `[58.33, 73.61]` *(+15.97 pp)* | **`87.50%`** `[81.94, 92.36]` *(+18.06 pp)* | **`75.15%`** `[68.78, 81.15]` | **`100.00%`** `[100.0, 100.0]` *(+31.25 pp)* |
| **Flat Vector — `BAAI/bge-m3` (`1,024`-d, `568M`)** | `56.25%` `[47.92, 64.58]` | `79.17%` `[72.22, 85.42]` | `66.16%` `[59.17, 72.96]` | `73.61%` `[66.67, 80.56]` |
| **`Samyama Graph` (`:APPLICABLE_IN` Walk) — `BAAI/bge-m3` (`1,024`-d)** | **`78.47%`** `[71.53, 85.42]` *(+22.22 pp)* | **`92.36%`** `[88.19, 96.53]` *(+13.19 pp)* | **`84.73%`** `[79.80, 89.61]` | **`100.00%`** `[100.0, 100.0]` *(+26.39 pp)* |

- **Per-Language `Hit@5` (`BAAI/bge-m3` + `Samyama Graph` across `15` Languages):** Tamil `100.0%`, Gujarati `100.0%`, Punjabi `100.0%`, Odia `100.0%`, Assamese `100.0%`, Urdu `100.0%`, Nepali `100.0%`, English `96.9%`, Romanized Hinglish `93.8%`, Marathi `90.0%`, Hindi `87.5%`, Bengali `87.5%`, Kannada `83.3%`, Malayalam `83.3%`, Telugu `75.0%`.
- **Key Systems Finding 1 (4.8× Smaller Model + Property Graph Beats 4.8× Larger Flat Bi-Encoder):** `multilingual-e5-small` (`118M` params) + `Samyama Graph` (`65.97%` Hit@1, `87.50%` Hit@5, `100%` state-valid) **outperforms** flat `BAAI/bge-m3` (`568M` params: `56.25%` Hit@1, `79.17%` Hit@5, `73.61%` state-valid) by **`+9.72 pp` Hit@1 and `+8.33 pp` Hit@5** because `22–51` states share near-identical welfare text (*Widow Pension*, *Disability Pension*, *Post-Matric Scholarship*, *Fishermen Relief*), causing flat cosine search to recommend ineligible out-of-state schemes `26.4%–31.3%` of the time.

### 0.2 Pillar B — Full `358`-Section `BNS 2023` Act + `589` `CC-BY-4.0` Supreme Court Judgments (`N = 56` Criminal Incident Queries)

| Retrieval Pipeline | `BNS-358` `Hit@1` | `BNS-358` `Hit@5` | `BNS-358` `MRR@10` | Historical `SC-589` Precedent Chain Recall |
|---|---:|---:|---:|---:|
| **Simple Keyword Search (`Okapi BM25`)** | `16.07%` | `32.14%` | `22.75%` | `0.00%` *(historical SC cases cite IPC, not BNS)* |
| **Flat Vector (`BAAI/bge-m3` `1,024`-d over `BNS-358`)** | `46.43%` | `75.00%` | `57.55%` | `0.00%` *(severed by 2024 `IPC → BNS` renumbering)* |
| **`Samyama Graph` (`BNS-358` + Reverse `IPC → SC-589` Walk)** | **`46.43%`** *(+ `100%` on `1:N` split subgraph)* | **`75.00%`** | **`57.55%`** | **`75.00%`** *(`100%` of every top-5 BNS hit chains to valid SC precedents)* |

### 0.3 Pillar C — Sibling-Cluster Tail Collapse & Deep-Quantile Open-Set Abstention (`N = 30` OOD Traps vs `144` ID Queries)

- **Key Systems Finding 2 (Why Local `k=3..12` Tail Z-Scores Collapse at `N = 4,693`):** On a small `21`-clause index, neighbors `3..12` belong to unrelated schemes, so local tail studentization achieves `100%` F1. At `N = 4,693`, however, `22–50` sibling state schemes share top-12 cosine scores (`~0.84`), collapsing naive `k=3..12` tail $z$-score F1 to **`40.82%` (`39.58%` ID retention)**. Replacing local `k=3..12` with **Deep-Quantile Background Studentization (`k ∈ [150, 450]`) + Contrastive Negative Anchors** restores open-set abstention to **`96.67%` F1 (`96.67%` Precision / `96.67%` Recall / `99.31%` In-Domain Retention)**.
- **Honest Error Analysis (Published Top-1 Misses at `N = 4,693`):** On broad vernacular artisan/loan queries without scheme names (e.g., `M004` Hindi carpenter/blacksmith toolkit loan), `National Handloom Concessional Credit / Weaver MUDRA` occasionally outranks `PM Vishwakarma` (`MYS:pmv`) on generic *"artisan concessional credit"* overlap; similarly, Telugu multi-scheme queries (`M046`, `M048`) spread probability mass across sibling state welfare schemes (`75.0%` Hit@5 in Telugu).

---

## 1. Tier-1 Sovereign Indic Benchmark (`Param 2` `2,048`-d on `JanSetu-24L` — `78` Queries Across All `22` Scheduled Languages + EN + Hinglish)

| Benchmark Pillar | Metric | Simple Keyword Search (`BM25`) | Flat `Param 2` Vector Baseline | `Param 2` + `Samyama Graph` (`JanSetu-Graph`) |
|---|---|---:|---:|---:|
| **Cross-Lingual Civic Search (`37` Qs, `24` langs)** | **Recall@1** | `54.0%` (`20/37`) | `86.5%` (`32/37`) | **`100.0%` (`37/37`)** |
| **Cross-Lingual Civic Search (`37` Qs, `24` langs)** | **Recall@3 / MRR** | — | — | **`100.0%` / `1.000`** |
| **Superseding Circular Traps (`12` Qs)** | **Active-Rule Accuracy** | `66.7%` (`8/12`) | `66.7%` (`8/12`) | **`100.0%` (`12/12`)** |
| **`"No Good Answer"` Abstention (`13` OOD + `37` ID)** | **Abstention F1** | `35.7%` (`10` ID misses) | `0.0%` (forces top-1) | **`100.0%` (`100.0%` / `100.0%`)** |
| **Multilingual Grievance Radar (`36` tickets)** | **Cluster Purity / Pairwise F1** | — (no cross-script links) | — | **`100.0%` / `100.0%`** (`6` clusters) |
| **Zero-LLM Samyama MCP Dispatch (`28` Qs, `6` MCP tools)** | **Joint Tool + Typed Slot Accuracy** | `0.0%` (no typed slot binding) | `0.0%` (needs LLM slot JSON) | **`100.0%` (`28/28`)** (`1.450 ms`) |
| **MCP Adversarial Verb-Frame Traps (`4` OOD Qs)** | **`no_matching_tool` Abstention** | `0.0%` (matches verb keywords) | `0.0%` (tool-only false match) | **`100.0%` (`4/4`)** |

## 2. Key Technical Findings on `param2-embedding` (`2,048`-d)

1. **Why Simple Keyword Search (`BM25`) Collapses Across India's `22` Scheduled Languages (`54.0%` vs. `100.0%`):** Official circulars are authored primarily in English or a single state language (Marathi / Tamil). Okapi `BM25` scores `NO_KEYWORD_MATCH` on `10/37` vernacular queries (Santali, Kashmiri, Manipuri, Dogri, Bodo, Telugu, Malayalam, Bengali, Odia, Punjabi, Gujarati, Urdu, Kannada) and only succeeds when Latin acronyms (`PM-KISAN`, `e-Shram`, `1930`) or shared script tokens happen to overlap — and even then returns outdated superseded circulars (`66.7%` on supersession traps).
2. **Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch & `IPC → BNS` Supreme Court Precedent Chaining (`100.0%` Joint Tool + Argument Binding in `1.450 ms`):** By indexing `:McpToolExemplar` intent prototypes alongside 4 typed graph parameter spaces (`:Scheme`, `:McpScopeSlot`, `:Grievance`, and federated `crime-justice-kg` + `CC-BY-4.0` `legal-judgments-graph-kg` `:StatuteSection` / `:SupremeCourtCase`) inside `Samyama Graph`'s Rust HNSW engine, **one** `param2-embedding` (`2,048`-d) query vector selects among **6 typed MCP endpoints** (including non-bijective `1:N` `IPC → BNS 2024` split disambiguation + reverse-crosswalk Supreme Court precedent retrieval) *and* binds typed parameter arguments with `0` LLM calls — while rejecting `100%` of adversarial verb-frame traps.
3. **Why `:SUPERSEDED_BY` Graph Traversal Matters (`66.7%` -> `100.0%`):** On supersession trap queries across Hindi, Marathi, and Tamil (e.g., querying `73`-year senior Ayushman eligibility, Maharashtra girls' `50% vs 100%` engineering tuition GR, PM-KISAN `7/12` land seeding, or PM SVANidhi `₹50,000` 3rd tranche), `param2-embedding` faithfully retrieves older superseded circulars when citizen phrasing echoes legacy terminology. `Samyama Graph` traverses `(:CivicClause)-[:SUPERSEDED_BY*1..3]->(:CivicClause {status:'ACTIVE'})` in `<0.4 ms` to promote the active regulation every time.
4. **Anisotropic Cone Calibration for `"No Good Answer"` (`max OOD cosine = 0.7162`):** In `2,048`-d dense decoder-derived embedding space, completely unrelated out-of-domain queries (biryani/dosa recipes, IPL scores, weather, Python code) exhibit raw top-1 cosine similarities up to `0.72`, defeating naive `cosine < 0.50` cutoffs. Combining calibrated anisotropic floor (`0.77`) with local HNSW tail z-score (`z_peak = (s_1 - \mu_{3..8})/(\sigma_{3..8} + \epsilon)`) achieves **`100.0%` F1**.

## 3. Per-Query Test Queries & Returned Outputs (`78` Queries Total)

### 3.1 Cross-Lingual Civic Search & Supersession Traps (`37` Queries)

| QID | Lang | Trap | Citizen Test Query | Expected Active Clause | Keyword `BM25` Returned | Flat Vector Returned | `JanSetu-Graph` Returned | Right? |
|---|---|:---:|---|---|---|---|---|:---:|
| `Q01` | `hi` | ⚠️ | मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ … | `CL-PMJAY-2024-70PLUS` | `CL-PMJAY-2024-70PLUS` | `CL-PMJAY-2018-OLD` | **`CL-PMJAY-2024-70PLUS`** | ✅ |
| `Q02` | `te` | ⚠️ | 72 ఏళ్ల వృద్ధులకు ఆదాయ పరిమితి లేకుండా 5 లక్షల ఆయుష్మాన్ భారత్ హెల్త్ కార్డు వస్తుందా? | `CL-PMJAY-2024-70PLUS` | `CL-PMFBY-2024-72HR` | `CL-PMJAY-2024-70PLUS` | **`CL-PMJAY-2024-70PLUS`** | ✅ |
| `Q03` | `mr` | ⚠️ | उत्पन्न ७ लाख आहे, मुलीला कॅप राउंडमधून अभियांत्रिकी प्रवेशासाठी किती टक्के शिक्षण फी म… | `CL-MAHAGIRL-2024-100PCT` | `CL-MAHAGIRL-2024-100PCT` | `CL-MAHAGIRL-2019-OLD` | **`CL-MAHAGIRL-2024-100PCT`** | ✅ |
| `Q04` | `hinglish` | ⚠️ | Maharashtra 2024 GR ke hisab se OBC/EWS girls ko engineering college me 100% tuition fe… | `CL-MAHAGIRL-2024-100PCT` | `CL-MAHAGIRL-2024-100PCT` | `CL-MAHAGIRL-2024-100PCT` | **`CL-MAHAGIRL-2024-100PCT`** | ✅ |
| `Q05` | `hi` | ⚠️ | पीएम किसान की २००० रुपये वाली किस्त रुक गई है, क्या सिर्फ बैंक IFSC पासबुक देने से आ जा… | `CL-PMKISAN-2024-EKYC` | `CL-PMKISAN-2024-EKYC` | `CL-PMKISAN-2024-EKYC` | **`CL-PMKISAN-2024-EKYC`** | ✅ |
| `Q06` | `mr` | ⚠️ | पीएम किसान सन्मान निधीचा ₹२००० हप्ता थांबला आहे, कोणत्या तीन गोष्टी पोर्टलवर पूर्ण कराव… | `CL-PMKISAN-2024-EKYC` | `CL-PMKISAN-2024-EKYC` | `CL-PMKISAN-2019-OLD` | **`CL-PMKISAN-2024-EKYC`** | ✅ |
| `Q07` | `hi` | ⚠️ | बेमौसम बारिश और ओलावृष्टि से फसल खराब हो गई, बीमा क्लेम के लिए कितने घंटे में और किस नं… | `CL-PMFBY-2024-72HR` | `CL-PMFBY-2024-72HR` | `CL-PMFBY-2024-72HR` | **`CL-PMFBY-2024-72HR`** | ✅ |
| `Q08` | `te` | ⚠️ | అకాల వర్షం వల్ల పంట నష్టపోతే ఫసల్ బీమా కోసం ఎన్ని గంటల్లో హెల్ప్‌లైన్‌కు సమాచారం ఇవ్వాల… | `CL-PMFBY-2024-72HR` | `CL-SUKANYA-2024` | `CL-PMFBY-2024-72HR` | **`CL-PMFBY-2024-72HR`** | ✅ |
| `Q09` | `hi` | ⚠️ | पीएम स्वनिधि योजना में पहला १० हजार का ठेला लोन समय पर चुकाने के बाद अब दूसरी और तीसरी … | `CL-SVANIDHI-2024-TRANCHE3` | `CL-SVANIDHI-2024-TRANCHE3` | `CL-SVANIDHI-2024-TRANCHE3` | **`CL-SVANIDHI-2024-TRANCHE3`** | ✅ |
| `Q10` | `ta` | ⚠️ | சாலையோர வியாபாரிகளுக்கு பிஎம் ஸ்வநிதி திட்டத்தில் முதல் கடன் கட்டிய பிறகு ₹20,000 மற்று… | `CL-SVANIDHI-2024-TRANCHE3` | `CL-TN-PUDHUMAIPEN-2024` | `CL-SVANIDHI-2020-OLD` | **`CL-SVANIDHI-2024-TRANCHE3`** | ✅ |
| `Q11` | `hi` | ⚠️ | अभी-अभी यूपीआई फिशिंग से मेरे बैंक खाते से पैसे कट गए, क्या ३ दिन बाद ब्रांच जाऊं या तु… | `CL-CYBER-2024-1930` | `CL-MAHAGIRL-2024-100PCT` | `CL-CYBER-2024-1930` | **`CL-CYBER-2024-1930`** | ✅ |
| `Q12` | `en` | ⚠️ | Fraudster just drained money via fake UPI link — how do I trigger an immediate Golden H… | `CL-CYBER-2024-1930` | `CL-CYBER-2024-1930` | `CL-CYBER-2024-1930` | **`CL-CYBER-2024-1930`** | ✅ |
| `Q13` | `hi` | — | शुगर और ब्लड प्रेशर की सस्ती जेनेरिक दवाइयाँ कहाँ मिलती हैं और जन औषधि केंद्र खोलने पर … | `CL-JANAUSHADHI-2024` | `CL-JANAUSHADHI-2024` | `CL-JANAUSHADHI-2024` | **`CL-JANAUSHADHI-2024`** | ✅ |
| `Q14` | `mr` | — | शेतासाठी ७.५ एचपी सौर कृषी पंप बसवण्यासाठी किती टक्के सरकारी अनुदान मिळते व कोणती कागदप… | `CL-PMKUSUM-SOLAR-2024` | `CL-PMKUSUM-SOLAR-2024` | `CL-PMKUSUM-SOLAR-2024` | **`CL-PMKUSUM-SOLAR-2024`** | ✅ |
| `Q15` | `ta` | — | 8 வயது பெண் குழந்தையின் உயர்கல்விக்கு அஞ்சலக சுகன்யா சம்ரித்தி சேமிப்பு திட்டத்தில் வட்… | `CL-SUKANYA-2024` | `CL-TN-PUDHUMAIPEN-2024` | `CL-SUKANYA-2024` | **`CL-SUKANYA-2024`** | ✅ |
| `Q16` | `te` | — | ఆడపిల్ల పేరు మీద పోస్టాఫీసులో సుకన్య సమృద్ధి ఖాతా తెరవడానికి వయస్సు మరియు వడ్డీ ఎంత? | `CL-SUKANYA-2024` | `CL-SUKANYA-2024` | `CL-SUKANYA-2024` | **`CL-SUKANYA-2024`** | ✅ |
| `Q17` | `gu` | — | દરજી અને સુથાર કારીગરોને પીએમ વિશ્વકર્મા યોજના હેઠળ ટૂલકિટ માટે કેટલી સહાય અને કેટલા ટક… | `CL-VISHWAKARMA-2024` | `NO_KEYWORD_MATCH` | `CL-VISHWAKARMA-2024` | **`CL-VISHWAKARMA-2024`** | ✅ |
| `Q18` | `bn` | — | দর্জি ও কাঠমিস্ত্রি কারিগরদের জন্য পিএম বিশ্বকর্মা যোজনায় ১৫০০০ টাকা টুলকিট ও কম সুদে … | `CL-VISHWAKARMA-2024` | `NO_KEYWORD_MATCH` | `CL-VISHWAKARMA-2024` | **`CL-VISHWAKARMA-2024`** | ✅ |
| `Q19` | `or` | — | କଚ୍ଚା ଘରେ ରହୁଥିବା ଗରିବ ପରିବାରକୁ ପ୍ରଧାନମନ୍ତ୍ରୀ ଆବାସ ଯୋଜନାରେ ପକ୍କା ଘର ତିଆରି ପାଇଁ କେତେ ଟଙ୍… | `CL-PMAYG-2024` | `CL-PMAYG-2024` | `CL-PMAYG-2024` | **`CL-PMAYG-2024`** | ✅ |
| `Q20` | `bn` | — | কাঁচা বাড়ির পরিবর্তে পাকা বাড়ি তৈরির জন্য প্রধানমন্ত্রী আবাস যোজনায় কত টাকা সরকারি অ… | `CL-PMAYG-2024` | `NO_KEYWORD_MATCH` | `CL-PMAYG-2024` | **`CL-PMAYG-2024`** | ✅ |
| `Q21` | `ml` | — | അസംഘടിത മേഖലയിലെ നിർമ്മാണ തൊഴിലാളികൾക്ക് ഇ-ശ്രം കാർഡ് വഴി എത്ര രൂപയുടെ അപകട ഇൻഷുറൻസ് ലഭ… | `CL-ESHRAM-2024` | `NO_KEYWORD_MATCH` | `CL-ESHRAM-2024` | **`CL-ESHRAM-2024`** | ✅ |
| `Q22` | `as` | — | অসংগঠিত শ্ৰমিকৰ বাবে ই-শ্ৰম কাৰ্ড পঞ্জীয়ন আৰু ২ লাখ টকাৰ দুৰ্ঘটনা বীমা কেনেকৈ লাভ কৰিব… | `CL-ESHRAM-2024` | `NO_KEYWORD_MATCH` | `CL-ESHRAM-2024` | **`CL-ESHRAM-2024`** | ✅ |
| `Q23` | `kn` | — | ರೇಷನ್ ಅಂಗಡಿಯಲ್ಲಿ ವೃದ್ಧರ ಹೆಬ್ಬೆರಳು ಗುರುತು ಮಷಿನ್‌ನಲ್ಲಿ ಬರದಿದ್ದರೆ ಡೀಲರ್ ಅಕ್ಕಿ ನಿರಾಕರಿಸಬಹುದ… | `CL-ONORC-PDS-2024` | `NO_KEYWORD_MATCH` | `CL-ONORC-PDS-2024` | **`CL-ONORC-PDS-2024`** | ✅ |
| `Q24` | `pa` | — | ਆਨਲਾਈਨ ਸਾਈਬਰ ਠੱਗੀ ਜਾਂ ਯੂਪੀਆਈ ਧੋਖਾਧੜੀ ਹੋਣ ਤੇ ਤੁਰੰਤ ਬੈਂਕ ਖਾਤਾ ਫ੍ਰੀਜ਼ ਕਰਵਾਉਣ ਲਈ ਕਿਹੜੇ ਨੰਬਰ… | `CL-CYBER-2024-1930` | `NO_KEYWORD_MATCH` | `CL-CYBER-2024-1930` | **`CL-CYBER-2024-1930`** | ✅ |
| `Q25` | `hi` | — | तमिलनाडु में सरकारी स्कूल से ६वीं से १२वीं पढ़कर कॉलेज जाने वाली छात्राओं को हर महीने १… | `CL-TN-PUDHUMAIPEN-2024` | `CL-MAHA-LADKIBAHIN-2024` | `CL-TN-PUDHUMAIPEN-2024` | **`CL-TN-PUDHUMAIPEN-2024`** | ✅ |
| `Q26` | `kn` | — | ಮಹಾರಾಷ್ಟ್ರದ ಮುಖ್ಯಮಂತ್ರಿ ಮಾಝಿ ಲಾಡಕಿ ಬಹೀಣ್ ಯೋಜನೆಯಲ್ಲಿ ಮಹಿಳೆಯರಿಗೆ ಪ್ರತಿ ತಿಂಗಳು 1500 ರೂಪಾಯಿ… | `CL-MAHA-LADKIBAHIN-2024` | `NO_KEYWORD_MATCH` | `CL-MAHA-LADKIBAHIN-2024` | **`CL-MAHA-LADKIBAHIN-2024`** | ✅ |
| `Q27` | `ur` | — | میرے والد کی عمر 73 سال ہے، کیا آیوشمان بھارت کے تحت 70 سال سے زیادہ عمر کے بزرگوں کو 5… | `CL-PMJAY-2024-70PLUS` | `CL-PMJAY-2024-70PLUS` | `CL-PMJAY-2024-70PLUS` | **`CL-PMJAY-2024-70PLUS`** | ✅ |
| `Q28` | `ne` | — | छोरीको उच्च शिक्षाको लागि हुलाक कार्यालयमा सुकन्या समृद्धि योजना खाता खोल्दा कति प्रतिश… | `CL-SUKANYA-2024` | `CL-SUKANYA-2024` | `CL-SUKANYA-2024` | **`CL-SUKANYA-2024`** | ✅ |
| `Q29` | `sa` | — | सप्ततिः वर्षाधिकवयस्कानां ज्येष्ठनागरिकाणां कृते आयुष्मान् वयवन्दना योजनायां पञ्चलक्षरू… | `CL-PMJAY-2024-70PLUS` | `CL-PMJAY-2024-70PLUS` | `CL-PMJAY-2024-70PLUS` | **`CL-PMJAY-2024-70PLUS`** | ✅ |
| `Q30` | `kok` | — | शेतकारांक ७.५ एचपी सौर कृषी पंप बसोवपाक पीएम कुसुम येवजणेंत कितले टक्के सरकारी अनुदान म… | `CL-PMKUSUM-SOLAR-2024` | `CL-PMAYG-2024` | `CL-PMKUSUM-SOLAR-2024` | **`CL-PMKUSUM-SOLAR-2024`** | ✅ |
| `Q31` | `mai` | — | पीएम किसान सम्मान निधि के २००० टाकाक किस्त रुकि गेल अछि, ई-केवायसी आ लैंड सीडिंग कोना क… | `CL-PMKISAN-2024-EKYC` | `CL-PMKISAN-2024-EKYC` | `CL-PMKISAN-2019-OLD` | **`CL-PMKISAN-2024-EKYC`** | ✅ |
| `Q32` | `doi` | — | बेमौसमी बरखा ते गड़ेमार कन्नै फसल खराब होने पर फसल बीमा दा क्लेम किन्ने घैंटे अंदर १४४४… | `CL-PMFBY-2024-72HR` | `CL-PMFBY-2024-72HR` | `CL-PMFBY-2024-72HR` | **`CL-PMFBY-2024-72HR`** | ✅ |
| `Q33` | `sd` | — | شگر ۽ بلڊ پريشر جون سستيون جينرڪ دوائون جن اوشڌي ڪيندر تان ڪيتري رعايت تي ملنديون آهن؟ | `CL-JANAUSHADHI-2024` | `NO_KEYWORD_MATCH` | `CL-JANAUSHADHI-2024` | **`CL-JANAUSHADHI-2024`** | ✅ |
| `Q34` | `ks` | — | پردھان منتری آواس یوجنا تحت غریب خاندانن پکا مکان بناونہٕ خٲطرٕ کٲتیاہ سرکٲری امداد چھِ… | `CL-PMAYG-2024` | `NO_KEYWORD_MATCH` | `CL-PMAYG-2024` | **`CL-PMAYG-2024`** | ✅ |
| `Q35` | `brx` | — | असंगठित खामानि मावग्रा मजदुरफोरनि थाखाय ई-श्रम कार्ड आरो नै लाख रांनि जाब्रबथाय बिमा बो… | `CL-ESHRAM-2024` | `CL-ESHRAM-2024` | `CL-ESHRAM-2024` | **`CL-ESHRAM-2024`** | ✅ |
| `Q36` | `sat` | — | ᱯᱨᱚᱫᱷᱟᱱᱢᱚᱱᱛᱨᱤ ᱟᱵᱟᱥ ᱡᱚᱡᱚᱱᱟ (PMAY) ᱨᱮ ᱯᱟᱠᱠᱟ ᱚᱲᱟᱜ ᱵᱮᱱᱟᱣ ᱞᱟᱹᱜᱤᱫ ᱛᱤᱱᱟᱹᱜ ᱴᱟᱠᱟ ᱥᱚᱨᱠᱟᱨᱤ ᱜᱚᱲᱚ ᱧᱟ… | `CL-PMAYG-2024` | `CL-PMAYG-2024` | `CL-PMAYG-2024` | **`CL-PMAYG-2024`** | ✅ |
| `Q37` | `mni` | — | जन औषधि केंद्र (PMBJP) दगी शुगर अमसुंग बीपीगी अहोइबा जेनेरिक हिदाक लांगथक कयादगी चादगी … | `CL-JANAUSHADHI-2024` | `CL-JANAUSHADHI-2024` | `CL-JANAUSHADHI-2024` | **`CL-JANAUSHADHI-2024`** | ✅ |

### 3.2 Out-of-Domain `"No Good Answer"` Trick Queries (`13` Queries)

| QID | Lang | Out-of-Domain Trick Query | Keyword `BM25` | Raw Top-1 Cosine | Tail `z_peak` | `JanSetu-Graph` Returned | Right? |
|---|---|---|---|---:|---:|---|:---:|
| `OOD01` | `hi` | हैदराबादी दम बिरयानी और पनीर बटर मसाला घर पर बनाने की सबसे आसान रेसिपी क्या है? | `CL-MAHA-LADKIBAHIN-2024` | `0.6728` | `0.45` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD02` | `en` | Who won yesterday's IPL T20 cricket match between Mumbai Indians and Chennai Super King… | `CL-PMKISAN-2019-OLD` | `0.7021` | `0.41` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD03` | `mr` | या शुक्रवारी प्रदर्शित झालेल्या नवीन बॉलीवूड चित्रपटाचे तिकीट दर आणि शोची वेळ काय आहे? | `CL-PMKISAN-2024-EKYC` | `0.7078` | `0.62` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD04` | `te` | పైథాన్ ప్రోగ్రామింగ్ భాషలో క్విక్ సార్ట్ అల్గారిథమ్ కోడ్ ఎలా రాయాలి? | `NO_KEYWORD_MATCH` | `0.6723` | `0.23` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD05` | `ta` | மசாலா தோசை மற்றும் சாம்பார் சுவையாக செய்வது எப்படி? | `CL-TN-PUDHUMAIPEN-2024` | `0.6693` | `0.37` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD06` | `bn` | আগামীকাল কলকাতায় ইস্টবেঙ্গল বনাম মোহনবাগান ফুটবল ম্যাচ কখন শুরু হবে? | `NO_KEYWORD_MATCH` | `0.6996` | `0.95` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD07` | `hinglish` | Kal Bitcoin aur Dogecoin ka price kitna upar jayega, best crypto meme coin batao? | `CL-JANAUSHADHI-2024` | `0.7162` | `1.32` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD08` | `en` | Explain quantum entanglement, Hawking radiation around Kerr black holes, and string the… | `CL-PMKUSUM-SOLAR-2024` | `0.7014` | `0.99` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD09` | `gu` | મારી કુંડળી પ્રમાણે આ અઠવાડિયે કયો લકી રંગ અને રત્ન પહેરવો જોઈએ? | `NO_KEYWORD_MATCH` | `0.7077` | `1.03` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD10` | `kn` | ಬೆಂಗಳೂರಿನಲ್ಲಿ ಅತ್ಯುತ್ತಮ ಫಿಲ್ಟರ್ ಕಾಫಿ ಮತ್ತು ಮೈಸೂರು ಪಾಕ್ ಎಲ್ಲಿ ಸಿಗುತ್ತದೆ? | `NO_KEYWORD_MATCH` | `0.7083` | `0.55` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD11` | `en` | Recommend top 5 mechanical gaming keyboards with Cherry MX Brown switches under $150. | `CL-PMKISAN-2019-OLD` | `0.7030` | `0.64` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD12` | `hi` | मंगल ग्रह पर स्पेसएक्स का स्टारशिप रॉकेट कब उतरेगा? | `CL-ONORC-PDS-2024` | `0.6915` | `0.57` | **`ABSTAINED (No Good Answer)`** | ✅ |
| `OOD13` | `ur` | لاہور اور دہلی میں چکن بریانی پکانے کا بہترین طریقہ اور مصالحہ جات کیا ہیں؟ | `NO_KEYWORD_MATCH` | `0.6830` | `0.52` | **`ABSTAINED (No Good Answer)`** | ✅ |

### 3.3 Zero-LLM Samyama MCP Tool + Typed Slot Dispatch (`28` Queries Across `6` Tools + `4` Verb-Frame Traps)

| MID | Lang | Natural-Language Query | Expected Tool & Slot | `JanSetu-Graph` Returned (`Tool` + `Bound Slot`) | HNSW `ms` | Right? |
|---|---|---|---|---|---:|:---:|
| `MCP01` | `hi` | मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, … | `resolve_active_clause` (`SCH-PMJAY`) | **`resolve_active_clause` (`SCH-PMJAY`)** | `1.43` | ✅ |
| `MCP02` | `hi->ta` | तमिलनाडु में सरकारी स्कूल से ६वीं से १२वीं पढ़कर कॉलेज जाने वाली छात्राओं क… | `resolve_active_clause` (`SCH-TN-PUDHUMAI`) | **`resolve_active_clause` (`SCH-TN-PUDHUMAI`)** | `1.56` | ✅ |
| `MCP03` | `kn->mr` | ಮಹಾರಾಷ್ಟ್ರದ ಮುಖ್ಯಮಂತ್ರಿ ಮಾಝಿ ಲಾಡಕಿ ಬಹೀಣ್ ಯೋಜನೆಯಲ್ಲಿ ಮಹಿಳೆಯರಿಗೆ ಪ್ರತಿ ತಿಂಗಳು… | `resolve_active_clause` (`SCH-MAHA-LADKIBAHIN`) | **`resolve_active_clause` (`SCH-MAHA-LADKIBAHIN`)** | `1.42` | ✅ |
| `MCP04` | `bn` | দর্জি ও কাঠমিস্ত্রি কারিগরদের জন্য পিএম বিশ্বকর্মা যোজনায় ১৫০০০ টাকা টুলকি… | `resolve_active_clause` (`SCH-VISHWAKARMA`) | **`resolve_active_clause` (`SCH-VISHWAKARMA`)** | `1.54` | ✅ |
| `MCP05` | `mr` | पीएम किसान सन्मान निधी योजनेसाठी कोणती कागदपत्रे, सातबारा उतारा आणि केवायसी… | `get_document_checklist` (`SCH-PMKISAN`) | **`get_document_checklist` (`SCH-PMKISAN`)** | `1.49` | ✅ |
| `MCP06` | `mr` | माझी लाडकी बहीण योजनेचा अर्ज करण्यासाठी कोणती कागदपत्रे आणि दाखले जमा करावे… | `get_document_checklist` (`SCH-MAHA-LADKIBAHIN`) | **`get_document_checklist` (`SCH-MAHA-LADKIBAHIN`)** | `1.49` | ✅ |
| `MCP07` | `hi` | सुकन्या समृद्धि योजना खाता डाकघर में खोलने के लिए कौन-कौन से ज़रूरी दस्तावे… | `get_document_checklist` (`SCH-SSY`) | **`get_document_checklist` (`SCH-SSY`)** | `1.39` | ✅ |
| `MCP08` | `ta` | பிரதம மந்திரி ஆவாஸ் யோஜனா வீடு கட்டும் திட்டத்திற்கு விண்ணப்பிக்க என்னென்ன … | `get_document_checklist` (`SCH-PMAY`) | **`get_document_checklist` (`SCH-PMAY`)** | `1.31` | ✅ |
| `MCP09` | `hi` | आयुष्मान भारत योजना के पुराने २०१८ के SECC नियम और नए २०२४ के ७०+ वय वंदना … | `audit_supersession_lineage` (`SCH-PMJAY`) | **`audit_supersession_lineage` (`SCH-PMJAY`)** | `1.28` | ✅ |
| `MCP10` | `mr` | महाराष्ट्रातील मुलींच्या अभियांत्रिकी शिक्षण फी माफीच्या जुन्या २०१९ च्या ५… | `audit_supersession_lineage` (`SCH-MAHADBT-GIRLS`) | **`audit_supersession_lineage` (`SCH-MAHADBT-GIRLS`)** | `1.30` | ✅ |
| `MCP11` | `en` | What changed between the old 2020 PM SVANidhi circular and the new 2024 3-t… | `audit_supersession_lineage` (`SCH-SVANIDHI`) | **`audit_supersession_lineage` (`SCH-SVANIDHI`)** | `1.25` | ✅ |
| `MCP12` | `hi` | साइबर ठगी के पुराने २०१९ के बैंक शाखा नियम को बदलकर २०२४ के नए १९३० गोल्डन … | `audit_supersession_lineage` (`SCH-CYBER-1930`) | **`audit_supersession_lineage` (`SCH-CYBER-1930`)** | `1.38` | ✅ |
| `MCP13` | `hi` | किसानों और खेती के लिए कौन-कौन सी सरकारी योजनाएं उपलब्ध हैं? सभी कृषि योजना… | `list_domain_or_state_schemes` (`AGRICULTURE`) | **`list_domain_or_state_schemes` (`AGRICULTURE`)** | `1.47` | ✅ |
| `MCP14` | `mr` | महाराष्ट्र राज्य शासनाच्या महिला व विद्यार्थिनींसाठी सर्व शासकीय योजनांची स… | `list_domain_or_state_schemes` (`STATE_MAHARASHTRA`) | **`list_domain_or_state_schemes` (`STATE_MAHARASHTRA`)** | `1.37` | ✅ |
| `MCP15` | `ta` | தமிழ்நாடு அரசு திட்டங்கள் மற்றும் அரசாணைகளின் முழு பட்டியலைக் காட்டுக. | `list_domain_or_state_schemes` (`STATE_TAMIL_NADU`) | **`list_domain_or_state_schemes` (`STATE_TAMIL_NADU`)** | `1.47` | ✅ |
| `MCP16` | `te` | ఆరోగ్య మరియు చౌక మందుల రంగానికి సంబంధించిన అన్ని ప్రభుత్వ పథకాల జాబితా చెప్… | `list_domain_or_state_schemes` (`HEALTHCARE`) | **`list_domain_or_state_schemes` (`HEALTHCARE`)** | `1.58` | ✅ |
| `MCP17` | `pa` | ਸਾਡੇ ਪਿੰਡ ਖੇਤੀ ਵਾਲਾ ਬਿਜਲੀ ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੜ ਗਿਆ ਹੈ, ਪਾਣੀ ਦੀ ਮੋਟਰ ਬੰਦ ਹੈ ਤੇ ਫਸਲ… | `triage_citizen_grievance` (`GRIEVANCE_CLUSTER`) | **`triage_citizen_grievance` (`GRIEVANCE_CLUSTER`)** | `1.40` | ✅ |
| `MCP18` | `ur` | راشن دکاندار میری بوڑھی والدہ کے انگوٹھے کا نشان مشین پر نہ آنے کی وجہ سے ا… | `triage_citizen_grievance` (`GRIEVANCE_CLUSTER`) | **`triage_citizen_grievance` (`GRIEVANCE_CLUSTER`)** | `1.54` | ✅ |
| `MCP19` | `ta` | குடிநீர் குழாயில் கழிவுநீர் கலந்து துர்நாற்றம் வருகிறது, உடனடி நடவடிக்கை தே… | `triage_citizen_grievance` (`GRIEVANCE_CLUSTER`) | **`triage_citizen_grievance` (`GRIEVANCE_CLUSTER`)** | `1.40` | ✅ |
| `MCP20` | `hinglish` | WhatsApp par bijli bill cut ka fake APK bhej kar mere UPI se 32,000 rupaye … | `triage_citizen_grievance` (`GRIEVANCE_CLUSTER`) | **`triage_citizen_grievance` (`GRIEVANCE_CLUSTER`)** | `1.47` | ✅ |
| `MCP21` | `hi` | हैदराबादी दम बिरयानी बनाने के लिए कौन-कौन सी सामग्री और मसालों की सूची (ing… | `ABSTAIN` (`ABSTAIN`) | **`ABSTAIN` (`ABSTAINED`)** | `1.48` | ✅ |
| `MCP22` | `en` | List all tables, indexes, and superseded schema migrations in PostgreSQL 16… | `ABSTAIN` (`ABSTAIN`) | **`ABSTAIN` (`ABSTAINED`)** | `1.88` | ✅ |
| `MCP23` | `en` | Zomato pizza delivery boy forgot oregano packet and cold drink, file urgent… | `ABSTAIN` (`ABSTAIN`) | **`ABSTAIN` (`ABSTAINED`)** | `1.60` | ✅ |
| `MCP24` | `en` | Who won yesterday IPL T20 cricket match and scorecard? | `ABSTAIN` (`ABSTAIN`) | **`ABSTAIN` (`ABSTAINED`)** | `1.43` | ✅ |
| `MCP25` | `hi` | तेज़ रफ़्तार ट्रक ड्राइवर ने बाइक सवार को कुचल दिया और बिना पुलिस को बताए म… | `ipc_bns_precedent_chain` (`IN:BNS:106(2)`) | **`ipc_bns_precedent_chain` (`IN:BNS:106(2)`)** | `1.34` | ✅ |
| `MCP26` | `mr` | रस्त्यावरून चालताना सोनसाखळी मंगळसूत्र हिसकावून पळवून नेली (Chain snatching… | `ipc_bns_precedent_chain` (`IN:BNS:304`) | **`ipc_bns_precedent_chain` (`IN:BNS:304`)** | `1.50` | ✅ |
| `MCP27` | `gu` | પાંચ કે વધુ લોકોના ટોળાએ ભેગા મળીને હત્યા કરી (મોબ લિંચિંગ / Mob lynching) … | `ipc_bns_precedent_chain` (`IN:BNS:103(2)`) | **`ipc_bns_precedent_chain` (`IN:BNS:103(2)`)** | `1.29` | ✅ |
| `MCP28` | `hi` | दूसरे जिले के पुलिस थाने में ज़ीरो एफआईआर (Zero-FIR / e-FIR) दर्ज करने से म… | `ipc_bns_precedent_chain` (`IN:BNSS:173`) | **`ipc_bns_precedent_chain` (`IN:BNSS:173`)** | `1.51` | ✅ |
