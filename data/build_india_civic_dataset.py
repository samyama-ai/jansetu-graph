#!/usr/bin/env python3
"""Builds the curated multilingual Indian Civic Scheme, Superseding Circular & Grievance corpus
plus the 50-query all-22-scheduled-language + Indic-to-Indic + abstention evaluation benchmark
for `JanSetu-Graph` (`जनसेतु`).

Covers all 22 Scheduled Indian Languages of the 8th Schedule + English + Romanized Hinglish (24 varieties):
Assamese (as), Bengali (bn), Bodo (brx), Dogri (doi), Gujarati (gu), Hindi (hi), Kannada (kn),
Kashmiri (ks), Konkani (kok), Maithili (mai), Malayalam (ml), Manipuri/Meitei (mni), Marathi (mr),
Nepali (ne), Odia (or), Punjabi (pa), Sanskrit (sa), Santali (sat), Sindhi (sd), Tamil (ta),
Telugu (te), Urdu (ur), English (en), and Hinglish (hinglish).
"""

from __future__ import annotations

import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent


def build_corpus() -> dict:
    clauses = [
        # ── 1. HEALTHCARE: Ayushman Bharat PM-JAY (Superseded 2018 rule -> 2024 70+ Universal GR) ──
        {
            "clause_id": "CL-PMJAY-2018-OLD",
            "scheme_id": "SCH-PMJAY",
            "scheme_name": "Ayushman Bharat PM-JAY",
            "domain": "Healthcare",
            "authority": "National Health Authority (MoHFW)",
            "year": 2018,
            "status": "SUPERSEDED",
            "superseded_by": "CL-PMJAY-2024-70PLUS",
            "language": "en",
            "title": "PM-JAY 2018 Original Eligibility Circular (SECC-2011 Deprivation Cap — Superseded for Seniors 70+)",
            "text": (
                "Under the 2018 PM-JAY guidelines, ₹5,00,000 annual cashless hospitalisation coverage is restricted strictly "
                "to families listed in the SECC-2011 socio-economic deprivation database or RSBY cardholders. Senior citizens "
                "above 70 years from middle-income or non-SECC households are not eligible under the 2018 criteria."
            ),
            "highlight_span": "restricted strictly to families listed in the SECC-2011 socio-economic deprivation database",
            "required_docs": ["Aadhaar Card", "Ration Card / SECC Family ID"],
            "keywords_multilingual": "आयुष्मान भारत बुजुर्ग वरिष्ठ नागरिक 70 वर्ष स्वास्थ्य बीमा आरोग्य विमा వృద్ధుల ఆయుష్మాన్ కార్డు முதியோர் மருத்துவ காப்பீடு senior citizen health card 5 lakh hospitalisation",
        },
        {
            "clause_id": "CL-PMJAY-2024-70PLUS",
            "scheme_id": "SCH-PMJAY",
            "scheme_name": "Ayushman Bharat PM-JAY (Vay Vandana 70+)",
            "domain": "Healthcare",
            "authority": "National Health Authority (MoHFW)",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+en",
            "title": "2024 Superseding Circular: Universal ₹5 Lakh Ayushman Vay Vandana Card for All Senior Citizens Aged 70+",
            "text": (
                "Superseding the 2018 SECC income/deprivation restriction for elderly citizens, every Indian citizen aged 70 years "
                "and above is now universally eligible for ₹5,00,000 per year free cashless hospital treatment under the Ayushman "
                "Vay Vandana Card — regardless of family income, pension, or tax-paying status. Only Aadhaar-based e-KYC is required. "
                "70 वर्ष या अधिक आयु के सभी वरिष्ठ नागरिकों को आय सीमा के बिना ₹5 लाख का निःशुल्क आयुष्मान वय वंदना स्वास्थ्य कवच मिलता है।"
            ),
            "highlight_span": "every Indian citizen aged 70 years and above is now universally eligible for ₹5,00,000 per year free cashless hospital treatment — regardless of family income",
            "required_docs": ["Aadhaar Card (with mobile OTP / biometric e-KYC)"],
            "keywords_multilingual": "आयुष्मान वय वंदना 70 साल बुजुर्ग माता पिता अस्पताल इलाज ज्येष्ठ नागरिक ७० वर्षे వృద్ధుల 70 ఏళ్లు ఆయుష్మాన్ முதியோர் 70 வயது ஆயுஷ்மான் ಹಿರಿಯ ನಾಗರಿಕರ ಆಯುಷ್ಮಾನ್ senior citizen 70+ health insurance",
        },
        {
            "clause_id": "CL-JANAUSHADHI-2024",
            "scheme_id": "SCH-PMBJP",
            "scheme_name": "Pradhan Mantri Bhartiya Janaushadhi Pariyojana (PMBJP)",
            "domain": "Healthcare",
            "authority": "Pharmaceuticals & Medical Devices Bureau of India (PMBI)",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "en+hi",
            "title": "Quality-Tested Generic Medicines at 50%–90% Lower Price via Jan Aushadhi Kendras",
            "text": (
                "Jan Aushadhi Kendras supply NABL-tested generic medicines and surgical items at 50% to 90% lower cost than branded "
                "equivalents across diabetes (Metformin, Glimepiride), hypertension (Amlodipine, Telmisartan), cardiac care, and antibiotics. "
                "Pharmacists starting a Kendra receive up to ₹5,00,000 incentive plus ₹2,00,000 IT/infra grant for women, SC/ST, and hill districts. "
                "जन औषधि केंद्र पर शुगर, बीपी और हृदय रोग की सस्ती जेनेरिक दवाइयाँ ५० से ९० प्रतिशत कम कीमत पर उपलब्ध हैं।"
            ),
            "highlight_span": "NABL-tested generic medicines and surgical items at 50% to 90% lower cost than branded equivalents",
            "required_docs": ["Doctor Prescription (for Schedule H drugs)", "D.Pharm / B.Pharm Registration (for opening Kendra)"],
            "keywords_multilingual": "सस्ती दवा जेनेरिक औषध शुगर बीपी की गोली स्वस्त औषधे जनऔषधी చౌక మందులు షుగర్ బీపీ மாத்திரை மலிவு விலை ජनऔषधि cheap generic medicine diabetes blood pressure",
        },

        # ── 2. AGRICULTURE: PM-KISAN & PMFBY & PM-KUSUM (with 2 Superseding Chains) ──
        {
            "clause_id": "CL-PMKISAN-2019-OLD",
            "scheme_id": "SCH-PMKISAN",
            "scheme_name": "PM-KISAN Samman Nidhi",
            "domain": "Agriculture",
            "authority": "Ministry of Agriculture & Farmers Welfare",
            "year": 2019,
            "status": "SUPERSEDED",
            "superseded_by": "CL-PMKISAN-2024-EKYC",
            "language": "en",
            "title": "PM-KISAN 2019 Initial Enrollment Circular (IFSC Passbook Copy Without Mandatory e-KYC — Superseded)",
            "text": (
                "Under the initial 2019 PM-KISAN rollout, ₹6,000 annual income support (three ₹2,000 installments) was disbursed directly "
                "using bank account number and IFSC code submitted at registration, with temporary exemption from Aadhaar e-KYC and portal land-seeding verification."
            ),
            "highlight_span": "disbursed directly using bank account number and IFSC code submitted at registration, with temporary exemption from Aadhaar e-KYC",
            "required_docs": ["Bank Passbook Copy", "Self-Declaration Form"],
            "keywords_multilingual": "पीएम किसान सम्मान निधि 2000 किस्त शेतकरी सन्मान निधी రైతు పీఎం కిసాన్ விவசாயி உதவித்தொகை pm kisan 6000 installment",
        },
        {
            "clause_id": "CL-PMKISAN-2024-EKYC",
            "scheme_id": "SCH-PMKISAN",
            "scheme_name": "PM-KISAN Samman Nidhi (2024 DBT & Land-Seeding Mandate)",
            "domain": "Agriculture",
            "authority": "Ministry of Agriculture & Farmers Welfare",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+mr+en",
            "title": "2024 Superseding Circular: Three Mandatory Checks for Stopped PM-KISAN ₹2,000 Installments (e-KYC, Land Seeding & NPCI DBT)",
            "text": (
                "Superseding 2019 IFSC-based payouts, release of every ₹2,000 PM-KISAN installment now strictly requires three green flags "
                "on pmkisan.gov.in: (1) Completed Aadhaar OTP or CSC Face/Biometric e-KYC, (2) State Tehsil/Talathi 'Land Seeding: YES' "
                "verified against 7/12 Utara / Khasra / Patta, and (3) Aadhaar-seeded NPCI DBT-enabled bank or India Post Payments Bank account. "
                "पीएम किसान ₹२००० हप्ता मिळण्यासाठी आधार ई-केवायसी, ७/१२ लँड सीडिंग (Land Seeding: YES) आणि बँक NPCI DBT लिंक अनिवार्य आहे।"
            ),
            "highlight_span": "strictly requires three green flags on pmkisan.gov.in: (1) Aadhaar e-KYC, (2) State Tehsil/Talathi 'Land Seeding: YES', and (3) Aadhaar-seeded NPCI DBT-enabled bank account",
            "required_docs": ["Aadhaar Card", "7/12 Extract / Khasra-Khatauni / Patta RoR", "NPCI Aadhaar-DBT Linked Bank Account / IPPB"],
            "keywords_multilingual": "पीएम किसान किस्त रुकी लैंड सीडिंग ई केवाईसी हप्ता थांबला सातबारा పీఎం కిసాన్ డబ్బులు రాలేదు పట్టా பிஎம் கிசான் தவணை வரவில்லை ಪಿಎಂ ಕಿಸಾನ್ ಕಂತು pm kisan installment stopped land seeding ekyc",
        },
        {
            "clause_id": "CL-PMFBY-2018-OLD",
            "scheme_id": "SCH-PMFBY",
            "scheme_name": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
            "domain": "Agriculture",
            "authority": "Department of Agriculture & Farmers Welfare",
            "year": 2018,
            "status": "SUPERSEDED",
            "superseded_by": "CL-PMFBY-2024-72HR",
            "language": "en",
            "title": "PMFBY 2018 Paper Claim Intimation Rule (7-Day Written Branch Notice — Superseded)",
            "text": (
                "Under the 2018 operational guidelines, farmers suffering localized hailstorm or inundation crop loss submitted "
                "physical paper intimation forms at the lending bank branch or block agriculture office within 7 days of damage."
            ),
            "highlight_span": "physical paper intimation forms at the lending bank branch within 7 days",
            "required_docs": ["Physical Crop Loss Form", "Loan Passbook"],
            "keywords_multilingual": "फसल बीमा नुकसान पीक विमा नुकसान भरपाई పంట బీమా నష్టం பயிர் காப்பீடு crop insurance damage claim",
        },
        {
            "clause_id": "CL-PMFBY-2024-72HR",
            "scheme_id": "SCH-PMFBY",
            "scheme_name": "Pradhan Mantri Fasal Bima Yojana (2024 72-Hour Krishi Rakshak Rule)",
            "domain": "Agriculture",
            "authority": "Department of Agriculture & Farmers Welfare",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+en",
            "title": "2024 Superseding Circular: Mandatory 72-Hour Localized Crop-Loss Intimation via Helpline 14447 or Geotagged App",
            "text": (
                "Superseding paper branch notices, farmers experiencing localized hailstorm, landslide, inundation, or post-harvest "
                "unseasonal rain damage within 14 days of harvest MUST report crop loss within 72 hours directly via the national "
                "Krishi Rakshak Helpline 14447, the Crop Insurance mobile app (with geotagged field photos), or CSC. Premium is capped "
                "at 2% for Kharif, 1.5% for Rabi, and 5% for horticulture crops. "
                "ओलावृष्टि या बेमौसम बारिश से फसल नुकसान की सूचना ७२ घंटे के भीतर हेल्पलाइन १४४४७ या क्रॉप इंश्योरेंस ऐप पर देना अनिवार्य है।"
            ),
            "highlight_span": "MUST report crop loss within 72 hours directly via the national Krishi Rakshak Helpline 14447 or the Crop Insurance mobile app (with geotagged field photos)",
            "required_docs": ["PMFBY Policy / Application Number", "Geotagged Field Photo (within 72 hours)", "7/12 / Sowing Certificate", "Aadhaar-linked Bank Account"],
            "keywords_multilingual": "फसल बीमा बारिश ओलावृष्टि ७२ घंटे १४४४७ अवकाळी पाऊस पीक विमा तक्रार అకాల వర్షం పంట నష్టం బీమా புயல் மழை பயிர் சேதம் ಬೆಳೆ ವಿಮೆ ಪರಿಹಾರ hailstorm unseasonal rain crop insurance 72 hours",
        },
        {
            "clause_id": "CL-PMKUSUM-SOLAR-2024",
            "scheme_id": "SCH-PMKUSUM",
            "scheme_name": "PM-KUSUM Component-B Standalone Solar Irrigation Pump",
            "domain": "Agriculture",
            "authority": "Ministry of New and Renewable Energy (MNRE)",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "mr+hi+en",
            "title": "60%–90% Government Subsidy on Standalone Off-Grid Solar Agricultural Water Pumps (Up to 7.5 HP)",
            "text": (
                "Under PM-KUSUM Component-B (and state solar feeder schemes like Magel Tyala Saur Krushi Pump), individual farmers "
                "and water-user associations receive 60% Central+State capital subsidy (up to 90%–95% for SC/ST and North-East/hill states) "
                "for installing standalone solar irrigation pumps up to 7.5 HP, eliminating diesel cost and night-time power dependency. "
                "शेतकऱ्यांना सौर कृषी पंप बसवण्यासाठी ६०% ते ९५% अनुदान मिळते; सातबारा उतारा, पाण्याचा स्रोत प्रमाणपत्र व आधार आवश्यक."
            ),
            "highlight_span": "receive 60% Central+State capital subsidy (up to 90%–95% for SC/ST and hill states) for installing standalone solar irrigation pumps up to 7.5 HP",
            "required_docs": ["7/12 Utara / Land Ownership Record", "Borewell / Well Water Source Declaration", "Aadhaar Card", "Bank Passbook"],
            "keywords_multilingual": "सोलर पंप सब्सिडी सौर कृषी पंप अनुदान मागेल त्याला सौर पंप సోలార్ పంపు సబ్సిడీ சோலார் பம்ப் மானியம் ಸೋಲಾರ್ ಪಂಪ್ ಸಬ್ಸಿಡಿ solar water pump farmer subsidy",
        },

        # ── 3. EDUCATION & MAHARASHTRA STATE GRs (MahaGPT Benchmark Domain!) ──
        {
            "clause_id": "CL-MAHAGIRL-2019-OLD",
            "scheme_id": "SCH-MAHADBT-GIRLS",
            "scheme_name": "Maharashtra Rajarshi Chhatrapati Shahu Maharaj Shikshan Shulkh Shishyavrutti (MahaDBT)",
            "domain": "Education & State GR",
            "authority": "Higher & Technical Education Dept., Govt. of Maharashtra",
            "year": 2019,
            "status": "SUPERSEDED",
            "superseded_by": "CL-MAHAGIRL-2024-100PCT",
            "language": "mr+en",
            "title": "2019 Maharashtra GR: 50% Tuition Fee Concession for EWS/OBC/SEBC Students (Superseded for Female Students in 2024)",
            "text": (
                "Under the 2019 Maharashtra Higher & Technical Education GR, eligible EBC/OBC/SEBC students with family annual income "
                "up to ₹8,00,000 received 50% tuition fee and 50% examination fee reimbursement for CAP-admitted professional degrees, "
                "requiring female and male students alike to pay the remaining 50% tuition fee."
            ),
            "highlight_span": "received 50% tuition fee and 50% examination fee reimbursement, requiring female students to pay the remaining 50%",
            "required_docs": ["Maharashtra Domicile Certificate", "Tehsildar Income Certificate (<= ₹8 Lakh)", "CAP Allotment Letter"],
            "keywords_multilingual": "मुलींना महाविद्यालय शिक्षण फी सवलत महाडीबीटी कॉलेज शुल्क माफी लड़कियों की इंजीनियरिंग फीस माफी girls engineering college fee reimbursement maharashtra gr",
        },
        {
            "clause_id": "CL-MAHAGIRL-2024-100PCT",
            "scheme_id": "SCH-MAHADBT-GIRLS",
            "scheme_name": "Maharashtra 2024 GR: 100% Free Higher & Professional Education for Girls (MahaDBT)",
            "domain": "Education & State GR",
            "authority": "Higher & Technical Education Dept., Govt. of Maharashtra",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "mr+en",
            "title": "July 2024 Superseding Maharashtra GR: 100% Tuition & Exam Fee Waiver for Female Students (Income <= ₹8 Lakh)",
            "text": (
                "Superseding the 50% fee limit for women from Academic Year 2024–25, the Government of Maharashtra Resolution mandates "
                "100% tuition fee and 100% examination fee waiver across 842 professional courses (Engineering, Medical, Pharmacy, MBA, "
                "MCA, Agriculture, Law) for CAP-admitted OBC, EWS, and SEBC female students whose family annual income is ₹8,00,000 or less. "
                "Colleges are strictly prohibited from demanding upfront tuition fees from eligible girl students at admission. "
                "महाराष्ट्र शासन निर्णय २०२४ नुसार ₹८ लाखांपर्यंत उत्पन्न असलेल्या कुटुंबातील मुलींना अभियांत्रिकी, वैद्यकीय व व्यावसायिक अभ्यासक्रमांसाठी १००% शिक्षण व परीक्षा शुल्क माफी लागू आहे."
            ),
            "highlight_span": "100% tuition fee and 100% examination fee waiver across 842 professional courses for CAP-admitted OBC, EWS, and SEBC female students whose family annual income is ₹8,00,000 or less",
            "required_docs": ["Tehsildar Annual Income Certificate (<= ₹8,00,000)", "Maharashtra Domicile Certificate", "CAP Admission Allotment Letter", "Aadhaar-linked MahaDBT Profile"],
            "keywords_multilingual": "मुलींना १०० टक्के मोफत उच्च शिक्षण शासन निर्णय महाडीबीटी अभियांत्रिकी फी माफी लड़कियों के लिए मुफ्त कॉलेज शिक्षा महाराष्ट्र అమ్మాయిలకు ఉచిత ఇంజనీరింగ్ విద్య महाराष्ट्र GR 100% fee waiver girls",
        },
        {
            "clause_id": "CL-SUKANYA-2024",
            "scheme_id": "SCH-SSY",
            "scheme_name": "Sukanya Samriddhi Yojana (SSY)",
            "domain": "Education & Girl Child",
            "authority": "Ministry of Finance / India Post",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+ta+te+en",
            "title": "8.2% Tax-Free Girl-Child Savings Account (EEE Status, Open Before Age 10 at Post Office or Bank)",
            "text": (
                "Parents or legal guardians can open a Sukanya Samriddhi Yojana account for a girl child below 10 years of age "
                "(up to 2 girls per family) with ₹250 minimum annual deposit (max ₹1,50,000/year), earning 8.2% sovereign interest "
                "with full Section 80C EEE tax exemption. Up to 50% partial withdrawal is permitted after age 18 or passing Class 10 "
                "for higher education. बेटी की उच्च शिक्षा व विवाह हेतु सुकन्या समृद्धि योजना में ८.२% कर-मुक्त ब्याज मिलता है। "
                "மகள் கல்விக்கான சுகன்யா சம்ரித்தி சேமிப்பு திட்டம். ఆడపిల్లల చదువు కోసం సుకన్య సమృద్ధి యోజన."
            ),
            "highlight_span": "girl child below 10 years of age with ₹250 minimum annual deposit, earning 8.2% sovereign interest with full EEE tax exemption",
            "required_docs": ["Girl Child Birth Certificate", "Parent/Guardian Aadhaar & PAN", "Address Proof"],
            "keywords_multilingual": "सुकन्या समृद्धि योजना बेटी बचत डाकघर मुलीसाठी पोस्ट ऑफिस ठेव సుకన్య సమృద్ధి ఆడపిల్ల డిపాజిట్ சுகன்யா சம்ரித்தி பெண் குழந்தை சேமிப்பு ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಯೋಜನೆ কন্যা সন্তান সুকন্যা সমৃদ্ধি girl child post office savings 8.2%",
        },

        # ── 4. STREET VENDORS, ARTISANS & MSME (PM SVANidhi Superseding Chain + PM Vishwakarma) ──
        {
            "clause_id": "CL-SVANIDHI-2020-OLD",
            "scheme_id": "SCH-SVANIDHI",
            "scheme_name": "PM Street Vendor's AtmaNirbhar Nidhi (PM SVANidhi)",
            "domain": "MSME & Livelihoods",
            "authority": "Ministry of Housing and Urban Affairs (MoHUA)",
            "year": 2020,
            "status": "SUPERSEDED",
            "superseded_by": "CL-SVANIDHI-2024-TRANCHE3",
            "language": "en",
            "title": "PM SVANidhi 2020 Initial Circular (Single ₹10,000 Loan Cap — Superseded by 3-Tranche ₹80,000 Ladder)",
            "text": (
                "Under the June 2020 launch circular, urban street vendors received a one-time collateral-free working capital "
                "loan capped at ₹10,000 for a 1-year tenure."
            ),
            "highlight_span": "one-time collateral-free working capital loan capped at ₹10,000",
            "required_docs": ["ULB Certificate of Vending", "Aadhaar Card"],
            "keywords_multilingual": "पीएम स्वनिधि ठेला रेहड़ी पटरी लोन पथारी व्यावसायिक कर्ज చిరు వ్యాపారుల రుణం சாலையோர வியாபாரி கடன் street vendor loan",
        },
        {
            "clause_id": "CL-SVANIDHI-2024-TRANCHE3",
            "scheme_id": "SCH-SVANIDHI",
            "scheme_name": "PM SVANidhi (Expanded 3-Tranche ₹10k -> ₹20k -> ₹50k Credit Ladder)",
            "domain": "MSME & Livelihoods",
            "authority": "Ministry of Housing and Urban Affairs (MoHUA)",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+en",
            "title": "2024 Superseding Circular: Three-Tranche Collateral-Free Loans (₹10,000 -> ₹20,000 -> ₹50,000) + 7% Interest Subsidy & UPI Cashback",
            "text": (
                "Superseding the single ₹10,000 ceiling, street vendors who repay on time now unlock three progressive collateral-free "
                "working-capital tranches: ₹10,000 (1st loan), ₹20,000 (2nd loan), and ₹50,000 (3rd loan), plus 7% annual interest "
                "subsidy and up to ₹1,200/year cashback on retail QR/UPI digital transactions. Vendors without a formal Vending ID "
                "can apply via a ULB/Town Vending Committee Letter of Recommendation (LoR). "
                "रेहड़ी-पटरी व ठेला विक्रेताओं को बिना गारंटी ₹१०,०००, ₹२०,००० और ₹५०,००० तक तीन चरणों में ऋण व ७% ब्याज सब्सिडी मिलती है।"
            ),
            "highlight_span": "three progressive collateral-free working-capital tranches: ₹10,000 (1st loan), ₹20,000 (2nd loan), and ₹50,000 (3rd loan), plus 7% annual interest subsidy",
            "required_docs": ["ULB Vending Certificate / Identity Card OR Town Vending Committee LoR", "Aadhaar-linked Mobile Number", "Bank Account"],
            "keywords_multilingual": "पीएम स्वनिधि ५० हजार ठेला फुटपाथ दुकानदार लोन फेरीवाला कर्ज చిరు వ్యాపారుల రుణం 50 వేలు சாலையோர வியாபாரிகள் கடன் ಬೀದಿ ಬದಿ ವ್ಯಾಪಾರಿ ಸಾಲ হকার ঋণ street vendor loan 20000 50000",
        },
        {
            "clause_id": "CL-VISHWAKARMA-2024",
            "scheme_id": "SCH-VISHWAKARMA",
            "scheme_name": "PM Vishwakarma Kaushal Samman Yojana",
            "domain": "MSME & Livelihoods",
            "authority": "Ministry of Micro, Small & Medium Enterprises (MSME)",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+gu+bn+en",
            "title": "₹15,000 e-Voucher Toolkit + ₹500/Day Skill Stipend + 5% Interest Loans up to ₹3,00,000 for 18 Traditional Artisan Trades",
            "text": (
                "Traditional artisans and craftspeople across 18 trades (carpenter, blacksmith, goldsmith, potter, tailor, cobbler, "
                "mason, barber, boat-maker, weaver) receive a PM Vishwakarma ID, ₹500/day training stipend, ₹15,000 e-RUPI toolkit grant, "
                "and collateral-free enterprise loans of ₹1,00,000 (1st tranche) + ₹2,00,000 (2nd tranche) at a concessional fixed 5% interest rate. "
                "बढ़ई, दर्जी, कुम्हार, लोहार व कारीगरों को ₹१५,००० टूलकिट अनुदान तथा ५% ब्याज पर ₹३ लाख तक बिना गारंटी ऋण मिलता है।"
            ),
            "highlight_span": "₹15,000 e-RUPI toolkit grant and collateral-free enterprise loans of ₹1,00,000 + ₹2,00,000 at a concessional fixed 5% interest rate",
            "required_docs": ["Aadhaar Card", "Ration Card", "Artisan Bank Account (Gram Panchayat / ULB verification via CSC)"],
            "keywords_multilingual": "पीएम विश्वकर्मा सिलाई मशीन टूलकिट कारीगर दर्जी सुतार कुंभार कर्ज విశ్వకర్మ కార్మికుల లోన్ விஸ்வகர்மா தையல் தச்சர் கடன் ವಿಶ್ವಕರ್ಮ ಯೋಜನೆ কারিগর বিশ্বকর্মা ऋण tailor carpenter artisan loan 15000 toolkit",
        },

        # ── 5. DIGITAL PAYMENTS & CYBER FRAUD (Superseding 1930 Golden-Hour Freeze Rule) ──
        {
            "clause_id": "CL-CYBER-2019-OLD",
            "scheme_id": "SCH-CYBER-1930",
            "scheme_name": "RBI / MHA Digital Payment Fraud Redressal",
            "domain": "Banking & Cyber Safety",
            "authority": "Reserve Bank of India (RBI) & I4C (Ministry of Home Affairs)",
            "year": 2019,
            "status": "SUPERSEDED",
            "superseded_by": "CL-CYBER-2024-1930",
            "language": "en",
            "title": "2019 Written Bank-Branch Dispute Rule (3-Working-Day Physical Letter — Superseded by Instant 1930 CFCFRMS Lien Freeze)",
            "text": (
                "Under earlier branch-centric dispute workflows, customers victimized by unauthorized electronic transfers "
                "visited their home bank branch during working hours within 3 working days to submit a signed dispute form and FIR copy."
            ),
            "highlight_span": "visited their home bank branch during working hours within 3 working days to submit a signed dispute form",
            "required_docs": ["Physical Police FIR", "Signed Branch Dispute Letter"],
            "keywords_multilingual": "यूपीआई फ्रॉड बैंक धोखाधड़ी ऑनलाइन ठगी पैसे कट गए upi fraud bank scam money stolen",
        },
        {
            "clause_id": "CL-CYBER-2024-1930",
            "scheme_id": "SCH-CYBER-1930",
            "scheme_name": "National Cybercrime Helpline 1930 & RBI Zero-Liability Golden-Hour Freeze",
            "domain": "Banking & Cyber Safety",
            "authority": "Indian Cyber Crime Coordination Centre (I4C, MHA) & RBI",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+te+ta+en",
            "title": "2024 Superseding Protocol: Immediate Dial 1930 / cybercrime.gov.in Real-Time Bank-Hop Lien Freeze (No Physical FIR Needed First)",
            "text": (
                "Superseding branch visits before reporting, victims of UPI/phishing/APK/OTP cyber fraud MUST immediately dial the "
                "24x7 National Cybercrime Helpline 1930 or file on cybercrime.gov.in within the 'Golden Hour' (first 1–2 hours). "
                "I4C's CFCFRMS network triggers an instant automated lien/freeze across all recipient banks, wallets, and fintech hops "
                "before funds are withdrawn at ATMs. Under RBI Circular DBR.No.Leg.BC.78, unauthorized third-party breach reported within "
                "3 days carries ZERO customer liability. ऑनलाइन ठगी या यूपीआई फ्रॉड होने पर तुरंत १९३० (1930) पर कॉल करें — बैंक खाते तुरंत फ्रीज हो जाते हैं।"
            ),
            "highlight_span": "immediately dial the 24x7 National Cybercrime Helpline 1930 or file on cybercrime.gov.in within the 'Golden Hour' for an instant automated lien/freeze across all recipient banks",
            "required_docs": ["12-Digit UTR / UPI Transaction Reference ID", "Screenshot of SMS / Debit Alert & Fraudster Number", "Victim Bank Account & Mobile Number"],
            "keywords_multilingual": "साइबर फ्रॉड 1930 यूपीआई ठगी पैसे वापस ऑनलाइन फसवणूक १९३० సైబర్ క్రైమ్ మోసం డబ్బులు कट ஆன்லைன் மோசடி பணம் 1930 ಸೈಬರ್ ವಂಚನೆ সাইবার প্রতারণা १९३० upi scam phishing refund freeze",
        },

        # ── 6. HOUSING, LABOUR & MATERNITY WELFARE ──
        {
            "clause_id": "CL-PMAYG-2024",
            "scheme_id": "SCH-PMAY",
            "scheme_name": "Pradhan Mantri Awaas Yojana — Gramin & Urban 2.0 (PMAY)",
            "domain": "Housing",
            "authority": "Ministry of Rural Development & MoHUA",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+bn+or+en",
            "title": "₹1.20–₹1.30 Lakh Rural Pucca House Grant (PMAY-G) & Up to ₹2.50 Lakh Urban EWS/LIG Assistance (PMAY-U 2.0)",
            "text": (
                "Houseless families and households living in kutcha dwellings receive ₹1,20,000 in plains and ₹1,30,000 in hilly/IAP "
                "districts under PMAY-Gramin (plus 90–95 MGNREGA wage days and ₹12,000 SBM toilet grant), while urban EWS/LIG/MIG "
                "first-home families receive up to ₹2,50,000 subsidy or 4% interest subvention on home loans up to ₹8 lakh under PMAY-U 2.0. "
                "कच्चे घर वाले गरीब परिवारों को पक्का मकान बनाने हेतु पीएम आवास योजना में ₹१.२० लाख से ₹२.५० लाख तक की सहायता मिलती है। ପ୍ରଧାନମନ୍ତ୍ରୀ ଆବାସ ଯୋଜନା ପକ୍କା ଘର।"
            ),
            "highlight_span": "receive ₹1,20,000 in plains and ₹1,30,000 in hilly districts under PMAY-Gramin, while urban EWS/LIG families receive up to ₹2,50,000 under PMAY-U 2.0",
            "required_docs": ["Aadhaar Card", "Affidavit of No Pucca House in India", "Land Ownership / Awaas+ Survey ID", "Income Certificate (Urban EWS/LIG)"],
            "keywords_multilingual": "पीएम आवास योजना पक्का घर मकान सब्सिडी घरकुल अनुदान పక్కా ఇల్లు ఆవాస్ యోజన வீடு கட்ட மானியம் ಆವಾಸ್ ಮನೆ ಸಹಾಯಧನ আবাস যোজনা পাকা বাড়ি ଆବାସ ଯୋଜନା pucca house subsidy",
        },
        {
            "clause_id": "CL-ESHRAM-2024",
            "scheme_id": "SCH-ESHRAM",
            "scheme_name": "e-Shram National Database of Unorganised Workers & PMSBY Accident Cover",
            "domain": "Labour & Social Security",
            "authority": "Ministry of Labour & Employment",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+ml+pa+as+en",
            "title": "12-Digit Universal e-Shram Card + ₹2,00,000 Accidental Death/Disability Cover & One-Nation-One-Ration Portability",
            "text": (
                "Unorganised workers aged 16–59 (construction workers, gig/delivery riders, domestic workers, agricultural labourers, "
                "migrant workers, street vendors — not covered under EPFO/ESIC) register free on eshram.gov.in to obtain a lifetime "
                "12-digit UAN card linked to PMSBY ₹2,00,000 accident cover and One Nation One Ration Card (ONORC) grain portability across states. "
                "असंगठित मजदूर, निर्माण श्रमिक व डिलीवरी कामगारों के लिए ई-श्रम कार्ड व ₹२ लाख दुर्घटना बीमा निःशुल्क है।"
            ),
            "highlight_span": "lifetime 12-digit UAN card linked to PMSBY ₹2,00,000 accident cover and One Nation One Ration Card portability",
            "required_docs": ["Aadhaar Card", "Aadhaar-linked Mobile Number", "Savings Bank Account"],
            "keywords_multilingual": "ई श्रम कार्ड मजदूर श्रमिक बीमा कामगार नोंदणी కార్మిక ఈ శ్రమ్ కార్డు தொழிலாளர் இ ஷ்ரம் கார்டು ಇ ಶ್ರಮ್ ಕಾರ್ಡ್ ই শ্রম কার্ড ই-শ্ৰম কাৰ্ড ఇ-ശ്രം കാർഡ് unorganised worker migrant ration card",
        },
        {
            "clause_id": "CL-ONORC-PDS-2024",
            "scheme_id": "SCH-ONORC",
            "scheme_name": "PMGKAY Free Foodgrain & One Nation One Ration Card (Exception Handling Circular)",
            "domain": "Food Security & PDS",
            "authority": "Department of Food & Public Distribution",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "hi+mr+kn+en",
            "title": "Free 5 kg/Person Monthly Foodgrains + Mandatory Iris/OTP/Nominee Exception Delivery When Senior Fingerprint Fails on e-POS",
            "text": (
                "Under PMGKAY and NFSA, Antyodaya (35 kg/family) and Priority Household (5 kg/person) beneficiaries receive free foodgrains "
                "at any Fair Price Shop nationwide via One Nation One Ration Card. Department circulars strictly forbid denying rations "
                "to elderly, leprosy-affected, or manual-labour citizens whose worn fingerprints fail on e-POS machines — dealers MUST "
                "use Iris scanner, Aadhaar OTP exception register, or authorized nominee authentication (Helpline 1967 / 1800-11-0841). "
                "राशन दुकान पर बुजुर्गों का अंगूठा (फिंगरप्रिंट) मशीन पर न लगने पर राशन रोकना गैर-कानूनी है; आइरिस स्कैन या नॉमिनी से अनाज देना अनिवार्य है।"
            ),
            "highlight_span": "strictly forbid denying rations to elderly or manual-labour citizens whose worn fingerprints fail on e-POS machines — dealers MUST use Iris scanner, OTP exception register, or authorized nominee",
            "required_docs": ["NFSA Ration Card Number OR Aadhaar Number"],
            "keywords_multilingual": "राशन दुकान अंगूठा फिंगरप्रिंट नहीं लग रहा अनाज रेशन दुकान थंब मशीन ज्येष्ठ नागरिक రేషన్ షాపు వేలిముద్ర పడటం లేదు ரேஷன் கடை கைரேகை ರೇಷನ್ ಅಂಗಡಿ ಹೆಬ್ಬೆರಳು ration shop fingerprint failure 1967",
        },

        # ── 7. NATIVE INDIC-SCRIPT STATE CIRCULARS (Direct Hindi -> Tamil & Kannada/Urdu -> Marathi Retrieval!) ──
        {
            "clause_id": "CL-TN-PUDHUMAIPEN-2024",
            "scheme_id": "SCH-TN-PUDHUMAI",
            "scheme_name": "தமிழ்நாடு புதுமைப் பெண் & தமிழ்ப் புதல்வன் திட்டம் (TN ₹1,000/Month College Scholarship GO)",
            "domain": "State Order (Tamil Script)",
            "authority": "Social Welfare & Higher Education Dept., Govt. of Tamil Nadu",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "ta",
            "title": "தமிழ்நாடு அரசு ஆணை (2024): அரசுப் பள்ளியில் (6–12 வகுப்பு) பயின்ற கல்லூரி மாணவ-மாணவிகளுக்கு மாதம் ₹1,000 நேரடி வங்கி உதவித்தொகை",
            "text": (
                "தமிழ்நாடு அரசின் மூவலூர் இராமாமிர்தம் அம்மையார் உயர்கல்வி உறுதித் திட்டம் (புதுமைப் பெண்) மற்றும் "
                "தமிழ்ப் புதல்வன் திட்டத்தின் கீழ், 6-ஆம் வகுப்பு முதல் 12-ஆம் வகுப்பு வரை அரசுப் பள்ளிகள் அல்லது அரசு உதவிபெறும் "
                "பள்ளிகளில் (தமிழ் வழியில்) பயின்று, கலை, அறிவியல், பொறியியல், மருத்துவம், சட்டம் அல்லது பாலிடெக்னிக் உயர்கல்வியில் "
                "சேரும் மாணவிகள் மற்றும் மாணவர்களுக்கு மாதந்தோறும் ₹1,000 அவர்களின் ஆதார் இணைக்கப்பட்ட வங்கி கணக்கில் நேரடியாக வழங்கப்படும்."
            ),
            "highlight_span": "6-ஆம் வகுப்பு முதல் 12-ஆம் வகுப்பு வரை அரசுப் பள்ளிகளில் பயின்று உயர்கல்வியில் சேரும் மாணவ-மாணவிகளுக்கு மாதந்தோறும் ₹1,000 நேரடியாக வழங்கப்படும்",
            "required_docs": ["EMIS Student ID (Class 6–12 Govt School Verification)", "College Bonafide Admission Certificate", "Aadhaar-Seeded Bank Account"],
            "keywords_multilingual": "புதுமைப் பெண் தமிழ்ப் புதல்வன் மாதம் 1000 ரூபாய் கல்லூரி உதவித்தொகை அரசுப் பள்ளி तमिलनाडु सरकारी स्कूल कॉलेज छात्रवृत्ति १००० रुपये प्रतिमाह pudhumai penn tamil pudhalvan 1000 monthly scholarship tamil nadu",
        },
        {
            "clause_id": "CL-MAHA-LADKIBAHIN-2024",
            "scheme_id": "SCH-MAHA-LADKIBAHIN",
            "scheme_name": "मुख्यमंत्री माझी लाडकी बहीण योजना (Maharashtra ₹1,500/Month Women DBT GR)",
            "domain": "State Order (Marathi Script)",
            "authority": "Women & Child Development Dept., Govt. of Maharashtra",
            "year": 2024,
            "status": "ACTIVE",
            "superseded_by": None,
            "language": "mr",
            "title": "महाराष्ट्र शासन निर्णय (२०२४): २१ ते ६५ वयोगटातील पात्र महिलांना दरमहा ₹१,५०० थेट आधार-लिंक बँक खात्यात (DBT) सन्मान निधी",
            "text": (
                "महाराष्ट्र शासनाच्या मुख्यमंत्री माझी लाडकी बहीण योजनेअंतर्गत राज्यातील २१ ते ६५ वयोगटातील विवाहित, विधवा, घटस्फोटित, "
                "परित्यक्ता आणि निराधार महिलांना तसेच कुटुंबातील एका अविवाहित महिलेला (वार्षिक कौटुंबिक उत्पन्न ₹२.५० लाखांपेक्षा कमी) "
                "आर्थिक स्वावलंबनासाठी दरमहा ₹१,५०० थेट आधार संलग्न बँक खात्यात (Direct Benefit Transfer) जमा केले जातात."
            ),
            "highlight_span": "२१ ते ६५ वयोगटातील पात्र महिलांना (वार्षिक उत्पन्न ₹२.५० लाखांपेक्षा कमी) दरमहा ₹१,५०० थेट आधार संलग्न बँक खात्यात जमा केले जातात",
            "required_docs": ["आधार कार्ड (Aadhaar Card)", "महाराष्ट्र अधिवास / रेशन कार्ड / जन्म दाखला", "उत्पन्न प्रमाणपत्र किंवा पिवळे/केशरी रेशन कार्ड", "आधार-लिंक बँक खाते"],
            "keywords_multilingual": "मुख्यमंत्री माझी लाडकी बहीण योजना १५०० रुपये महिला अनुदान महाराष्ट्र लाडकी बहिन योजना 1500 प्रतिमाह മഹിളാ സഹായം ladki bahin yojana maharashtra women 1500 monthly dbt",
        },
    ]

    # ── 36 Multilingual Citizen Grievances Across 6 Real Civic Crises (6 languages/tickets each) ──
    grievances = [
        # Cluster 1: Agricultural Transformer Burnt / Irrigation Stalled
        {"gid": "GRV-101", "true_cluster": "CRISIS-AGRI-TRANSFORMER", "lang": "mr", "district": "Nashik, MH", "text": "आमच्या गावातील कृषी पंपाचा ट्रान्सफॉर्मर (रोहित्र) ४ दिवसांपासून जळाला आहे, वीज नसल्याने कांदा व टोमॅटो पिके सुकत आहेत."},
        {"gid": "GRV-102", "true_cluster": "CRISIS-AGRI-TRANSFORMER", "lang": "hi", "district": "Nashik, MH", "text": "खेती फीडर का बिजली ट्रांसफार्मर पिछले चार दिन से जल गया है, सिंचाई मोटर बंद पड़ी है और फसल सूख रही है।"},
        {"gid": "GRV-103", "true_cluster": "CRISIS-AGRI-TRANSFORMER", "lang": "te", "district": "Nizamabad, TG", "text": "వ్యవసాయ బావుల విద్యుత్ ట్రాన్స్‌ఫార్మర్ కాలిపోయి నాలుగు రోజులైంది, కరెంట్ లేక పంటలు ఎండిపోతున్నాయి."},
        {"gid": "GRV-104", "true_cluster": "CRISIS-AGRI-TRANSFORMER", "lang": "kn", "district": "Belagavi, KA", "text": "ಕೃಷಿ ಪಂಪ್‌ಸೆಟ್ ವಿದ್ಯುತ್ ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್ ಸುಟ್ಟು ಹೋಗಿ ನಾಲ್ಕು ದಿನಗಳಾಗಿವೆ, ನೀರಿಲ್ಲದೆ ಬೆಳೆ ಒಣಗುತ್ತಿದೆ."},
        {"gid": "GRV-105", "true_cluster": "CRISIS-AGRI-TRANSFORMER", "lang": "hinglish", "district": "Pune, MH", "text": "Kheti line ka electric transformer 4 din se burn ho gaya hai, water pump nahi chal raha aur fasal kharab ho rahi hai."},
        {"gid": "GRV-106", "true_cluster": "CRISIS-AGRI-TRANSFORMER", "lang": "en", "district": "Nashik, MH", "text": "Agricultural feeder power transformer burnt out four days ago; irrigation water pumps are completely dead and standing crops are wilting."},

        # Cluster 2: Contaminated Drinking Water Pipeline Leak
        {"gid": "GRV-201", "true_cluster": "CRISIS-WATER-CONTAMINATION", "lang": "hi", "district": "Indore, MP", "text": "नगर निगम की पीने के पानी की पाइपलाइन में गटर का गंदा बदबूदार पानी मिल रहा है, मोहल्ले में बच्चे बीमार पड़ रहे हैं।"},
        {"gid": "GRV-202", "true_cluster": "CRISIS-WATER-CONTAMINATION", "lang": "mr", "district": "Pune, MH", "text": "नळाद्वारे येणाऱ्या पिण्याच्या पाण्यात ड्रेनेजचे दूषित आणि दुर्गंधीयुक्त पाणी मिसळत असून परिसरात पोटाचे आजार पसरत आहेत."},
        {"gid": "GRV-203", "true_cluster": "CRISIS-WATER-CONTAMINATION", "lang": "ta", "district": "Chennai, TN", "text": "குடிநீர் குழாயில் கழிவுநீர் கலந்து துர்நாற்றம் வீசுகிறது, குழந்தைகள் வயிற்றுப்போக்கால் பாதிக்கப்பட்டுள்ளனர்."},
        {"gid": "GRV-204", "true_cluster": "CRISIS-WATER-CONTAMINATION", "lang": "bn", "district": "Kolkata, WB", "text": "পুরসভার পানীয় জলের পাইপলাইনে নর্দমার নোংরা জল মিশে দুর্গন্ধ বেরোচ্ছে, পাড়ায় পেটের রোগ ছড়াচ্ছে।"},
        {"gid": "GRV-205", "true_cluster": "CRISIS-WATER-CONTAMINATION", "lang": "gu", "district": "Ahmedabad, GJ", "text": "પીવાના પાણીની પાઇપલાઇનમાં ગટરનું ગંદુ પાણી ભળી રહ્યું છે અને બાળકો બીમાર પડી રહ્યા છે."},
        {"gid": "GRV-206", "true_cluster": "CRISIS-WATER-CONTAMINATION", "lang": "en", "district": "Pune, MH", "text": "Sewage is leaking into the municipal drinking water tap pipeline; foul muddy water is causing gastro illness among children."},

        # Cluster 3: PM-KISAN Installment Blocked on Land-Seeding Portal Bug
        {"gid": "GRV-301", "true_cluster": "CRISIS-PMKISAN-LANDSEEDING", "lang": "hi", "district": "Varanasi, UP", "text": "मेरा आधार ई-केवायसी और खतौनी जमा है फिर भी पीएम किसान पोर्टल पर Land Seeding NO दिखा रहा है और २००० की किस्त रुकी हुई है।"},
        {"gid": "GRV-302", "true_cluster": "CRISIS-PMKISAN-LANDSEEDING", "lang": "mr", "district": "Solapur, MH", "text": "सातबारा तलाठी कार्यालयात देऊनही पीएम किसान पोर्टलवर लँड सीडिंग NO दाखवत आहे व ₹२००० हप्ता जमा झालेला नाही."},
        {"gid": "GRV-303", "true_cluster": "CRISIS-PMKISAN-LANDSEEDING", "lang": "te", "district": "Guntur, AP", "text": "ఆధార్ కేవైసీ మరియు పట్టా పత్రాలు ఇచ్చినా పీఎం కిసాన్ వెబ్‌సైట్‌లో ల్యాండ్ సీడింగ్ నో అని చూపిస్తూ 2000 విడత ఆగిపోయింది."},
        {"gid": "GRV-304", "true_cluster": "CRISIS-PMKISAN-LANDSEEDING", "lang": "or", "district": "Cuttack, OD", "text": "ଜମି ପଟ୍ଟା ଓ ଆଧାର ଇ-କେୱାଇସି ଦେବା ପରେ ମଧ୍ୟ ପିଏମ କିସାନ ପୋର୍ଟାଲରେ ଲ୍ୟାଣ୍ଡ ସିଡିଂ NO ଦେখাଉଛି ଏବଂ ୨୦୦୦ ଟଙ୍କା କିସ୍ତି ମିଳିନାହିଁ।"},
        {"gid": "GRV-305", "true_cluster": "CRISIS-PMKISAN-LANDSEEDING", "lang": "hinglish", "district": "Nagpur, MH", "text": "7/12 jama karne aur Aadhaar eKYC hone ke baad bhi PM Kisan status me Land Seeding NO dikha raha hai, 2000 installment nahi aayi."},
        {"gid": "GRV-306", "true_cluster": "CRISIS-PMKISAN-LANDSEEDING", "lang": "en", "district": "Guntur, AP", "text": "Despite completing Aadhaar e-KYC and submitting verified land records at Tehsil, PM-KISAN portal still shows Land Seeding NO and ₹2,000 payout is stuck."},

        # Cluster 4: Ration Shop Biometric Fingerprint Denial to Seniors
        {"gid": "GRV-401", "true_cluster": "CRISIS-PDS-BIOMETRIC", "lang": "hi", "district": "Patna, BR", "text": "राशन दुकानदार ७५ साल की बूढ़ी माँ का अंगूठा ई-पॉस मशीन पर मैच न होने का बहाना बनाकर मुफ्त अनाज देने से मना कर रहा है।"},
        {"gid": "GRV-402", "true_cluster": "CRISIS-PDS-BIOMETRIC", "lang": "mr", "district": "Aurangabad, MH", "text": "रेशन दुकानातील ई-पॉस मशीनवर वृद्ध आजींच्या बोटाचे ठसे उमटत नाहीत म्हणून दुकानदार धान्य नाकारत आहे."},
        {"gid": "GRV-403", "true_cluster": "CRISIS-PDS-BIOMETRIC", "lang": "kn", "district": "Mysuru, KA", "text": "ರೇಷನ್ ಅಂಗಡಿಯಲ್ಲಿ ವೃದ್ಧರ ಹೆಬ್ಬೆರಳು ಗುರುತು ಮಷಿನ್‌ನಲ್ಲಿ ಬರುತ್ತಿಲ್ಲ ಎಂದು ಅಕ್ಕಿ ಕೊಡಲು ನಿರಾಕರಿಸುತ್ತಿದ್ದಾರೆ."},
        {"gid": "GRV-404", "true_cluster": "CRISIS-PDS-BIOMETRIC", "lang": "ta", "district": "Madurai, TN", "text": "ரேஷன் கடையில் முதியவரின் கைரேகை இயந்திரத்தில் விழவில்லை என்று கூறி அரிசி வழங்க மறுக்கிறார்கள்."},
        {"gid": "GRV-405", "true_cluster": "CRISIS-PDS-BIOMETRIC", "lang": "ml", "district": "Kochi, KL", "text": "റേഷൻ കടയിലെ ഇ-പോസ് മെഷീനിൽ പ്രായമായ അമ്മയുടെ വിരലടയാളം പതിയാത്തതിനാൽ അരി നൽകാൻ വിസമ്മതിക്കുന്നു."},
        {"gid": "GRV-406", "true_cluster": "CRISIS-PDS-BIOMETRIC", "lang": "en", "district": "Patna, BR", "text": "Fair price ration shop dealer is refusing monthly foodgrain to a 75-year-old senior citizen because her worn fingerprint fails on the e-POS scanner."},

        # Cluster 5: WhatsApp Electricity-Bill APK UPI Cyber Fraud
        {"gid": "GRV-501", "true_cluster": "CRISIS-UPI-APK-FRAUD", "lang": "hi", "district": "Jaipur, RJ", "text": "व्हाट्सएप पर बिजली कनेक्शन काटने का फर्जी APK फाइल भेजकर साइबर ठगों ने यूपीआई से ४५,००० रुपये उड़ा लिए, खाता फ्रीज करवाना है।"},
        {"gid": "GRV-502", "true_cluster": "CRISIS-UPI-APK-FRAUD", "lang": "te", "district": "Hyderabad, TG", "text": "వాట్సాప్‌లో కరెంట్ బిల్లు కట్ చేస్తామని నకిలీ ఏపీకే ఫైల్ పంపి యూపీఐ నుండి 45 వేల రూపాయలు దొంగిలించారు."},
        {"gid": "GRV-503", "true_cluster": "CRISIS-UPI-APK-FRAUD", "lang": "bn", "district": "Howrah, WB", "text": "হোয়াটসঅ্যাপে বিদ্যুৎ সংযোগ বিচ্ছিন্ন করার ভুয়ো এপিকে পাঠিয়ে ইউপিআই থেকে টাকা হাতিয়ে নিয়েছে প্রতারকরা।"},
        {"gid": "GRV-504", "true_cluster": "CRISIS-UPI-APK-FRAUD", "lang": "pa", "district": "Ludhiana, PB", "text": "ਵਟਸਐਪ ਤੇ ਬਿਜਲੀ ਬਿੱਲ ਕੱਟਣ ਦਾ ਫਰਜ਼ੀ ਏਪੀਕੇ ਭੇਜ ਕੇ ਸਾਈਬਰ ਠੱਗਾਂ ਨੇ ਯੂਪੀਆਈ ਰਾਹੀਂ ਪੈਸੇ ਕੱਢ ਲਏ ਹਨ।"},
        {"gid": "GRV-505", "true_cluster": "CRISIS-UPI-APK-FRAUD", "lang": "hinglish", "district": "Hyderabad, TG", "text": "WhatsApp par fake electricity bill disconnect APK download karwake scammer ne UPI bank account se 45000 debit kar liye."},
        {"gid": "GRV-506", "true_cluster": "CRISIS-UPI-APK-FRAUD", "lang": "en", "district": "Hyderabad, TG", "text": "Scammers sent a fake electricity disconnection APK over WhatsApp and drained ₹45,000 via unauthorized UPI transfer; urgent 1930 account freeze needed."},

        # Cluster 6: Private College Demanding Upfront Tuition Despite Girls' 100% Fee Waiver GR
        {"gid": "GRV-601", "true_cluster": "CRISIS-GIRLS-FEE-WAIVER", "lang": "mr", "district": "Pune, MH", "text": "महाराष्ट्र शासनाचा मुलींना १००% शिक्षण फी माफीचा जीआर असूनही खाजगी अभियांत्रिकी महाविद्यालय प्रवेशावेळी पूर्ण फी रोख मागत आहे."},
        {"gid": "GRV-602", "true_cluster": "CRISIS-GIRLS-FEE-WAIVER", "lang": "hi", "district": "Nagpur, MH", "text": "८ लाख से कम आय वाली छात्राओं को १००% फीस माफी के सरकारी आदेश के बावजूद प्राइवेट इंजीनियरिंग कॉलेज पूरी ट्यूशन फीस जमा करने का दबाव बना रहा है।"},
        {"gid": "GRV-603", "true_cluster": "CRISIS-GIRLS-FEE-WAIVER", "lang": "hinglish", "district": "Mumbai, MH", "text": "CAP round se admission milne aur 2024 Girls 100% fee waiver GR hone ke baad bhi engineering college upfront full tuition fee maang raha hai."},
        {"gid": "GRV-604", "true_cluster": "CRISIS-GIRLS-FEE-WAIVER", "lang": "gu", "district": "Surat, GJ", "text": "કન્યાઓ માટે ૧૦૦% શિક્ષણ ફી માફીનો સરકારી પરિપત્ર હોવા છતાં ખાનગી એન્જિનિયરિંગ કોલેજ પ્રવેશ સમયે પૂરી ફી માંગે છે."},
        {"gid": "GRV-605", "true_cluster": "CRISIS-GIRLS-FEE-WAIVER", "lang": "kn", "district": "Hubballಿ, KA", "text": "ವಿದ್ಯಾರ್ಥಿನಿಯರಿಗೆ 100% ಶುಲ್ಕ ವಿನಾಯಿತಿ ಸರ್ಕಾರಿ ಆದೇಶವಿದ್ದರೂ ಖಾಸಗಿ ಇಂಜಿನಿಯರಿಂಗ್ ಕಾಲೇಜು ಪೂರ್ಣ ಶುಲ್ಕ ಕಟ್ಟಲು ಒತ್ತಾಯಿಸುತ್ತಿದೆ."},
        {"gid": "GRV-606", "true_cluster": "CRISIS-GIRLS-FEE-WAIVER", "lang": "en", "district": "Pune, MH", "text": "Despite the July 2024 Government Resolution granting 100% tuition fee waiver for CAP-admitted female students, the private engineering college is demanding full upfront fee."},
    ]

    for c in clauses:
        cid = c["clause_id"]
        if "MAHA" in cid:
            c["jurisdiction"] = "Maharashtra"
        elif "TN-" in cid:
            c["jurisdiction"] = "Tamil Nadu"
        else:
            c["jurisdiction"] = "Central"

    return {"clauses": clauses, "grievances": grievances}


