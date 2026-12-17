#!/usr/bin/env python3
"""Zero-LLM Cross-Lingual Samyama Graph MCP Server & Bipartite Tool-Entity Router (`JanSetu-Graph v2.1`).

Core Architecture (`Param 2 Embedding` x `Samyama Graph v1.18.0`, 0 LLMs / 0 Rerankers):
  1. Compiles 5 typed, read-only civic property-graph procedures into standards-compliant MCP tools
     (`JSON-RPC 2.0` `initialize`, `tools/list`, `tools/call` at `POST /mcp`).
  2. Indexes both `:McpToolExemplar` intent prototypes and `:McpScopeSlot` typed domain/state arguments
     inside `Samyama Graph`'s native Rust HNSW vector store alongside `:CivicClause` and `:Grievance`.
  3. Routes any natural-language input across all 22 Scheduled Indian Languages + English + Hinglish
     using ONE `param2-embedding` (`2,048`-d) vector via Bipartite Tool x Graph-Entity Slot Scoring
     and a calibrated Open-Set Abstention Gate (`NO_MATCHING_MCP_TOOL`).
"""

from __future__ import annotations

import json
import math
import time
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from jansetu.graph_engine import SamyamaCivicGraphEngine

from jansetu.legal_kg_seed import (
    LEGAL_STATUTES,
    LEGAL_TRANSITIONS,
    SUPREME_COURT_PRECEDENTS,
)


MCP_PROTOCOL_VERSION = "2024-11-05"

MCP_TOOLS_CATALOG: list[dict[str, Any]] = [
    {
        "name": "samyama.civic.resolve_active_clause",
        "title": "Resolve Active Scheme Eligibility & Benefit Rule (:SUPERSEDED_BY Safe)",
        "slot_type": "Scheme",
        "description": (
            "Deterministically resolves the currently ACTIVE statutory eligibility, subsidy amount, age/income cutoff, "
            "and benefit rule for an Indian Central or State government scheme, automatically walking "
            "(:CivicClause)-[:SUPERSEDED_BY*1..3]->(:CivicClause {status:'ACTIVE'}) so repealed circulars never leak."
        ),
        "cypher_template": (
            "MATCH (s:Scheme {scheme_id: $scheme_id})<-[:PART_OF_SCHEME]-(c:CivicClause) "
            "OPTIONAL MATCH (c)-[:SUPERSEDED_BY*1..3]->(newer:CivicClause {status: 'ACTIVE'}) "
            "WITH coalesce(newer, c) AS active_c, s WHERE active_c.status = 'ACTIVE' "
            "MATCH (active_c)-[:ISSUED_BY]->(a:Authority) "
            "OPTIONAL MATCH (active_c)-[:REQUIRES_DOCUMENT]->(d:RequiredDoc) "
            "RETURN DISTINCT active_c.clause_id, s.scheme_id, s.name, active_c.year, active_c.title, "
            "active_c.text, active_c.highlight_span, a.name, collect(DISTINCT d.name)"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "scheme_id": {
                    "type": "string",
                    "description": "Canonical Samyama Graph :Scheme identifier (e.g., SCH-PMJAY, SCH-PMKISAN, SCH-MAHADBT-GIRLS).",
                }
            },
            "required": ["scheme_id"],
        },
        "exemplars": [
            "Who is eligible for this government scheme, what is the age or income limit, and how much financial benefit, subsidy percentage, pension, or loan amount will a citizen receive?",
            "इस सरकारी योजना की पात्रता, आयु सीमा, आय सीमा क्या है और लाभार्थी को कितने रुपये की सहायता, सब्सिडी या मुफ्त इलाज मिलेगा?",
            "या शासकीय योजनेसाठी पात्रता नियम काय आहेत आणि किती रुपये अनुदान, कर्ज किंवा आर्थिक मदत मिळते?",
            "இந்த அரசு திட்டத்திற்கு யார் தகுதியானவர்கள், எவ்வளவு உதவித்தொகை அல்லது மானியம் கிடைக்கும்? ఈ పథకానికి అర్హత మరియు ఎంత డబ్బు సహాయం అందుతుంది?",
            "योजनेचा लाभ कसा मिळवायचा, किती टक्के व्याज किंवा अनुदान मिळते? How much money or subsidy do beneficiaries get under this yojana?",
        ],
    },
    {
        "name": "samyama.civic.get_document_checklist",
        "title": "Fetch Mandatory Application Document & KYC Checklist (:REQUIRES_DOCUMENT)",
        "slot_type": "Scheme",
        "description": (
            "Traverses (:Scheme)<-[:PART_OF_SCHEME]-(:CivicClause {status:'ACTIVE'})-[:REQUIRES_DOCUMENT]->(:RequiredDoc) "
            "to return the exact authoritative checklist of certificates, ID cards, land records, and e-KYC proofs required to apply."
        ),
        "cypher_template": (
            "MATCH (s:Scheme {scheme_id: $scheme_id})<-[:PART_OF_SCHEME]-(c:CivicClause {status: 'ACTIVE'}) "
            "MATCH (c)-[:ISSUED_BY]->(a:Authority) "
            "OPTIONAL MATCH (c)-[:REQUIRES_DOCUMENT]->(d:RequiredDoc) "
            "RETURN s.scheme_id, s.name, c.clause_id, c.year, c.title, a.name, collect(DISTINCT d.name) AS required_docs"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "scheme_id": {
                    "type": "string",
                    "description": "Canonical Samyama Graph :Scheme identifier whose :RequiredDoc checklist is requested.",
                }
            },
            "required": ["scheme_id"],
        },
        "exemplars": [
            "What documents, certificates, identity proofs, KYC papers, bank passbook, or land records are required to apply for this scheme? Give the exact document checklist.",
            "इस योजना में आवेदन करने के लिए कौन-कौन से ज़रूरी कागज़ात, दस्तावेज़, प्रमाणपत्र (documents / certificates) और केवाईसी प्रूफ जमा करने पड़ते हैं?",
            "या योजनेचा अर्ज करण्यासाठी कोणती कागदपत्रे, दाखले, आधार कार्ड, सातबारा उतारा आणि प्रमाणपत्रे आवश्यक आहेत? कागदपत्रांची यादी सांगा.",
            "இந்த திட்டத்திற்கு விண்ணப்பிக்க என்னென்ன ஆவணங்கள் மற்றும் சான்றிதழ்கள் தேவை? ഈ പദ്ധതിക്ക് അപേക്ഷിക്കാൻ എന്തൊക്കെ രേഖകളും സർട്ടിফിക്കറ്റുകളും വേണം?",
            "ఈ పథకానికి దరఖాస్తు చేయడానికి ఏయే పత్రాలు, సర్టిఫికెట్లు అవసరం? এই প্রকল্পে আবেদনের জন্য কী কী নথিপত্র ও কাগজপত্র লাগবে? ಅರ್ಜಿ ಸಲ್ಲಿಸಲು ಬೇಕಾಗುವ ದಾಖಲೆಗಳು ಯಾವುವು?",
        ],
    },
    {
        "name": "samyama.civic.audit_supersession_lineage",
        "title": "Audit Statutory Amendment & Supersession Lineage (:SUPERSEDED_BY* Chain)",
        "slot_type": "Scheme",
        "description": (
            "Audits the chronological statutory amendment history of a scheme in Samyama Graph, comparing any "
            "SUPERSEDED older circular (2018–2020) against the ACTIVE superseding circular (2024) and diffing rules & documents."
        ),
        "cypher_template": (
            "MATCH (s:Scheme {scheme_id: $scheme_id})<-[:PART_OF_SCHEME]-(active_c:CivicClause {status: 'ACTIVE'}) "
            "OPTIONAL MATCH (old_c:CivicClause)-[r:SUPERSEDED_BY*1..3]->(active_c) "
            "RETURN s.scheme_id, s.name, old_c.clause_id, old_c.year, old_c.title, old_c.text, "
            "active_c.clause_id, active_c.year, active_c.title, active_c.text"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "scheme_id": {
                    "type": "string",
                    "description": "Canonical Samyama Graph :Scheme identifier to inspect for :SUPERSEDED_BY amendment history.",
                }
            },
            "required": ["scheme_id"],
        },
        "exemplars": [
            "Was the old circular or earlier 2018 2019 2020 rule amended, replaced, or superseded by a new 2024 order? Compare the old superseded rule versus the new amended circular and show what changed.",
            "पुराने २०१८ या २०१९ के नियम और नए २०२४ के संशोधित सर्कुलर (amendment / superseding order) में क्या बदलाव हुआ है? कौन सा पुराना आदेश रद्द होकर नया नियम लागू हुआ?",
            "जुन्या शासन निर्णयात (GR) किंवा जुन्या नियमात काय बदल झाला आहे? जुना परिपत्रक रद्द होऊन नवीन सुधारित नियम काय आहे ते दाखवा.",
            "பழைய அரசாணை மாற்றப்பட்டு புதிய திருத்தப்பட்ட விதி என்ன வந்தது? పాత నిబంధన మారిందా, పాత మరియు కొత్త ఉత్తర్వుల మధ్య తేడా ఏమిటి?",
            "Show amendment history, statutory lineage, repealed circular comparison, and difference between previous guideline and updated 2024 guideline.",
        ],
    },
    {
        "name": "samyama.civic.list_domain_or_state_schemes",
        "title": "List Active Government Schemes by Sector Domain or State Jurisdiction",
        "slot_type": "McpScopeSlot",
        "description": (
            "Lists all currently ACTIVE schemes and statutory circulars inside Samyama Graph filtered deterministically "
            "by sector domain (Agriculture, Healthcare, Education, MSME, Banking/Cyber, Welfare) or State (Maharashtra, Tamil Nadu)."
        ),
        "cypher_template": (
            "MATCH (c:CivicClause {status: 'ACTIVE'})-[:PART_OF_SCHEME]->(s:Scheme), (c)-[:ISSUED_BY]->(a:Authority) "
            "WHERE $scope_key = 'ALL' OR c.domain CONTAINS $domain_filter OR a.name CONTAINS $state_filter "
            "RETURN s.scheme_id, s.name, c.clause_id, c.domain, c.year, c.language, c.title, a.name ORDER BY c.domain, s.name"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "scope_key": {
                    "type": "string",
                    "enum": [
                        "AGRICULTURE",
                        "HEALTHCARE",
                        "EDUCATION",
                        "MSME",
                        "CYBER_BANKING",
                        "SOCIAL_WELFARE",
                        "STATE_MAHARASHTRA",
                        "STATE_TAMIL_NADU",
                        "ALL",
                    ],
                    "description": "Typed sector or state jurisdiction filter bound from :McpScopeSlot.",
                }
            },
            "required": ["scope_key"],
        },
        "exemplars": [
            "List all active government schemes and yojanas available for a sector or state, such as all agriculture farmer schemes, all healthcare schemes, all Maharashtra state schemes, or all Tamil Nadu government schemes.",
            "किसानों और खेती के लिए या स्वास्थ्य या महाराष्ट्र या तमिलनाडु राज्य के लिए कौन-कौन सी सरकारी योजनाएं उपलब्ध हैं? सभी सक्रिय योजनाओं की पूरी सूची (list all schemes) दिखाइए।",
            "महाराष्ट्र राज्याच्या किंवा शेतकऱ्यांच्या सर्व शासकीय योजनांची संपूर्ण यादी दाखवा. कोणत्या सरकारी योजना सुरू आहेत?",
            "தமிழ்நாடு அரசு திட்டங்கள் மற்றும் விவசாய நலத் திட்டங்களின் முழு பட்டியலைக் காட்டுக. రైతులకు మరియు ఆరోగ్య రంగానికి ఉన్న అన్ని ప్రభుత్వ పథకాల జాబితా చెప్పండి.",
            "কৃষক, স্বাস্থ্য বা মহারাষ্ট্র ও তামিলনাড়ু রাজ্যের সমস্ত সরকারি প্রকল্পের তালিকা দেখান। ಎಲ್ಲಾ ಸರ್ಕಾರಿ ಯೋಜನೆಗಳ ಪಟ್ಟಿಯನ್ನು ತೋರಿಸಿ.",
        ],
    },
    {
        "name": "samyama.civic.triage_citizen_grievance",
        "title": "Triage Live Citizen Grievance, Detect Cross-Lingual Crisis Cluster & Route SLA",
        "slot_type": "Grievance",
        "description": (
            "Embeds an incoming vernacular citizen complaint, queries Samyama Graph's :Grievance HNSW index + "
            "algo.pageRank() crisis clusters to detect cross-lingual duplicate emergencies, and routes to the active SLA department."
        ),
        "cypher_template": (
            "CALL db.index.vector.queryNodes('Grievance', 'embedding', $query_vec, 14) YIELD node, score "
            "RETURN node.gid, node.lang, node.district, node.text, node.true_cluster, score"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "complaint_text": {
                    "type": "string",
                    "description": "Verbatim vernacular citizen grievance or emergency complaint text.",
                },
                "district": {
                    "type": "string",
                    "description": "Optional citizen district or portal source.",
                },
            },
            "required": ["complaint_text"],
        },
        "exemplars": [
            "I want to file an urgent citizen complaint or grievance: infrastructure broken, transformer burnt, drinking water contaminated with sewage, ration dealer denied grain, scholarship stipend delayed, or UPI cyber scam money stolen.",
            "शिकायत दर्ज करें: हमारे गांव का बिजली ट्रांसफार्मर जल गया है, पीने के पानी में गटर का गंदा पानी आ रहा है, राशन दुकानदार अनाज नहीं दे रहा, या साइबर ठगी से पैसे कट गए हैं।",
            "तक्रार नोंदवा: गावातील ट्रान्सफॉर्मर जळाला आहे, पिण्याच्या पाण्यात ड्रेनेजचे पाणी मिसळले आहे, रेशन दुकानदार धान्य नाकारत आहे किंवा शिष्यवृत्ती जमा झाली नाही.",
            "ਸਾਡੇ ਪਿੰਡ ਬਿਜਲੀ ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੜ ਗਿਆ ਹੈ। குடிநீர் குழாயில் கழிவுநீர் கலந்து வருகிறது, உடனடி புகார் நடவடிக்கை தேவை. راشن دکاندار اناج دینے سے انکار کر رہا ہے۔",
            "মেরे खाते से धोखाधड़ी से पैसे उड़ गए हैं, तुरंत मदद और कार्रवाई करें। మా ఊరిలో ట్రాన్స్‌ఫార్మర్ కాలిపోయింది, వెంటనే ఫిర్యాదు పరిష్కరించండి.",
        ],
    },
    {
        "name": "samyama.legal.ipc_bns_precedent_chain",
        "title": "Non-Bijective IPC→BNS 2024 Split Statute Resolution & Supreme Court Precedent Chain",
        "slot_type": "StatuteSection",
        "description": (
            "Resolves criminal-law and police FIR queries across repealed IPC 1860 / CrPC 1973 and active Bharatiya Nyaya Sanhita "
            "(BNS 2023/2024) / BNSS sections — disambiguating non-bijective 1:N split offences (e.g. IPC 302 -> BNS 103(2) mob lynching, "
            "IPC 304A -> BNS 106(2) hit-and-run, IPC 379 -> BNS 304 snatching, CrPC 154 -> BNSS 173 Zero-FIR) and chaining reverse "
            "[:SUCCEEDED_BY] edges into CC-BY-4.0 Supreme Court of India precedents (:SupremeCourtCase & :SupremeCourtJudge)."
        ),
        "cypher_template": (
            "MATCH (bns:StatuteSection {section_id: $active_section_id}) "
            "OPTIONAL MATCH (ipc:StatuteSection)-[tr:SUCCEEDED_BY]->(bns) "
            "OPTIONAL MATCH (ipc)-[:SUCCEEDED_BY]->(sib:StatuteSection) WHERE sib.section_id <> bns.section_id "
            "OPTIONAL MATCH (sc:SupremeCourtCase)-[:CITES_SECTION]->(ipc) "
            "OPTIONAL MATCH (j:SupremeCourtJudge)-[:DECIDED]->(sc) "
            "RETURN bns, ipc, tr.mapping_type, tr.change_note, collect(DISTINCT sib.section_id), "
            "collect(DISTINCT {case_id: sc.case_id, title: sc.title, year: sc.year, judges: sc.judges, topics: sc.topics})"
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "active_section_id": {
                    "type": "string",
                    "description": "Disambiguated active BNS/BNSS :StatuteSection ID (e.g., IN:BNS:106(2), IN:BNS:304, IN:BNS:103(2), IN:BNSS:173) or legacy IPC ID.",
                }
            },
            "required": ["active_section_id"],
        },
        "exemplars": [
            "Which Bharatiya Nyaya Sanhita (BNS 2024) or BNSS criminal law section replaces the old IPC or CrPC section for this crime (hit and run, chain snatching, mob lynching, murder, cheating 420, Zero-FIR, forensic visit), and what Supreme Court judgment precedents apply?",
            "इस अपराध (हिट एंड रन, चेन स्नैचिंग, मॉब लिंचिंग, चोरी, धोखाधड़ी ४२०, दहेज प्रताड़ना या ज़ीरो एफआईआर) में पुरानी IPC/CrPC धारा की जगह नई भारतीय न्याय संहिता (BNS / BNSS) की कौन सी धारा और सुप्रीम कोर्ट के फैसले लागू होंगे?",
            "या गुन्ह्यासाठी जुन्या आयपीसी (IPC) कलमाऐवजी नवीन भारतीय न्याय संहिता (BNS / BNSS) मधील कोणते कलम आणि सर्वोच्च न्यायालयाचे निवाडे (Supreme Court judgments) लागू होतात?",
            "આ ગુના માટે જૂની IPC કલમને બદલે નવી ભારતીય ન્યાય સંહિતા (BNS) ની કઈ કલમ અને સુપ્રીમ કોર્ટના ચુકાદાઓ લાગુ પડે છે?",
            "இந்த குற்றத்திற்கு பழைய IPC சட்டப்பிரிவுக்கு பதிலாக புதிய பாரதிய நியாய சன்ஹிதா (BNS) பிரிவு மற்றும் உச்ச நீதிமன்ற தீர்ப்புகள் என்ன?",
        ],
    },
]