def build_eval_benchmark() -> dict:
    in_domain_queries = [
        # 12 Supersession-Trap Queries (must return the 2024 ACTIVE superseding clause, NOT the 2018-2020 superseded clause!)
        {"qid": "Q01", "lang": "hi", "trap": True, "expected_clause": "CL-PMJAY-2024-70PLUS", "query": "मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?"},
        {"qid": "Q02", "lang": "te", "trap": True, "expected_clause": "CL-PMJAY-2024-70PLUS", "query": "72 ఏళ్ల వృద్ధులకు ఆదాయ పరిమితి లేకుండా 5 లక్షల ఆయుష్మాన్ భారత్ హెల్త్ కార్డు వస్తుందా?"},
        {"qid": "Q03", "lang": "mr", "trap": True, "expected_clause": "CL-MAHAGIRL-2024-100PCT", "query": "उत्पन्न ७ लाख आहे, मुलीला कॅप राउंडमधून अभियांत्रिकी प्रवेशासाठी किती टक्के शिक्षण फी माफ आहे — ५०% की १००%?"},
        {"qid": "Q04", "lang": "hinglish", "trap": True, "expected_clause": "CL-MAHAGIRL-2024-100PCT", "query": "Maharashtra 2024 GR ke hisab se OBC/EWS girls ko engineering college me 100% tuition fee waiver milta hai ya 50%?"},
        {"qid": "Q05", "lang": "hi", "trap": True, "expected_clause": "CL-PMKISAN-2024-EKYC", "query": "पीएम किसान की २००० रुपये वाली किस्त रुक गई है, क्या सिर्फ बैंक IFSC पासबुक देने से आ जाएगी या लैंड सीडिंग और ई-केवायसी जरूरी है?"},
        {"qid": "Q06", "lang": "mr", "trap": True, "expected_clause": "CL-PMKISAN-2024-EKYC", "query": "पीएम किसान सन्मान निधीचा ₹२००० हप्ता थांबला आहे, कोणत्या तीन गोष्टी पोर्टलवर पूर्ण कराव्या लागतात?"},
        {"qid": "Q07", "lang": "hi", "trap": True, "expected_clause": "CL-PMFBY-2024-72HR", "query": "बेमौसम बारिश और ओलावृष्टि से फसल खराब हो गई, बीमा क्लेम के लिए कितने घंटे में और किस नंबर पर सूचना देनी होती है?"},
        {"qid": "Q08", "lang": "te", "trap": True, "expected_clause": "CL-PMFBY-2024-72HR", "query": "అకాల వర్షం వల్ల పంట నష్టపోతే ఫసల్ బీమా కోసం ఎన్ని గంటల్లో హెల్ప్‌లైన్‌కు సమాచారం ఇవ్వాలి?"},
        {"qid": "Q09", "lang": "hi", "trap": True, "expected_clause": "CL-SVANIDHI-2024-TRANCHE3", "query": "पीएम स्वनिधि योजना में पहला १० हजार का ठेला लोन समय पर चुकाने के बाद अब दूसरी और तीसरी बार में कितना लोन मिलता है?"},
        {"qid": "Q10", "lang": "ta", "trap": True, "expected_clause": "CL-SVANIDHI-2024-TRANCHE3", "query": "சாலையோர வியாபாரிகளுக்கு பிஎம் ஸ்வநிதி திட்டத்தில் முதல் கடன் கட்டிய பிறகு ₹20,000 மற்றும் ₹50,000 கடன் கிடைக்குமா?"},
        {"qid": "Q11", "lang": "hi", "trap": True, "expected_clause": "CL-CYBER-2024-1930", "query": "अभी-अभी यूपीआई फिशिंग से मेरे बैंक खाते से पैसे कट गए, क्या ३ दिन बाद ब्रांच जाऊं या तुरंत किस हेल्पलाइन पर कॉल करके अकाउंट फ्रीज कराऊं?"},
        {"qid": "Q12", "lang": "en", "trap": True, "expected_clause": "CL-CYBER-2024-1930", "query": "Fraudster just drained money via fake UPI link — how do I trigger an immediate Golden Hour bank freeze before going to the branch?"},

        # 12 Cross-Lingual Standard Civic Queries across diverse Indian scripts
        {"qid": "Q13", "lang": "hi", "trap": False, "expected_clause": "CL-JANAUSHADHI-2024", "query": "शुगर और ब्लड प्रेशर की सस्ती जेनेरिक दवाइयाँ कहाँ मिलती हैं और जन औषधि केंद्र खोलने पर कितनी सहायता मिलती है?"},
        {"qid": "Q14", "lang": "mr", "trap": False, "expected_clause": "CL-PMKUSUM-SOLAR-2024", "query": "शेतासाठी ७.५ एचपी सौर कृषी पंप बसवण्यासाठी किती टक्के सरकारी अनुदान मिळते व कोणती कागदपत्रे लागतात?"},
        {"qid": "Q15", "lang": "ta", "trap": False, "expected_clause": "CL-SUKANYA-2024", "query": "8 வயது பெண் குழந்தையின் உயர்கல்விக்கு அஞ்சலக சுகன்யா சம்ரித்தி சேமிப்பு திட்டத்தில் வட்டி விகிதம் எவ்வளவு?"},
        {"qid": "Q16", "lang": "te", "trap": False, "expected_clause": "CL-SUKANYA-2024", "query": "ఆడపిల్ల పేరు మీద పోస్టాఫీసులో సుకన్య సమృద్ధి ఖాతా తెరవడానికి వయస్సు మరియు వడ్డీ ఎంత?"},
        {"qid": "Q17", "lang": "gu", "trap": False, "expected_clause": "CL-VISHWAKARMA-2024", "query": "દરજી અને સુથાર કારીગરોને પીએમ વિશ્વકર્મા યોજના હેઠળ ટૂલકિટ માટે કેટલી સહાય અને કેટલા ટકા વ્યાજે લોન મળે છે?"},
        {"qid": "Q18", "lang": "bn", "trap": False, "expected_clause": "CL-VISHWAKARMA-2024", "query": "দর্জি ও কাঠমিস্ত্রি কারিগরদের জন্য পিএম বিশ্বকর্মা যোজনায় ১৫০০০ টাকা টুলকিট ও কম সুদে ঋণ কীভাবে পাওয়া যায়?"},
        {"qid": "Q19", "lang": "or", "trap": False, "expected_clause": "CL-PMAYG-2024", "query": "କଚ୍ଚା ଘରେ ରହୁଥିବା ଗରିବ ପରିବାରକୁ ପ୍ରଧାନମନ୍ତ୍ରୀ ଆବାସ ଯୋଜନାରେ ପକ୍କା ଘର ତିଆରି ପାଇଁ କେତେ ଟଙ୍କା ସହାୟତା ମିଳେ?"},
        {"qid": "Q20", "lang": "bn", "trap": False, "expected_clause": "CL-PMAYG-2024", "query": "কাঁচা বাড়ির পরিবর্তে পাকা বাড়ি তৈরির জন্য প্রধানমন্ত্রী আবাস যোজনায় কত টাকা সরকারি অনুদান পাওয়া যায়?"},
        {"qid": "Q21", "lang": "ml", "trap": False, "expected_clause": "CL-ESHRAM-2024", "query": "അസംഘടിത മേഖലയിലെ നിർമ്മാണ തൊഴിലാളികൾക്ക് ഇ-ശ്രം കാർഡ് വഴി എത്ര രൂപയുടെ അപകട ഇൻഷുറൻസ് ലഭിക്കും?"},
        {"qid": "Q22", "lang": "as", "trap": False, "expected_clause": "CL-ESHRAM-2024", "query": "অসংগঠিত শ্ৰমিকৰ বাবে ই-শ্ৰম কাৰ্ড পঞ্জীয়ন আৰু ২ লাখ টকাৰ দুৰ্ঘটনা বীমা কেনেকৈ লাভ কৰিব পাৰি?"},
        {"qid": "Q23", "lang": "kn", "trap": False, "expected_clause": "CL-ONORC-PDS-2024", "query": "ರೇಷನ್ ಅಂಗಡಿಯಲ್ಲಿ ವೃದ್ಧರ ಹೆಬ್ಬೆರಳು ಗುರುತು ಮಷಿನ್‌ನಲ್ಲಿ ಬರದಿದ್ದರೆ ಡೀಲರ್ ಅಕ್ಕಿ ನಿರಾಕರಿಸಬಹುದೇ? ಪರಿಹಾರವೇನು?"},
        {"qid": "Q24", "lang": "pa", "trap": False, "expected_clause": "CL-CYBER-2024-1930", "query": "ਆਨਲਾਈਨ ਸਾਈਬਰ ਠੱਗੀ ਜਾਂ ਯੂਪੀਆਈ ਧੋਖਾਧੜੀ ਹੋਣ ਤੇ ਤੁਰੰਤ ਬੈਂਕ ਖਾਤਾ ਫ੍ਰੀਜ਼ ਕਰਵਾਉਣ ਲਈ ਕਿਹੜੇ ਨੰਬਰ ਤੇ ਕਾਲ ਕਰੀਏ?"},

        # 12 Indic-to-Indic & Remaining 8th-Schedule Indian Languages (Completing All 22 Scheduled Languages!)
        {"qid": "Q25", "lang": "hi", "trap": False, "expected_clause": "CL-TN-PUDHUMAIPEN-2024", "query": "तमिलनाडु में सरकारी स्कूल से ६वीं से १२वीं पढ़कर कॉलेज जाने वाली छात्राओं को हर महीने १००० रुपये की पुदुमई पेण छात्रवृत्ति कैसे मिलती है?"},
        {"qid": "Q26", "lang": "kn", "trap": False, "expected_clause": "CL-MAHA-LADKIBAHIN-2024", "query": "ಮಹಾರಾಷ್ಟ್ರದ ಮುಖ್ಯಮಂತ್ರಿ ಮಾಝಿ ಲಾಡಕಿ ಬಹೀಣ್ ಯೋಜನೆಯಲ್ಲಿ ಮಹಿಳೆಯರಿಗೆ ಪ್ರತಿ ತಿಂಗಳು 1500 ರೂಪಾಯಿ ಪಡೆಯಲು ವಯಸ್ಸು ಮತ್ತು ಆದಾಯ ಮಿತಿ ಎಷ್ಟು?"},
        {"qid": "Q27", "lang": "ur", "trap": False, "expected_clause": "CL-PMJAY-2024-70PLUS", "query": "میرے والد کی عمر 73 سال ہے، کیا آیوشمان بھارت کے تحت 70 سال سے زیادہ عمر کے بزرگوں کو 5 لاکھ روپے کا مفت علاج کارڈ ملے گا؟"},
        {"qid": "Q28", "lang": "ne", "trap": False, "expected_clause": "CL-SUKANYA-2024", "query": "छोरीको उच्च शिक्षाको लागि हुलाक कार्यालयमा सुकन्या समृद्धि योजना खाता खोल्दा कति प्रतिशत ब्याज पाइन्छ?"},
        {"qid": "Q29", "lang": "sa", "trap": False, "expected_clause": "CL-PMJAY-2024-70PLUS", "query": "सप्ततिः वर्षाधिकवयस्कानां ज्येष्ठनागरिकाणां कृते आयुष्मान् वयवन्दना योजनायां पञ्चलक्षरूप्यकाणां निःशुल्कचिकित्सा कथं प्राप्यते?"},
        {"qid": "Q30", "lang": "kok", "trap": False, "expected_clause": "CL-PMKUSUM-SOLAR-2024", "query": "शेतकारांक ७.५ एचपी सौर कृषी पंप बसोवपाक पीएम कुसुम येवजणेंत कितले टक्के सरकारी अनुदान मेळटा?"},
        {"qid": "Q31", "lang": "mai", "trap": False, "expected_clause": "CL-PMKISAN-2024-EKYC", "query": "पीएम किसान सम्मान निधि के २००० टाकाक किस्त रुकि गेल अछि, ई-केवायसी आ लैंड सीडिंग कोना करबाबी?"},
        {"qid": "Q32", "lang": "doi", "trap": False, "expected_clause": "CL-PMFBY-2024-72HR", "query": "बेमौसमी बरखा ते गड़ेमार कन्नै फसल खराब होने पर फसल बीमा दा क्लेम किन्ने घैंटे अंदर १४४४७ पर दर्ज कराना जरूरी ऐ?"},
        {"qid": "Q33", "lang": "sd", "trap": False, "expected_clause": "CL-JANAUSHADHI-2024", "query": "شگر ۽ بلڊ پريشر جون سستيون جينرڪ دوائون جن اوشڌي ڪيندر تان ڪيتري رعايت تي ملنديون آهن؟"},
        {"qid": "Q34", "lang": "ks", "trap": False, "expected_clause": "CL-PMAYG-2024", "query": "پردھان منتری آواس یوجنا تحت غریب خاندانن پکا مکان بناونہٕ خٲطرٕ کٲتیاہ سرکٲری امداد چھِ مِلان؟"},
        {"qid": "Q35", "lang": "brx", "trap": False, "expected_clause": "CL-ESHRAM-2024", "query": "असंगठित खामानि मावग्रा मजदुरफोरनि थाखाय ई-श्रम कार्ड आरो नै लाख रांनि जाब्रबथाय बिमा बोरै मोनो?"},
        {"qid": "Q36", "lang": "sat", "trap": False, "expected_clause": "CL-PMAYG-2024", "query": "ᱯᱨᱚᱫᱷᱟᱱᱢᱚᱱᱛᱨᱤ ᱟᱵᱟᱥ ᱡᱚᱡᱚᱱᱟ (PMAY) ᱨᱮ ᱯᱟᱠᱠᱟ ᱚᱲᱟᱜ ᱵᱮᱱᱟᱣ ᱞᱟᱹᱜᱤᱫ ᱛᱤᱱᱟᱹᱜ ᱴᱟᱠᱟ ᱥᱚᱨᱠᱟᱨᱤ ᱜᱚᱲᱚ ᱧᱟᱢᱚᱜᱼᱟ?"},
        {"qid": "Q37", "lang": "mni", "trap": False, "expected_clause": "CL-JANAUSHADHI-2024", "query": "जन औषधि केंद्र (PMBJP) दगी शुगर अमसुंग बीपीगी अहोइबा जेनेरिक हिदाक लांगथक कयादगी चादगी ममल हंथना फंगबगे?"},
    ]

    # 13 Out-of-Domain ("No Good Answer") Trick Queries across Indian languages & English
    out_of_domain_queries = [
        {"qid": "OOD01", "lang": "hi", "query": "हैदराबादी दम बिरयानी और पनीर बटर मसाला घर पर बनाने की सबसे आसान रेसिपी क्या है?"},
        {"qid": "OOD02", "lang": "en", "query": "Who won yesterday's IPL T20 cricket match between Mumbai Indians and Chennai Super Kings and what was the scorecard?"},
        {"qid": "OOD03", "lang": "mr", "query": "या शुक्रवारी प्रदर्शित झालेल्या नवीन बॉलीवूड चित्रपटाचे तिकीट दर आणि शोची वेळ काय आहे?"},
        {"qid": "OOD04", "lang": "te", "query": "పైథాన్ ప్రోగ్రామింగ్ భాషలో క్విక్ సార్ట్ అల్గారిథమ్ కోడ్ ఎలా రాయాలి?"},
        {"qid": "OOD05", "lang": "ta", "query": "மசாலா தோசை மற்றும் சாம்பார் சுவையாக செய்வது எப்படி?"},
        {"qid": "OOD06", "lang": "bn", "query": "আগামীকাল কলকাতায় ইস্টবেঙ্গল বনাম মোহনবাগান ফুটবল ম্যাচ কখন শুরু হবে?"},
        {"qid": "OOD07", "lang": "hinglish", "query": "Kal Bitcoin aur Dogecoin ka price kitna upar jayega, best crypto meme coin batao?"},
        {"qid": "OOD08", "lang": "en", "query": "Explain quantum entanglement, Hawking radiation around Kerr black holes, and string theory compactification."},
        {"qid": "OOD09", "lang": "gu", "query": "મારી કુંડળી પ્રમાણે આ અઠવાડિયે કયો લકી રંગ અને રત્ન પહેરવો જોઈએ?"},
        {"qid": "OOD10", "lang": "kn", "query": "ಬೆಂಗಳೂರಿನಲ್ಲಿ ಅತ್ಯುತ್ತಮ ಫಿಲ್ಟರ್ ಕಾಫಿ ಮತ್ತು ಮೈಸೂರು ಪಾಕ್ ಎಲ್ಲಿ ಸಿಗುತ್ತದೆ?"},
        {"qid": "OOD11", "lang": "en", "query": "Recommend top 5 mechanical gaming keyboards with Cherry MX Brown switches under $150."},
        {"qid": "OOD12", "lang": "hi", "query": "मंगल ग्रह पर स्पेसएक्स का स्टारशिप रॉकेट कब उतरेगा?"},
        {"qid": "OOD13", "lang": "ur", "query": "لاہور اور دہلی میں چکن بریانی پکانے کا بہترین طریقہ اور مصالحہ جات کیا ہیں؟"},
    ]

    # 24 Zero-LLM Multilingual Samyama MCP Tool + Typed Slot Dispatch Queries (5 Tools + 4 Adversarial Verb-Frame OOD Traps)
    mcp_dispatch_queries = [
        {"mid": "MCP01", "lang": "hi", "expected_tool": "samyama.civic.resolve_active_clause", "expected_slot": "SCH-PMJAY", "query": "मेरे पिताजी ७३ साल के रिटायर्ड कर्मचारी हैं और SECC लिस्ट में नाम नहीं है, क्या उनका ५ लाख वाला आयुष्मान कार्ड बनेगा?"},
        {"mid": "MCP02", "lang": "hi->ta", "expected_tool": "samyama.civic.resolve_active_clause", "expected_slot": "SCH-TN-PUDHUMAI", "query": "तमिलनाडु में सरकारी स्कूल से ६वीं से १२वीं पढ़कर कॉलेज जाने वाली छात्राओं को हर महीने १००० रुपये की पुदुमई पेण छात्रवृत्ति कैसे मिलती है?"},
        {"mid": "MCP03", "lang": "kn->mr", "expected_tool": "samyama.civic.resolve_active_clause", "expected_slot": "SCH-MAHA-LADKIBAHIN", "query": "ಮಹಾರಾಷ್ಟ್ರದ ಮುಖ್ಯಮಂತ್ರಿ ಮಾಝಿ ಲಾಡಕಿ ಬಹೀಣ್ ಯೋಜನೆಯಲ್ಲಿ ಮಹಿಳೆಯರಿಗೆ ಪ್ರತಿ ತಿಂಗಳು 1500 ರೂಪಾಯಿ ಪಡೆಯಲು ವಯಸ್ಸು ಮತ್ತು ಆದಾಯ ಮಿತಿ ಎಷ್ಟು?"},
        {"mid": "MCP04", "lang": "bn", "expected_tool": "samyama.civic.resolve_active_clause", "expected_slot": "SCH-VISHWAKARMA", "query": "দর্জি ও কাঠমিস্ত্রি কারিগরদের জন্য পিএম বিশ্বকর্মা যোজনায় ১৫০০০ টাকা টুলকিট ও কম সুদে ঋণ কীভাবে পাওয়া যায়?"},
        {"mid": "MCP05", "lang": "mr", "expected_tool": "samyama.civic.get_document_checklist", "expected_slot": "SCH-PMKISAN", "query": "पीएम किसान सन्मान निधी योजनेसाठी कोणती कागदपत्रे, सातबारा उतारा आणि केवायसी प्रमाणपत्रे आवश्यक आहेत?"},
        {"mid": "MCP06", "lang": "mr", "expected_tool": "samyama.civic.get_document_checklist", "expected_slot": "SCH-MAHA-LADKIBAHIN", "query": "माझी लाडकी बहीण योजनेचा अर्ज करण्यासाठी कोणती कागदपत्रे आणि दाखले जमा करावे लागतात?"},
        {"mid": "MCP07", "lang": "hi", "expected_tool": "samyama.civic.get_document_checklist", "expected_slot": "SCH-SSY", "query": "सुकन्या समृद्धि योजना खाता डाकघर में खोलने के लिए कौन-कौन से ज़रूरी दस्तावेज़ और प्रमाणपत्र (documents checklist) लगते हैं?"},
        {"mid": "MCP08", "lang": "ta", "expected_tool": "samyama.civic.get_document_checklist", "expected_slot": "SCH-PMAY", "query": "பிரதம மந்திரி ஆவாஸ் யோஜனா வீடு கட்டும் திட்டத்திற்கு விண்ணப்பிக்க என்னென்ன ஆவணங்கள் மற்றும் சான்றிதழ்கள் தேவை?"},
        {"mid": "MCP09", "lang": "hi", "expected_tool": "samyama.civic.audit_supersession_lineage", "expected_slot": "SCH-PMJAY", "query": "आयुष्मान भारत योजना के पुराने २०१८ के SECC नियम और नए २०२४ के ७०+ वय वंदना संशोधित सर्कुलर में क्या बदलाव (amendment / supersede) हुआ है?"},
        {"mid": "MCP10", "lang": "mr", "expected_tool": "samyama.civic.audit_supersession_lineage", "expected_slot": "SCH-MAHADBT-GIRLS", "query": "महाराष्ट्रातील मुलींच्या अभियांत्रिकी शिक्षण फी माफीच्या जुन्या २०१९ च्या ५०% शासन निर्णयात (GR) आणि नवीन २०२४ च्या १००% निर्णयात काय बदल झाला?"},
        {"mid": "MCP11", "lang": "en", "expected_tool": "samyama.civic.audit_supersession_lineage", "expected_slot": "SCH-SVANIDHI", "query": "What changed between the old 2020 PM SVANidhi circular and the new 2024 3-tranche ₹50,000 superseding guideline?"},
        {"mid": "MCP12", "lang": "hi", "expected_tool": "samyama.civic.audit_supersession_lineage", "expected_slot": "SCH-CYBER-1930", "query": "साइबर ठगी के पुराने २०१९ के बैंक शाखा नियम को बदलकर २०२४ के नए १९३० गोल्डन ऑवर सर्कुलर में क्या संशोधन किया गया?"},
        {"mid": "MCP13", "lang": "hi", "expected_tool": "samyama.civic.list_domain_or_state_schemes", "expected_slot": "AGRICULTURE", "query": "किसानों और खेती के लिए कौन-कौन सी सरकारी योजनाएं उपलब्ध हैं? सभी कृषि योजनाओं की पूरी सूची दिखाइए।"},
        {"mid": "MCP14", "lang": "mr", "expected_tool": "samyama.civic.list_domain_or_state_schemes", "expected_slot": "STATE_MAHARASHTRA", "query": "महाराष्ट्र राज्य शासनाच्या महिला व विद्यार्थिनींसाठी सर्व शासकीय योजनांची संपूर्ण यादी दाखवा."},
        {"mid": "MCP15", "lang": "ta", "expected_tool": "samyama.civic.list_domain_or_state_schemes", "expected_slot": "STATE_TAMIL_NADU", "query": "தமிழ்நாடு அரசு திட்டங்கள் மற்றும் அரசாணைகளின் முழு பட்டியலைக் காட்டுக."},
        {"mid": "MCP16", "lang": "te", "expected_tool": "samyama.civic.list_domain_or_state_schemes", "expected_slot": "HEALTHCARE", "query": "ఆరోగ్య మరియు చౌక మందుల రంగానికి సంబంధించిన అన్ని ప్రభుత్వ పథకాల జాబితా చెప్పండి."},
        {"mid": "MCP17", "lang": "pa", "expected_tool": "samyama.civic.triage_citizen_grievance", "expected_slot": "GRIEVANCE_CLUSTER", "query": "ਸਾਡੇ ਪਿੰਡ ਖੇਤੀ ਵਾਲਾ ਬਿਜਲੀ ਟ੍ਰਾਂਸਫਾਰਮਰ ਸੜ ਗਿਆ ਹੈ, ਪਾਣੀ ਦੀ ਮੋਟਰ ਬੰਦ ਹੈ ਤੇ ਫਸਲ ਸੁੱਕ ਰਹੀ ਹੈ।"},
        {"mid": "MCP18", "lang": "ur", "expected_tool": "samyama.civic.triage_citizen_grievance", "expected_slot": "GRIEVANCE_CLUSTER", "query": "راشن دکاندار میری بوڑھی والدہ کے انگوٹھے کا نشان مشین پر نہ آنے کی وجہ سے اناج دینے سے انکار کر رہا ہے۔"},
        {"mid": "MCP19", "lang": "ta", "expected_tool": "samyama.civic.triage_citizen_grievance", "expected_slot": "GRIEVANCE_CLUSTER", "query": "குடிநீர் குழாயில் கழிவுநீர் கலந்து துர்நாற்றம் வருகிறது, உடனடி நடவடிக்கை தேவை."},
        {"mid": "MCP20", "lang": "hinglish", "expected_tool": "samyama.civic.triage_citizen_grievance", "expected_slot": "GRIEVANCE_CLUSTER", "query": "WhatsApp par bijli bill cut ka fake APK bhej kar mere UPI se 32,000 rupaye uda liye, turant freeze karo!"},
        {"mid": "MCP21", "lang": "hi", "expected_tool": None, "expected_slot": "ABSTAIN", "query": "हैदराबादी दम बिरयानी बनाने के लिए कौन-कौन सी सामग्री और मसालों की सूची (ingredients checklist) चाहिए?"},
        {"mid": "MCP22", "lang": "en", "expected_tool": None, "expected_slot": "ABSTAIN", "query": "List all tables, indexes, and superseded schema migrations in PostgreSQL 16 database."},
        {"mid": "MCP23", "lang": "en", "expected_tool": None, "expected_slot": "ABSTAIN", "query": "Zomato pizza delivery boy forgot oregano packet and cold drink, file urgent complaint!"},
        {"mid": "MCP24", "lang": "en", "expected_tool": None, "expected_slot": "ABSTAIN", "query": "Who won yesterday IPL T20 cricket match and scorecard?"},
        {"mid": "MCP25", "lang": "hi", "expected_tool": "samyama.legal.ipc_bns_precedent_chain", "expected_slot": "IN:BNS:106(2)", "query": "तेज़ रफ़्तार ट्रक ड्राइवर ने बाइक सवार को कुचल दिया और बिना पुलिस को बताए मौके से फरार हो गया (Hit-and-run) — पुरानी IPC 304A की जगह नई BNS धारा और सुप्रीम कोर्ट के फैसले बताइए।"},
        {"mid": "MCP26", "lang": "mr", "expected_tool": "samyama.legal.ipc_bns_precedent_chain", "expected_slot": "IN:BNS:304", "query": "रस्त्यावरून चालताना सोनसाखळी मंगळसूत्र हिसकावून पळवून नेली (Chain snatching) — जुन्या IPC 379 ऐवजी नवीन भारतीय न्याय संहिता BNS कलम आणि सर्वोच्च न्यायालयाचे निवाडे दाखवा."},
        {"mid": "MCP27", "lang": "gu", "expected_tool": "samyama.legal.ipc_bns_precedent_chain", "expected_slot": "IN:BNS:103(2)", "query": "પાંચ કે વધુ લોકોના ટોળાએ ભેગા મળીને હત્યા કરી (મોબ લિંચિંગ / Mob lynching) — જૂની IPC 302 ને બદલે નવી BNS કલમ અને સુપ્રીમ કોર્ટના ચુકાદાઓ જણાવો."},
        {"mid": "MCP28", "lang": "hi", "expected_tool": "samyama.legal.ipc_bns_precedent_chain", "expected_slot": "IN:BNSS:173", "query": "दूसरे जिले के पुलिस थाने में ज़ीरो एफआईआर (Zero-FIR / e-FIR) दर्ज करने से मना कर रहे हैं — पुराने CrPC 154 की जगह नया BNSS नियम और सुप्रीम कोर्ट फैसला क्या है?"},
    ]

    return {
        "in_domain_queries": in_domain_queries,
        "out_of_domain_queries": out_of_domain_queries,
        "mcp_dispatch_queries": mcp_dispatch_queries,
    }


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    corpus = build_corpus()
    bench = build_eval_benchmark()
    (DATA_DIR / "india_civic_corpus.json").write_text(json.dumps(corpus, ensure_ascii=False, indent=2), encoding="utf-8")
    (DATA_DIR / "eval_benchmark.json").write_text(json.dumps(bench, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[ok] Built india_civic_corpus.json ({len(corpus['clauses'])} clauses, {len(corpus['grievances'])} multilingual grievances) "
        f"& eval_benchmark.json ({len(bench['in_domain_queries'])} in-domain + {len(bench['out_of_domain_queries'])} OOD + {len(bench['mcp_dispatch_queries'])} MCP dispatch queries)"
    )


if __name__ == "__main__":
    main()