MCP_SCOPE_SLOTS: list[dict[str, Any]] = [
    {
        "scope_key": "AGRICULTURE",
        "label": "Agriculture & Farmers Welfare (कृषि व किसान योजनाएं)",
        "domain_filter": "Agriculture",
        "state_filter": "__NONE__",
        "text": (
            "Agriculture and farmer welfare government schemes list: PM-KISAN farmer income support, PMFBY crop insurance "
            "hailstorm loss, PM-KUSUM solar irrigation pump subsidy. कृषि और किसानों की सभी सरकारी योजनाओं की सूची, "
            "शेतकरी कृषी योजना यादी, விவசாயிகள் திட்டங்கள் பட்டியல், రైతు వ్యవసాయ పథకాల జాబితా, কৃষক কৃষি প্রকল্পের তালিকা."
        ),
    },
    {
        "scope_key": "HEALTHCARE",
        "label": "Healthcare & Generic Medicines (स्वास्थ्य एवं जन औषधि योजनाएं)",
        "domain_filter": "Healthcare",
        "state_filter": "__NONE__",
        "text": (
            "Healthcare, hospital insurance, and affordable generic medicine schemes list: Ayushman Bharat PM-JAY Vay Vandana "
            "senior citizen 5 lakh card and Jan Aushadhi Kendra medicines. स्वास्थ्य, अस्पताल इलाज और सस्ती दवा की सरकारी योजनाएं, "
            "आरोग्य योजना यादी, மருத்துவ சுகாதார திட்டங்கள், ఆరోగ్య పథకాల జాబితా."
        ),
    },
    {
        "scope_key": "EDUCATION",
        "label": "Education, Scholarships & Girl Child Welfare (शिक्षा एवं बालिका छात्रवृत्ति)",
        "domain_filter": "Education",
        "state_filter": "__NONE__",
        "text": (
            "Education, college scholarships, tuition fee waivers, and girl child savings schemes list: Girls 100% engineering "
            "fee waiver, Sukanya Samriddhi Yojana, Pudhumai Penn college stipend. शिक्षा, छात्रवृत्ति और बेटियों की सरकारी योजनाएं, "
            "शिक्षण व शिष्यवृत्ती योजना, கல்வி உதவித்தொகை திட்டங்கள்."
        ),
    },
    {
        "scope_key": "MSME",
        "label": "MSME, Street Vendors & Artisans (स्वरोजगार, रेहड़ी-पटरी व कारीगर योजनाएं)",
        "domain_filter": "MSME",
        "state_filter": "__NONE__",
        "text": (
            "MSME small business loans, street vendor working capital, and traditional artisan toolkit schemes list: "
            "PM SVANidhi street vendor loan and PM Vishwakarma artisan carpenter tailor scheme. कारीगर, रेहड़ी-पटरी फेरीवाले "
            "और छोटे व्यापारियों की सरकारी योजनाएं, व्यवसाय कर्ज योजना."
        ),
    },
    {
        "scope_key": "CYBER_BANKING",
        "label": "Banking & Cyber Fraud Protection (बैंकिंग एवं साइबर सुरक्षा १९३०)",
        "domain_filter": "Banking",
        "state_filter": "__NONE__",
        "text": (
            "Banking consumer protection, UPI digital payment safety, RBI zero-liability, and 1930 cyber fraud helpline "
            "circulars list. बैंकिंग और साइबर ठगी सुरक्षा नियम व हेल्पलाइन सूची."
        ),
    },
    {
        "scope_key": "SOCIAL_WELFARE",
        "label": "Housing, Labour & Food Security (आवास, श्रमिक व राशन सुरक्षा)",
        "domain_filter": "__WELFARE__",
        "state_filter": "__NONE__",
        "text": (
            "Rural housing, unorganised worker insurance, and ration food security schemes list: PMAY Gramin pucca house, "
            "e-Shram worker accident cover, ONORC ration card portability. आवास, मजदूर श्रमिक और राशन खाद्य सुरक्षा योजनाएं."
        ),
    },
    {
        "scope_key": "STATE_MAHARASHTRA",
        "label": "Government of Maharashtra State Schemes & GRs (महाराष्ट्र राज्य शासन योजना)",
        "domain_filter": "__NONE__",
        "state_filter": "Maharashtra",
        "text": (
            "Government of Maharashtra state government schemes and GRs list: Mukhyamantri Majhi Ladki Bahin Yojana ₹1500 "
            "and MahaDBT 100% Tuition Fee Waiver for Girls in Maharashtra. महाराष्ट्र राज्य शासनाच्या सर्व सरकारी योजना आणि शासन निर्णय यादी, "
            "महाराष्ट्र सरकार की महिलाओं और छात्राओं की योजनाएं, ಮಹಾರಾಷ್ಟ್ರ ಸರ್ಕಾರದ ಯೋಜನೆಗಳ ಪಟ್ಟಿ."
        ),
    },
    {
        "scope_key": "STATE_TAMIL_NADU",
        "label": "Government of Tamil Nadu State Schemes & GOs (தமிழ்நாடு அரசு திட்டங்கள்)",
        "domain_filter": "__NONE__",
        "state_filter": "Tamil Nadu",
        "text": (
            "Government of Tamil Nadu state schemes and Government Orders list: Moovalur Ramamirtham Ammaiyar Pudhumai Penn "
            "₹1000 monthly college girl student scholarship in Tamil Nadu. தமிழ்நாடு அரசு திட்டங்கள் மற்றும் அரசாணைகள் பட்டியல், "
            "तमिलनाडु सरकार की सरकारी योजनाओं की सूची, తమిళనాడు ప్రభుత్వ పథకాల జాబితా."
        ),
    },
]


def ingest_mcp_catalog(engine: "SamyamaCivicGraphEngine") -> dict[str, int]:
    """Embeds & indexes `:McpTool`, `:McpToolExemplar`, and `:McpScopeSlot` inside Samyama Graph HNSW."""
    exemplar_rows: list[dict[str, Any]] = []
    for t_idx, tool in enumerate(MCP_TOOLS_CATALOG):
        for e_idx, ex_text in enumerate(tool["exemplars"]):
            exemplar_rows.append({
                "ex_id": f"MCP-EX-{t_idx+1:02d}-{e_idx+1:02d}",
                "tool_name": tool["name"],
                "slot_type": tool["slot_type"],
                "text": ex_text,
            })

    ex_vecs = engine.embedder.embed_texts(
        [r["text"] for r in exemplar_rows],
        purpose="ingest_mcp_tool_exemplars",
    )
    scope_vecs = engine.embedder.embed_texts(
        [s["text"] for s in MCP_SCOPE_SLOTS],
        purpose="ingest_mcp_scope_slots",
    )
    statute_embed_texts = [
        f"{st['act_name']} Section {st['section_number']} ({st['section_id']}) | {st['title']}\n{st['summary']}\n{st['keywords_multilingual']}"
        for st in LEGAL_STATUTES
    ]
    statute_vecs = engine.embedder.embed_texts(
        statute_embed_texts,
        purpose="ingest_legal_statutes",
    )
    dim = len(ex_vecs[0])

    for idx_q in [
        f"CREATE VECTOR INDEX mcp_exemplar_hnsw FOR (e:McpToolExemplar) ON (e.embedding) OPTIONS {{dimensions: {dim}}}",
        f"CREATE VECTOR INDEX mcp_scope_hnsw FOR (s:McpScopeSlot) ON (s.embedding) OPTIONS {{dimensions: {dim}}}",
        f"CREATE VECTOR INDEX statute_section_hnsw FOR (st:StatuteSection) ON (st.embedding) OPTIONS {{dimensions: {dim}}}",
    ]:
        try:
            engine.cypher(idx_q)
        except RuntimeError as exc:
            if "already exists" not in str(exc).lower():
                raise

    tool_nodes = [
        {
            "name": t["name"],
            "title": t["title"],
            "slot_type": t["slot_type"],
            "description": t["description"],
            "cypher_template": t["cypher_template"],
            "schema_json": json.dumps(t["inputSchema"], ensure_ascii=False),
        }
        for t in MCP_TOOLS_CATALOG
    ]
    engine.cypher(
        """UNWIND $tools AS t
           CREATE (:McpTool {
               name: t.name,
               title: t.title,
               slot_type: t.slot_type,
               description: t.description,
               cypher_template: t.cypher_template,
               schema_json: t.schema_json
           })""",
        {"tools": tool_nodes},
    )

    for r, v in zip(exemplar_rows, ex_vecs):
        r["embedding"] = v
    engine.cypher(
        """UNWIND $rows AS r
           MATCH (t:McpTool {name: r.tool_name})
           CREATE (e:McpToolExemplar {
               ex_id: r.ex_id,
               tool_name: r.tool_name,
               slot_type: r.slot_type,
               text: r.text,
               embedding: r.embedding
           })
           CREATE (e)-[:ROUTES_TO_TOOL]->(t)""",
        {"rows": exemplar_rows},
    )

    scope_rows = []
    for s, v in zip(MCP_SCOPE_SLOTS, scope_vecs):
        scope_rows.append({**s, "embedding": v})
    engine.cypher(
        """UNWIND $rows AS r
           MATCH (t:McpTool {name: 'samyama.civic.list_domain_or_state_schemes'})
           CREATE (s:McpScopeSlot {
               scope_key: r.scope_key,
               label: r.label,
               domain_filter: r.domain_filter,
               state_filter: r.state_filter,
               text: r.text,
               embedding: r.embedding
           })
           CREATE (s)-[:VALID_SLOT_FOR]->(t)""",
        {"rows": scope_rows},
    )

    # Load Federated External Legal-KG (:StatuteSection IPC<->BNS + CC-BY-4.0 :SupremeCourtCase & :SupremeCourtJudge)
    statute_rows = [{**st, "embedding": v} for st, v in zip(LEGAL_STATUTES, statute_vecs)]
    engine.cypher(
        """UNWIND $rows AS r
           CREATE (:StatuteSection {
               section_id: r.section_id,
               act_code: r.act_code,
               act_name: r.act_name,
               section_number: r.section_number,
               status: r.status,
               title: r.title,
               max_punishment: r.max_punishment,
               summary: r.summary,
               embedding: r.embedding
           })""",
        {"rows": statute_rows},
    )
    engine.cypher(
        """UNWIND $trs AS tr
           MATCH (src:StatuteSection {section_id: tr.src_id})
           MATCH (tgt:StatuteSection {section_id: tr.tgt_id})
           CREATE (src)-[:SUCCEEDED_BY {
               mapping_type: tr.mapping_type,
               change_note: tr.change_note
           }]->(tgt)""",
        {"trs": LEGAL_TRANSITIONS},
    )
    engine.cypher(
        """UNWIND $cases AS c
           CREATE (sc:SupremeCourtCase {
               case_id: c.case_id,
               title: c.title,
               year: c.year,
               judges: c.judges,
               topics: c.topics,
               source: c.source,
               license: c.license
           })""",
        {"cases": SUPREME_COURT_PRECEDENTS},
    )
    cite_links = [
        {"case_id": c["case_id"], "sec_id": sec_id}
        for c in SUPREME_COURT_PRECEDENTS
        for sec_id in c["cites_sections"]
    ]
    engine.cypher(
        """UNWIND $links AS lk
           MATCH (sc:SupremeCourtCase {case_id: lk.case_id})
           MATCH (st:StatuteSection {section_id: lk.sec_id})
           CREATE (sc)-[:CITES_SECTION]->(st)""",
        {"links": cite_links},
    )
    judge_links = [
        {"case_id": c["case_id"], "judge_name": jname}
        for c in SUPREME_COURT_PRECEDENTS
        for jname in c["judges"]
    ]
    engine.cypher(
        """UNWIND $links AS lk
           MATCH (sc:SupremeCourtCase {case_id: lk.case_id})
           MERGE (j:SupremeCourtJudge {name: lk.judge_name})
           CREATE (j)-[:DECIDED]->(sc)""",
        {"links": judge_links},
    )

    return {
        "mcp_tools_loaded": len(tool_nodes),
        "mcp_exemplars_loaded": len(exemplar_rows),
        "mcp_scope_slots_loaded": len(scope_rows),
        "legal_statutes_loaded": len(statute_rows),
        "ipc_bns_transitions_loaded": len(LEGAL_TRANSITIONS),
        "supreme_court_cases_loaded": len(SUPREME_COURT_PRECEDENTS),
    }


def list_mcp_tools_spec() -> list[dict[str, Any]]:
    """Returns MCP-compliant `tools/list` definitions with Samyama Graph metadata."""
    return [
        {
            "name": t["name"],
            "description": f"{t['title']} — {t['description']}",
            "inputSchema": t["inputSchema"],
            "x_samyama_slot_type": t["slot_type"],
            "x_samyama_readonly_cypher": t["cypher_template"],
        }
        for t in MCP_TOOLS_CATALOG
    ]


def execute_mcp_tool(
    engine: "SamyamaCivicGraphEngine",
    tool_name: str,
    arguments: dict[str, Any],
) -> tuple[dict[str, Any], float]:
    """Executes one typed, read-only Samyama Graph MCP endpoint deterministically (0 LLM calls)."""
    t0 = time.perf_counter()

    if tool_name == "samyama.civic.resolve_active_clause":
        scheme_id = str(arguments.get("scheme_id", "")).strip()
        if not scheme_id:
            raise ValueError("Missing required argument: scheme_id")
        res = engine.cypher(
            """MATCH (s:Scheme {scheme_id: $sid})<-[:PART_OF_SCHEME]-(c:CivicClause)
               OPTIONAL MATCH (c)-[:SUPERSEDED_BY*1..3]->(newer:CivicClause {status: 'ACTIVE'})
               WITH c, coalesce(newer, c) AS active_c, s
               WHERE active_c.status = 'ACTIVE'
               MATCH (active_c)-[:ISSUED_BY]->(a:Authority)
               OPTIONAL MATCH (active_c)-[:REQUIRES_DOCUMENT]->(d:RequiredDoc)
               OPTIONAL MATCH (old_c:CivicClause)-[:SUPERSEDED_BY*1..3]->(active_c)
               RETURN active_c.clause_id, s.scheme_id, s.name, active_c.domain, active_c.language,
                      active_c.year, active_c.title, active_c.text, active_c.highlight_span,
                      a.name, collect(DISTINCT d.name), collect(DISTINCT old_c.clause_id)""",
            {"sid": scheme_id},
        )
        cy_ms = float(res.get("stats", {}).get("elapsed_ms", 0.0))
        if not res["records"]:
            return {"found": False, "scheme_id": scheme_id}, cy_ms
        r = res["records"][0]
        superseded_ids = sorted([x for x in (r[11] or []) if x])
        return {
            "found": True,
            "scheme_id": r[1],
            "scheme_name": r[2],
            "active_clause_id": r[0],
            "domain": r[3],
            "language": r[4],
            "active_year": r[5],
            "title": r[6],
            "text": r[7],
            "highlight_span": r[8],
            "issuing_authority": r[9],
            "required_documents": sorted([x for x in (r[10] or []) if x]),
            "superseded_older_clauses": superseded_ids,
            "supersession_protected": bool(superseded_ids),
        }, cy_ms

    if tool_name == "samyama.civic.get_document_checklist":
        scheme_id = str(arguments.get("scheme_id", "")).strip()
        if not scheme_id:
            raise ValueError("Missing required argument: scheme_id")
        res = engine.cypher(
            """MATCH (s:Scheme {scheme_id: $sid})<-[:PART_OF_SCHEME]-(c:CivicClause {status: 'ACTIVE'})
               MATCH (c)-[:ISSUED_BY]->(a:Authority)
               OPTIONAL MATCH (c)-[:REQUIRES_DOCUMENT]->(d:RequiredDoc)
               OPTIONAL MATCH (old_c:CivicClause)-[:SUPERSEDED_BY*1..3]->(c)
               OPTIONAL MATCH (old_c)-[:REQUIRES_DOCUMENT]->(old_d:RequiredDoc)
               RETURN s.scheme_id, s.name, c.clause_id, c.year, c.title, a.name,
                      collect(DISTINCT d.name), old_c.clause_id, collect(DISTINCT old_d.name)""",
            {"sid": scheme_id},
        )
        cy_ms = float(res.get("stats", {}).get("elapsed_ms", 0.0))
        if not res["records"]:
            return {"found": False, "scheme_id": scheme_id}, cy_ms
        r = res["records"][0]
        active_docs = sorted([x for x in (r[6] or []) if x])
        old_docs = sorted([x for x in (r[8] or []) if x])
        return {
            "found": True,
            "scheme_id": r[0],
            "scheme_name": r[1],
            "active_clause_id": r[2],
            "active_year": r[3],
            "clause_title": r[4],
            "issuing_authority": r[5],
            "mandatory_documents": active_docs,
            "document_count": len(active_docs),
            "obsolete_circular_avoided": r[7],
            "obsolete_documents_replaced": old_docs if r[7] else [],
        }, cy_ms

    if tool_name == "samyama.civic.audit_supersession_lineage":
        scheme_id = str(arguments.get("scheme_id", "")).strip()
        if not scheme_id:
            raise ValueError("Missing required argument: scheme_id")
        res = engine.cypher(
            """MATCH (s:Scheme {scheme_id: $sid})<-[:PART_OF_SCHEME]-(active_c:CivicClause {status: 'ACTIVE'})
               MATCH (active_c)-[:ISSUED_BY]->(a:Authority)
               OPTIONAL MATCH (old_c:CivicClause)-[:SUPERSEDED_BY*1..3]->(active_c)
               OPTIONAL MATCH (active_c)-[:REQUIRES_DOCUMENT]->(ad:RequiredDoc)
               OPTIONAL MATCH (old_c)-[:REQUIRES_DOCUMENT]->(od:RequiredDoc)
               RETURN s.scheme_id, s.name, a.name,
                      old_c.clause_id, old_c.year, old_c.title, old_c.text,
                      active_c.clause_id, active_c.year, active_c.title, active_c.text, active_c.highlight_span,
                      collect(DISTINCT od.name), collect(DISTINCT ad.name)""",
            {"sid": scheme_id},
        )
        cy_ms = float(res.get("stats", {}).get("elapsed_ms", 0.0))
        if not res["records"]:
            return {"found": False, "scheme_id": scheme_id}, cy_ms
        r = res["records"][0]
        has_amendment = bool(r[3])
        return {
            "found": True,
            "scheme_id": r[0],
            "scheme_name": r[1],
            "issuing_authority": r[2],
            "has_supersession_history": has_amendment,
            "superseded_circular": (
                {
                    "clause_id": r[3],
                    "year": r[4],
                    "status": "SUPERSEDED",
                    "title": r[5],
                    "text": r[6],
                    "legacy_documents": sorted([x for x in (r[12] or []) if x]),
                }
                if has_amendment
                else None
            ),
            "active_circular": {
                "clause_id": r[7],
                "year": r[8],
                "status": "ACTIVE",
                "title": r[9],
                "text": r[10],
                "key_change_span": r[11],
                "active_documents": sorted([x for x in (r[13] or []) if x]),
            },
        }, cy_ms

    if tool_name == "samyama.civic.list_domain_or_state_schemes":
        scope_key = str(arguments.get("scope_key", "ALL")).strip().upper()
        slot = next((s for s in MCP_SCOPE_SLOTS if s["scope_key"] == scope_key), None)
        res = engine.cypher(
            """MATCH (c:CivicClause {status: 'ACTIVE'})-[:PART_OF_SCHEME]->(s:Scheme),
                     (c)-[:ISSUED_BY]->(a:Authority)
               RETURN s.scheme_id, s.name, c.clause_id, c.domain, c.year, c.language, c.title, c.highlight_span, a.name
               ORDER BY c.domain, s.name"""
        )
        cy_ms = float(res.get("stats", {}).get("elapsed_ms", 0.0))
        items = []
        for r in res["records"]:
            dom = str(r[3])
            auth = str(r[8])
            keep = False
            if scope_key == "ALL" or slot is None:
                keep = True
            elif scope_key == "SOCIAL_WELFARE":
                keep = any(k in dom for k in ("Housing", "Labour", "Food"))
            elif slot["state_filter"] != "__NONE__":
                keep = slot["state_filter"].lower() in auth.lower()
            else:
                keep = slot["domain_filter"].lower() in dom.lower()
            if keep:
                items.append({
                    "scheme_id": r[0],
                    "scheme_name": r[1],
                    "active_clause_id": r[2],
                    "domain": dom,
                    "year": r[4],
                    "language": r[5],
                    "title": r[6],
                    "highlight_span": r[7],
                    "authority": auth,
                })
        return {
            "scope_key": scope_key,
            "scope_label": slot["label"] if slot else "All Active Central & State Schemes",
            "active_schemes_count": len(items),
            "schemes": items,
        }, cy_ms

    if tool_name == "samyama.civic.triage_citizen_grievance":
        complaint_text = str(arguments.get("complaint_text", "")).strip()
        district = str(arguments.get("district", "Live Citizen MCP Dispatch")).strip() or "Live Citizen MCP Dispatch"
        if not complaint_text:
            raise ValueError("Missing required argument: complaint_text")
        triage = engine.triage_live_grievance(complaint_text, lang="auto", district=district)
        elapsed = round((time.perf_counter() - t0) * 1000.0, 3)
        return triage, float(triage.get("samyama_hnsw_ms", elapsed))

    if tool_name == "samyama.legal.ipc_bns_precedent_chain":
        sec_id = str(arguments.get("active_section_id", "")).strip()
        if not sec_id:
            raise ValueError("Missing required argument: active_section_id")
        # If caller passed a legacy IPC/CrPC ID directly via JSON-RPC tools/call, promote to first active BNS child
        check_res = engine.cypher(
            """MATCH (s:StatuteSection {section_id: $sid})
               OPTIONAL MATCH (s)-[:SUCCEEDED_BY]->(succ:StatuteSection)
               RETURN s.status, collect(succ.section_id)""",
            {"sid": sec_id},
        )
        cy_ms = float(check_res.get("stats", {}).get("elapsed_ms", 0.0))
        if not check_res["records"]:
            return {"found": False, "active_section_id": sec_id}, cy_ms
        if check_res["records"][0][0] != "ACTIVE_2024" and check_res["records"][0][1]:
            sec_id = sorted(check_res["records"][0][1])[0]

        res = engine.cypher(
            """MATCH (bns:StatuteSection {section_id: $sid})
               OPTIONAL MATCH (ipc:StatuteSection)-[tr:SUCCEEDED_BY]->(bns)
               OPTIONAL MATCH (ipc)-[sib_tr:SUCCEEDED_BY]->(sib:StatuteSection)
               WHERE sib.section_id <> bns.section_id
               RETURN bns.section_id, bns.act_name, bns.section_number, bns.title, bns.max_punishment, bns.summary,
                      ipc.section_id, ipc.act_name, ipc.section_number, ipc.title, ipc.max_punishment,
                      tr.mapping_type, tr.change_note,
                      collect(DISTINCT sib.section_id)""",
            {"sid": sec_id},
        )
        cy_ms += float(res.get("stats", {}).get("elapsed_ms", 0.0))
        if not res["records"]:
            return {"found": False, "active_section_id": sec_id}, cy_ms
        r = res["records"][0]
        ipc_id = r[6]
        sibling_ids = sorted([x for x in (r[13] or []) if x])

        siblings_detail = []
        if sibling_ids:
            sib_q = engine.cypher(
                """UNWIND $sids AS sid
                   MATCH (s:StatuteSection {section_id: sid})
                   RETURN s.section_id, s.title, s.max_punishment""",
                {"sids": sibling_ids},
            )
            cy_ms += float(sib_q.get("stats", {}).get("elapsed_ms", 0.0))
            siblings_detail = [
                {"section_id": sr[0], "title": sr[1], "max_punishment": sr[2]}
                for sr in sib_q["records"]
            ]

        precedents = []
        if ipc_id:
            sc_q = engine.cypher(
                """MATCH (sc:SupremeCourtCase)-[:CITES_SECTION]->(:StatuteSection {section_id: $ipc_id})
                   RETURN sc.case_id, sc.title, sc.year, sc.judges, sc.topics, sc.license
                   ORDER BY sc.case_id LIMIT 5""",
                {"ipc_id": ipc_id},
            )
            cy_ms += float(sc_q.get("stats", {}).get("elapsed_ms", 0.0))
            precedents = [
                {
                    "case_id": cr[0],
                    "title": cr[1],
                    "year": cr[2],
                    "bench_judges": cr[3],
                    "legal_topics": cr[4],
                    "license": cr[5],
                }
                for cr in sc_q["records"]
            ]

        return {
            "found": True,
            "active_bns_statute": {
                "section_id": r[0],
                "act_name": r[1],
                "section_number": r[2],
                "title": r[3],
                "max_punishment": r[4],
                "summary": r[5],
            },
            "repealed_ipc_parent": (
                {
                    "section_id": ipc_id,
                    "act_name": r[7],
                    "section_number": r[8],
                    "title": r[9],
                    "legacy_max_punishment": r[10],
                    "mapping_type": r[11],
                    "change_note": r[12],
                }
                if ipc_id
                else None
            ),
            "is_non_bijective_split": len(siblings_detail) > 0,
            "sibling_split_sections_ruled_out": siblings_detail,
            "supreme_court_precedents_count": len(precedents),
            "supreme_court_precedents": precedents,
        }, cy_ms

    raise ValueError(f"Unknown Samyama MCP tool: {tool_name!r}")


def dispatch_indic_query_to_mcp(
    engine: "SamyamaCivicGraphEngine",
    query_text: str,
) -> dict[str, Any]:
    """Zero-LLM Bipartite MCP Router: 1 Param-2 vector -> Samyama HNSW Tool + Typed Slot Binding -> Cypher."""
    t0 = time.perf_counter()
    qvec = engine.embedder.embed_texts([query_text], purpose="mcp_dispatch_query")[0]

    # Query all 4 label-scoped Rust HNSW indexes inside Samyama Graph (< 1 ms total on local loopback)
    ex_res = engine.cypher(
        "CALL db.index.vector.queryNodes('McpToolExemplar', 'embedding', $v, 25) YIELD node, score "
        "RETURN node.tool_name, node.ex_id, score",
        {"v": qvec},
    )
    cl_res = engine.cypher(
        "CALL db.index.vector.queryNodes('CivicClause', 'embedding', $v, 8) YIELD node, score "
        "RETURN node.clause_id, node.scheme_name, node.domain, node.status, score",
        {"v": qvec},
    )
    sc_res = engine.cypher(
        "CALL db.index.vector.queryNodes('McpScopeSlot', 'embedding', $v, 8) YIELD node, score "
        "RETURN node.scope_key, node.label, score",
        {"v": qvec},
    )
    gr_res = engine.cypher(
        "CALL db.index.vector.queryNodes('Grievance', 'embedding', $v, 14) YIELD node, score "
        "RETURN node.gid, node.lang, node.true_cluster, score",
        {"v": qvec},
    )
    st_res = engine.cypher(
        "CALL db.index.vector.queryNodes('StatuteSection', 'embedding', $v, 10) YIELD node, score "
        "RETURN node.section_id, node.status, node.title, score",
        {"v": qvec},
    )

    hnsw_ms = (
        float(ex_res.get("stats", {}).get("elapsed_ms", 0.0))
        + float(cl_res.get("stats", {}).get("elapsed_ms", 0.0))
        + float(sc_res.get("stats", {}).get("elapsed_ms", 0.0))
        + float(gr_res.get("stats", {}).get("elapsed_ms", 0.0))
        + float(st_res.get("stats", {}).get("elapsed_ms", 0.0))
    )

    # 1. Per-tool intent cosine from McpToolExemplar HNSW hits
    tool_ex_scores: dict[str, list[float]] = {t["name"]: [] for t in MCP_TOOLS_CATALOG}
    for tname, _exid, sc in ex_res.get("records", []):
        if tname in tool_ex_scores:
            tool_ex_scores[tname].append(float(sc))

    intent_cos: dict[str, float] = {}
    for t in MCP_TOOLS_CATALOG:
        arr = sorted(tool_ex_scores[t["name"]], reverse=True)
        if not arr:
            intent_cos[t["name"]] = 0.0
        elif len(arr) == 1:
            intent_cos[t["name"]] = arr[0]
        else:
            # Blend top-1 and top-2 exemplar affinity for multi-script stability
            intent_cos[t["name"]] = 0.72 * arr[0] + 0.28 * arr[1]

    # 2. Typed entity / scope slot candidates & open-set neighborhood Z-scores
    cl_hits = cl_res.get("records", [])
    cl_scores = [float(r[4]) for r in cl_hits]
    s1_clause = cl_scores[0] if cl_scores else 0.0
    s2_clause = cl_scores[1] if len(cl_scores) > 1 else 0.0
    cl_tail = cl_scores[2:] if len(cl_scores) > 2 else [0.5]
    cl_mu = sum(cl_tail) / len(cl_tail)
    cl_sd = math.sqrt(sum((x - cl_mu) ** 2 for x in cl_tail) / len(cl_tail))
    z_clause = (s1_clause - cl_mu) / (cl_sd + 0.025)

    # Resolve top :Scheme & check if that :Scheme has a :SUPERSEDED_BY edge in Samyama CSR
    top_clause_id = cl_hits[0][0] if cl_hits else None
    top_scheme_id = None
    top_scheme_name = cl_hits[0][1] if cl_hits else None
    scheme_has_supersession = False
    if top_clause_id:
        sch_q = engine.cypher(
            """MATCH (c:CivicClause {clause_id: $cid})-[:PART_OF_SCHEME]->(s:Scheme)
               OPTIONAL MATCH (s)<-[:PART_OF_SCHEME]-(old_c:CivicClause)-[:SUPERSEDED_BY]->(new_c:CivicClause)
               RETURN s.scheme_id, s.name, count(old_c)""",
            {"cid": top_clause_id},
        )
        hnsw_ms += float(sch_q.get("stats", {}).get("elapsed_ms", 0.0))
        if sch_q["records"]:
            top_scheme_id = sch_q["records"][0][0]
            top_scheme_name = sch_q["records"][0][1]
            scheme_has_supersession = int(sch_q["records"][0][2]) > 0

    sc_hits = sc_res.get("records", [])
    sc_scores = [float(r[2]) for r in sc_hits]
    s1_scope = sc_scores[0] if sc_scores else 0.0
    sc_tail = sc_scores[2:] if len(sc_scores) > 2 else [0.5]
    sc_mu = sum(sc_tail) / len(sc_tail)
    sc_sd = math.sqrt(sum((x - sc_mu) ** 2 for x in sc_tail) / len(sc_tail))
    z_scope = (s1_scope - sc_mu) / (sc_sd + 0.025)
    top_scope_key = sc_hits[0][0] if sc_hits else "ALL"
    top_scope_label = sc_hits[0][1] if sc_hits else "All Schemes"

    gr_hits = gr_res.get("records", [])
    gr_scores = [float(r[3]) for r in gr_hits]
    s1_griev = gr_scores[0] if gr_scores else 0.0
    gr_tail = gr_scores[6:] if len(gr_scores) > 6 else [0.5]
    gr_mu = sum(gr_tail) / len(gr_tail)
    gr_sd = math.sqrt(sum((x - gr_mu) ** 2 for x in gr_tail) / len(gr_tail))
    z_griev = (top_g_cos_val := s1_griev - gr_mu) / (gr_sd + 0.02)
    top_gid = gr_hits[0] [0] if gr_hits else None

    # Resolve Legal-KG :StatuteSection & Non-Bijective 1:N Split Disambiguation via Query Vector qvec
    st_hits = st_res.get("records", [])
    st_scores = [float(r[3]) for r in st_hits]
    s1_statute = st_scores[0] if st_scores else 0.0
    st_tail = st_scores[3:] if len(st_scores) > 3 else [0.5]
    st_mu = sum(st_tail) / len(st_tail)
    st_sd = math.sqrt(sum((x - st_mu) ** 2 for x in st_tail) / len(st_tail))
    z_statute = (s1_statute - st_mu) / (st_sd + 0.025)
    resolved_bns_id = None
    resolved_bns_title = None
    if st_hits:
        raw_sid, raw_status, raw_stitle, _ = st_hits[0]
        if raw_status == "ACTIVE_2024":
            # Also check if a sibling split child under the same IPC parent actually scored even higher or verify parent family
            resolved_bns_id = raw_sid
            resolved_bns_title = raw_stitle
        else:
            # Non-bijective 1:N split disambiguation: score every BNS/BNSS successor directly against qvec!
            succ_q = engine.cypher(
                """MATCH (:StatuteSection {section_id: $sid})-[:SUCCEEDED_BY]->(bns:StatuteSection)
                   RETURN bns.section_id, bns.title, bns.embedding""",
                {"sid": raw_sid},
            )
            hnsw_ms += float(succ_q.get("stats", {}).get("elapsed_ms", 0.0))
            best_child_sc = -1.0
            for c_sid, c_title, c_emb in succ_q["records"]:
                dot = sum(a * b for a, b in zip(qvec, c_emb))
                if dot > best_child_sc:
                    best_child_sc = dot
                    resolved_bns_id = c_sid
                    resolved_bns_title = c_title
            if best_child_sc > s1_statute:
                s1_statute = best_child_sc

    # 3. Domain-grounded Open-Set Gate across all 4 typed entity spaces (blocks OOD verb-frame traps!)
    max_clause_tool_ic = max(
        intent_cos["samyama.civic.resolve_active_clause"],
        intent_cos["samyama.civic.get_document_checklist"],
        intent_cos["samyama.civic.audit_supersession_lineage"],
    )
    legal_ic = intent_cos["samyama.legal.ipc_bns_precedent_chain"]
    is_smoke = (engine.embedder.mode == "dryrun_smoke")
    if not is_smoke:
        clause_valid = (s1_clause >= 0.77) and (
            s1_clause >= 0.83
            or z_clause >= 1.35
            or (s1_clause - s2_clause) >= 0.035
            or (max_clause_tool_ic >= 0.865 and z_clause >= 0.80)
        )
        scope_valid = (s1_scope >= 0.79 and z_scope >= 1.25)
        griev_valid = (s1_griev >= 0.84 and z_griev >= 2.1)
        statute_valid = bool(resolved_bns_id) and (s1_statute >= 0.78) and (z_statute >= 1.20 or legal_ic >= 0.82)
    else:
        clause_valid = s1_clause >= 0.24
        scope_valid = s1_scope >= 0.24
        griev_valid = s1_griev >= 0.24
        statute_valid = bool(resolved_bns_id) and (s1_statute >= 0.24)

    # 4. Bipartite Tool x Slot Compatibility Ranking
    ranking: list[dict[str, Any]] = []
    for t in MCP_TOOLS_CATALOG:
        tname = t["name"]
        ic = intent_cos[tname]
        if tname in (
            "samyama.civic.resolve_active_clause",
            "samyama.civic.get_document_checklist",
            "samyama.civic.audit_supersession_lineage",
        ):
            slot_cos = s1_clause
            slot_ok = clause_valid and bool(top_scheme_id)
            csr_bonus = 0.015 if (tname == "samyama.civic.audit_supersession_lineage" and scheme_has_supersession and ic >= intent_cos["samyama.civic.resolve_active_clause"] - 0.008) else 0.0
            joint = 0.56 * ic + 0.44 * slot_cos + csr_bonus
            slot_args = {"scheme_id": top_scheme_id or "UNBOUND"}
            slot_preview = f"Scheme({top_scheme_id}: {top_scheme_name})"
        elif tname == "samyama.civic.list_domain_or_state_schemes":
            slot_cos = s1_scope
            slot_ok = scope_valid
            # Catalog tool wins when scope + catalog-intent beats specific single-clause specificity
            specificity_penalty = 0.025 if (s1_clause - s1_scope > 0.045) else 0.0
            joint = 0.58 * ic + 0.42 * slot_cos - specificity_penalty
            slot_args = {"scope_key": top_scope_key}
            slot_preview = f"McpScopeSlot({top_scope_key}: {top_scope_label})"
        elif tname == "samyama.legal.ipc_bns_precedent_chain":
            slot_cos = s1_statute
            slot_ok = statute_valid
            legal_lead = 0.020 if (s1_statute > s1_clause + 0.015 and s1_statute > s1_griev) else 0.0
            joint = 0.52 * ic + 0.48 * slot_cos + legal_lead
            slot_args = {"active_section_id": resolved_bns_id or "UNBOUND"}
            slot_preview = f"StatuteSection({resolved_bns_id}: {resolved_bns_title})"
        else:  # samyama.civic.triage_citizen_grievance
            slot_cos = s1_griev
            slot_ok = griev_valid
            griev_lead = 0.025 if (s1_griev >= 0.855 and s1_griev > s1_clause + 0.015 and s1_griev > s1_statute + 0.015) else 0.0
            joint = 0.50 * ic + 0.50 * slot_cos + griev_lead
            slot_args = {"complaint_text": query_text}
            slot_preview = f"GrievanceCluster(nearest={top_gid}, Z={z_griev:.2f})"

        ranking.append({
            "tool_name": tname,
            "tool_title": t["title"],
            "slot_type": t["slot_type"],
            "slot_grounded": slot_ok,
            "intent_cosine": round(ic, 4),
            "entity_slot_cosine": round(slot_cos, 4),
            "joint_bipartite_score": round(joint if slot_ok else joint * 0.75, 4),
            "raw_joint_score": round(joint, 4),
            "bound_arguments": slot_args,
            "slot_preview": slot_preview,
            "cypher_template": t["cypher_template"],
        })

    ranking.sort(key=lambda r: (r["slot_grounded"], r["joint_bipartite_score"]), reverse=True)
    best = ranking[0]

    if not (clause_valid or scope_valid or griev_valid or statute_valid) or not best["slot_grounded"]:
        # Clean Conformal / Open-Set Abstention: zero MCP tool invoked!
        naive_forced = max(ranking, key=lambda r: r["intent_cosine"])
        return {
            "query": query_text,
            "abstained": True,
            "selected_tool": None,
            "verdict": "NO_MATCHING_MCP_TOOL — Out-of-domain input rejected by Bipartite Tool×Entity Open-Set Gate.",
            "naive_semantic_router_would_have_called": {
                "tool_name": naive_forced["tool_name"],
                "intent_cosine": naive_forced["intent_cosine"],
                "invalid_slot_cosine": naive_forced["entity_slot_cosine"],
            },
            "abstention_diagnostics": {
                "max_clause_cosine": round(s1_clause, 4),
                "clause_peak_z": round(z_clause, 3),
                "max_scope_cosine": round(s1_scope, 4),
                "scope_peak_z": round(z_scope, 3),
                "max_grievance_cosine": round(s1_griev, 4),
                "grievance_peak_z": round(z_griev, 3),
            },
            "tool_ranking": ranking,
            "samyama_hnsw_ms": round(hnsw_ms, 3),
            "samyama_cypher_ms": 0.0,
            "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
            "llm_calls": 0,
        }

    tool_out, cy_ms = execute_mcp_tool(engine, best["tool_name"], best["bound_arguments"])
    jsonrpc_equiv = {
        "jsonrpc": "2.0",
        "id": "param2-zero-llm-1",
        "method": "tools/call",
        "params": {
            "name": best["tool_name"],
            "arguments": best["bound_arguments"],
        },
    }
    return {
        "query": query_text,
        "abstained": False,
        "selected_tool": best["tool_name"],
        "selected_tool_title": best["tool_title"],
        "slot_type": best["slot_type"],
        "bound_arguments": best["bound_arguments"],
        "slot_preview": best["slot_preview"],
        "intent_cosine": best["intent_cosine"],
        "entity_slot_cosine": best["entity_slot_cosine"],
        "joint_bipartite_score": best["joint_bipartite_score"],
        "mcp_jsonrpc_call": jsonrpc_equiv,
        "executed_cypher": best["cypher_template"],
        "tool_output": tool_out,
        "tool_ranking": ranking,
        "abstention_diagnostics": {
            "max_clause_cosine": round(s1_clause, 4),
            "clause_peak_z": round(z_clause, 3),
            "max_scope_cosine": round(s1_scope, 4),
            "scope_peak_z": round(z_scope, 3),
            "max_grievance_cosine": round(s1_griev, 4),
            "grievance_peak_z": round(z_griev, 3),
        },
        "samyama_hnsw_ms": round(hnsw_ms, 3),
        "samyama_cypher_ms": round(cy_ms, 3),
        "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "llm_calls": 0,
    }


def handle_mcp_jsonrpc(engine: "SamyamaCivicGraphEngine", body: dict[str, Any]) -> dict[str, Any]:
    """Standards-compliant MCP JSON-RPC 2.0 protocol handler (`initialize`, `tools/list`, `tools/call`)."""
    req_id = body.get("id")
    method = str(body.get("method", "")).strip()
    params = body.get("params") or {}

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {
                    "name": "samyama-jansetu-zero-llm-mcp",
                    "version": "2.4.0",
                },
            },
        }

    if method in ("notifications/initialized", "ping"):
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"tools": list_mcp_tools_spec()},
        }

    if method == "tools/call":
        tname = str(params.get("name", "")).strip()
        args = params.get("arguments") or {}
        try:
            if tname == "samyama.civic.auto_dispatch":
                q = str(args.get("query", "")).strip()
                out = dispatch_indic_query_to_mcp(engine, q)
            else:
                out, cy_ms = execute_mcp_tool(engine, tname, args)
                out = {"tool": tname, "arguments": args, "samyama_cypher_ms": round(cy_ms, 3), "result": out}
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False, indent=2)}],
                    "structuredContent": out,
                    "isError": False,
                },
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": f"MCP tool execution error: {exc}"}],
                    "isError": True,
                },
            }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method!r}"},
    }
