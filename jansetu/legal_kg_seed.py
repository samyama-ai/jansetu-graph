"""Federated External Legal Knowledge Graph Seed (`crime-justice-kg` IPC<->BNS + `CC-BY-4.0` Supreme Court Judgments).

Sources & Redistribution Licenses:
  1. Statutory Crosswalk (`IPC 1860` / `CrPC 1973` -> `BNS 2023` / `BNSS 2023` non-bijective exact/split/merged):
     Parliament of India / IndiaCode & BPR&D Public-Domain Statutory Texts (`IN-Statutory-Public-Domain`).
  2. Supreme Court of India Precedents (`32` Judgments, Bench Judges & Topics citing IPC/CrPC sections):
     Extracted verbatim from the public `CC-BY-4.0` 2016 Indian Supreme Court Judgments KG (`legal-judgments-graph-kg`).
  3. Graph Chaining Design (`Statute Identification -> Non-Bijective BNS Split Disambiguation -> Prior Case Retrieval`):
     Validates sequential `LSI -> PCR` graph chaining (cf. Paul, Ghosh & Goyal, IIT Kharagpur / CODS 2026).
"""

LEGAL_STATUTES = [
  {
    "section_id": "IN:IPC:302",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "302",
    "status": "REPEALED_2024",
    "title": "Punishment for murder (IPC §302)",
    "max_punishment": "Death or imprisonment for life",
    "summary": "Intentional killing of a human being with mens rea culpability amounting to murder under repealed IPC 1860.",
    "keywords_multilingual": "IPC 302 धारा ३०२ हत्या कत्ल खून கொலை హత్య ಕೊಲೆ खून कलम ३०२ कत्ल की सजा murder homicide"
  },
  {
    "section_id": "IN:IPC:304A",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "304A",
    "status": "REPEALED_2024",
    "title": "Causing death by negligence (IPC §304A)",
    "max_punishment": "Imprisonment up to 2 years or fine",
    "summary": "Causing death of any person by rash or negligent act not amounting to culpable homicide under repealed IPC 1860.",
    "keywords_multilingual": "IPC 304A धारा ३०४ए लापरवाही से मौत सड़क दुर्घटना रॅश ड्रायव्हिंग अपघात અકસ્માત rash driving death by negligence"
  },
  {
    "section_id": "IN:IPC:304B",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "304B",
    "status": "REPEALED_2024",
    "title": "Dowry death (IPC §304B)",
    "max_punishment": "Minimum 7 years up to imprisonment for life",
    "summary": "Death of a woman under abnormal circumstances within 7 years of marriage preceded by dowry cruelty.",
    "keywords_multilingual": "IPC 304B धारा ३०४बी दहेज हत्या हुंडाबळी வரதட்சணை மரணம் వరకట్న మరణం dowry death"
  },
  {
    "section_id": "IN:IPC:306",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "306",
    "status": "REPEALED_2024",
    "title": "Abetment of suicide (IPC §306)",
    "max_punishment": "Imprisonment up to 10 years and fine",
    "summary": "Instigating or intentionally aiding another person to commit suicide.",
    "keywords_multilingual": "IPC 306 आत्महत्या के लिए उकसाना आत्महत्येस प्रवृत्त करणे abetment of suicide"
  },
  {
    "section_id": "IN:IPC:307",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "307",
    "status": "REPEALED_2024",
    "title": "Attempt to murder (IPC §307)",
    "max_punishment": "Imprisonment up to 10 years or life",
    "summary": "Act committed with intention or knowledge that if it caused death it would constitute murder.",
    "keywords_multilingual": "IPC 307 जानलेवा हमला हत्या का प्रयास खुनाचा प्रयत्न attempt to murder"
  },
  {
    "section_id": "IN:IPC:326",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "326",
    "status": "REPEALED_2024",
    "title": "Voluntarily causing grievous hurt by dangerous weapons (IPC §326)",
    "max_punishment": "Imprisonment for life or up to 10 years",
    "summary": "Inflicting permanent disfigurement, fracture, or grievous bodily injury using dangerous weapons.",
    "keywords_multilingual": "IPC 326 खतरनाक हथियार से गंभीर चोट गंभीर दुखापत grievous hurt dangerous weapon"
  },
  {
    "section_id": "IN:IPC:354",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "354",
    "status": "REPEALED_2024",
    "title": "Assault or criminal force to woman with intent to outrage modesty (IPC §354)",
    "max_punishment": "Imprisonment 1 to 5 years and fine",
    "summary": "Non-consensual physical assault or criminal force against a woman intending to violate bodily dignity.",
    "keywords_multilingual": "IPC 354 महिला से छेड़छाड़ विनयभंग outrage modesty assault on woman"
  },
  {
    "section_id": "IN:IPC:363",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "363",
    "status": "REPEALED_2024",
    "title": "Punishment for kidnapping (IPC §363)",
    "max_punishment": "Imprisonment up to 7 years and fine",
    "summary": "Taking or enticing a minor or person of unsound mind out of lawful guardianship.",
    "keywords_multilingual": "IPC 363 अपहरण किडनैपिंग लहान मुलाचे अपहरण kidnapping abduction"
  },
  {
    "section_id": "IN:IPC:376",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "376",
    "status": "REPEALED_2024",
    "title": "Punishment for rape (IPC §376)",
    "max_punishment": "Rigorous imprisonment minimum 10 years up to life",
    "summary": "Non-consensual sexual assault and rape punishable under repealed IPC 376.",
    "keywords_multilingual": "IPC 376 दुष्कर्म बलात्कार लैंगिक अत्याचार sexual assault rape"
  },
  {
    "section_id": "IN:IPC:379",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "379",
    "status": "REPEALED_2024",
    "title": "Punishment for theft (IPC §379)",
    "max_punishment": "Imprisonment up to 3 years or fine",
    "summary": "Dishonestly moving movable property out of possession of any person without consent under repealed IPC 379.",
    "keywords_multilingual": "IPC 379 धारा ३७९ चोरी कलम ३७९ திருட்டு దొంగతనం ಕಳ್ಳತನ ચોરી theft stolen property"
  },
  {
    "section_id": "IN:IPC:392",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "392",
    "status": "REPEALED_2024",
    "title": "Punishment for robbery (IPC §392)",
    "max_punishment": "Rigorous imprisonment up to 10 years (14 on highway)",
    "summary": "Theft or extortion accompanied by instant violence, hurt, or wrongful restraint.",
    "keywords_multilingual": "IPC 392 लूटपाट जबरी चोरी लुटमार robbery armed mugging"
  },
  {
    "section_id": "IN:IPC:395",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "395",
    "status": "REPEALED_2024",
    "title": "Punishment for dacoity (IPC §395)",
    "max_punishment": "Imprisonment for life or rigorous up to 10 years",
    "summary": "Conjoint robbery committed or attempted by five or more persons acting together.",
    "keywords_multilingual": "IPC 395 डकैती दरोडा पाच पेक्षा जास्त लोकांचा दरोडा dacoity gang robbery"
  },
  {
    "section_id": "IN:IPC:420",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "420",
    "status": "REPEALED_2024",
    "title": "Cheating and dishonestly inducing delivery of property (IPC §420)",
    "max_punishment": "Imprisonment up to 7 years and fine",
    "summary": "Fraudulently or dishonestly deceiving a person to deliver money, property, or valuable security.",
    "keywords_multilingual": "IPC 420 धारा ४२० धोखाधड़ी फसवणूक ठगी चीटिंग மோசடி फसवणूक कलम ४२० cheating financial fraud"
  },
  {
    "section_id": "IN:IPC:457",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "457",
    "status": "REPEALED_2024",
    "title": "Lurking house-trespass or house-breaking by night (IPC §457)",
    "max_punishment": "Imprisonment up to 5 years (14 if for theft)",
    "summary": "Unlawful nocturnal breaking and entering into a dwelling or building in order to commit theft.",
    "keywords_multilingual": "IPC 457 रात में घर का ताला तोड़कर चोरी घरफोडी सेंधमारी house breaking burglary"
  },
  {
    "section_id": "IN:IPC:498A",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "498A",
    "status": "REPEALED_2024",
    "title": "Cruelty by husband or relatives of husband (IPC §498A)",
    "max_punishment": "Imprisonment up to 3 years and fine",
    "summary": "Wilful domestic cruelty or harassment of a married woman linked to unlawful dowry demands.",
    "keywords_multilingual": "IPC 498A दहेज प्रताड़ना घरेलू क्रूरता सासरच्यांकडून छळ कलम ४९८अ domestic cruelty dowry harassment"
  },
  {
    "section_id": "IN:IPC:147",
    "act_code": "IN:IPC",
    "act_name": "Indian Penal Code, 1860",
    "section_number": "147",
    "status": "REPEALED_2024",
    "title": "Punishment for rioting (IPC §147)",
    "max_punishment": "Imprisonment up to 2 years or fine",
    "summary": "Use of force or violence by an unlawful assembly of five or more persons.",
    "keywords_multilingual": "IPC 147 दंगा बलवा गैरकायदेशीर जमाव rioting unlawful assembly"
  },
  {
    "section_id": "IN:CRPC:154",
    "act_code": "IN:CRPC",
    "act_name": "Code of Criminal Procedure, 1973",
    "section_number": "154",
    "status": "REPEALED_2024",
    "title": "Information in cognizable cases / FIR registration (CrPC §154)",
    "max_punishment": "Mandatory Police Procedure",
    "summary": "Recording of First Information Report (FIR) by officer in charge of a police station under repealed CrPC 1973.",
    "keywords_multilingual": "CrPC 154 एफआईआर दर्ज पुलिस थाना FIR registration police station jurisdiction"
  },
  {
    "section_id": "IN:BNS:103(1)",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "103(1)",
    "status": "ACTIVE_2024",
    "title": "Punishment for Murder (BNS §103(1))",
    "max_punishment": "Death or imprisonment for life and fine",
    "summary": "Core intentional murder offence replacing IPC 302 for individual or general culpable homicide amounting to murder.",
    "keywords_multilingual": "BNS 103(1) भारतीय न्याय संहिता धारा १०३(१) हत्या मर्डर खून व्यक्ति की हत्या intentional murder punishment"
  },
  {
    "section_id": "IN:BNS:103(2)",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "103(2)",
    "status": "ACTIVE_2024",
    "title": "Murder by Group of 5 or More Persons — Mob Lynching (BNS §103(2) Split from IPC 302)",
    "max_punishment": "Death or imprisonment for life and fine",
    "summary": "Dedicated split sub-section under BNS 103(2) when a group of five or more persons acting in concert commits murder on grounds of race, caste, community, sex, language, or personal belief (mob lynching).",
    "keywords_multilingual": "BNS 103(2) मॉब लिंचिंग भीड़ द्वारा हत्या ५ से अधिक लोगों की भीड़ ने पीट-पीटकर हत्या कर दी પાંચ કે વધુ લોકોના ટોળા દ્વારા હત્યા મોબ લિંચિંગ जमावाकडून हत्या mob lynching group of five or more murder caste community"
  },
  {
    "section_id": "IN:BNS:106(1)",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "106(1)",
    "status": "ACTIVE_2024",
    "title": "Causing Death by Rash or Negligent Act (BNS §106(1) — Enhanced from IPC 304A)",
    "max_punishment": "Imprisonment up to 5 years and fine (3 yrs for registered medical practitioner)",
    "summary": "Causing non-intentional death by rash or negligent act where offender does not flee the scene; sentence enhanced from 2 years (IPC 304A) to 5 years.",
    "keywords_multilingual": "BNS 106(1) लापरवाही से मौत ५ साल सजा निष्काळजीपणामुळे मृत्यू medical negligence rash act death"
  },
  {
    "section_id": "IN:BNS:106(2)",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "106(2)",
    "status": "ACTIVE_2024",
    "title": "Fatal Vehicular Hit-and-Run Escaping Scene Without Reporting (BNS §106(2) Split from IPC 304A)",
    "max_punishment": "Imprisonment up to 10 years and fine",
    "summary": "Split sub-offence under BNS 106(2): causing death by rash and negligent driving of a vehicle and escaping without reporting the incident to a police officer or magistrate soon after the accident.",
    "keywords_multilingual": "BNS 106(2) हिट एंड रन तेज रफ्तार ट्रक कार ड्राइवर ने कुचल दिया और बिना पुलिस को बताए मौके से फरार हो गया अपघात करून पळून जाणे हिट अँड रन હિટ એન્ડ રન விபத்து ஏற்படுத்தி தப்பி ஓடுதல் fatal hit and run driver fled scene without reporting police 10 years"
  },
  {
    "section_id": "IN:BNS:80",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "80",
    "status": "ACTIVE_2024",
    "title": "Dowry Death (BNS §80 — Replaces IPC 304B)",
    "max_punishment": "Minimum 7 years up to imprisonment for life",
    "summary": "Death of a woman within 7 years of marriage preceded by cruelty or harassment for dowry demands, prioritized in BNS Chapter V.",
    "keywords_multilingual": "BNS 80 दहेज हत्या हुंडाबळी शादी के ७ साल के भीतर दहेज प्रताड़ना से मृत्यु dowry death"
  },
  {
    "section_id": "IN:BNS:108",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "108",
    "status": "ACTIVE_2024",
    "title": "Abetment of Suicide (BNS §108 — Replaces IPC 306)",
    "max_punishment": "Imprisonment up to 10 years and fine",
    "summary": "Instigating or aiding commission of suicide by another person under BNS 108.",
    "keywords_multilingual": "BNS 108 आत्महत्या के लिए उकसाना आत्महत्येस प्रवृत्त abetment of suicide"
  },
  {
    "section_id": "IN:BNS:109",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "109",
    "status": "ACTIVE_2024",
    "title": "Attempt to Murder (BNS §109 — Replaces IPC 307)",
    "max_punishment": "Imprisonment up to 10 years or life",
    "summary": "Act committed with intention or knowledge to cause murder under BNS 109.",
    "keywords_multilingual": "BNS 109 जानलेवा हमला खुनाचा प्रयत्न attempt to murder"
  },
  {
    "section_id": "IN:BNS:118(2)",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "118(2)",
    "status": "ACTIVE_2024",
    "title": "Voluntarily Causing Grievous Hurt by Dangerous Weapons (BNS §118(2) — Replaces IPC 326)",
    "max_punishment": "Imprisonment for life or 1 to 10 years and fine",
    "summary": "Inflicting grievous hurt by dangerous weapons, fire, poison, corrosive or explosive substances.",
    "keywords_multilingual": "BNS 118(2) खतरनाक हथियार से गंभीर चोट grievous hurt dangerous weapons"
  },
  {
    "section_id": "IN:BNS:74",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "74",
    "status": "ACTIVE_2024",
    "title": "Assault or Criminal Force to Woman to Outrage Modesty (BNS §74 — Replaces IPC 354)",
    "max_punishment": "Imprisonment 1 to 5 years and fine",
    "summary": "Non-consensual physical assault against a woman violating bodily dignity in BNS Chapter V.",
    "keywords_multilingual": "BNS 74 महिला विनयभंग छेड़छाड़ assault on woman outrage modesty"
  },
  {
    "section_id": "IN:BNS:137",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "137",
    "status": "ACTIVE_2024",
    "title": "Kidnapping (BNS §137 — Replaces IPC 363)",
    "max_punishment": "Imprisonment up to 7 years and fine",
    "summary": "Unlawful kidnapping of a child or person from lawful guardianship under BNS 137.",
    "keywords_multilingual": "BNS 137 बच्चे का अपहरण किडनैपिंग kidnapping child abduction"
  },
  {
    "section_id": "IN:BNS:64",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "64",
    "status": "ACTIVE_2024",
    "title": "Punishment for Rape (BNS §64 — Replaces IPC 376)",
    "max_punishment": "Rigorous imprisonment minimum 10 years up to life",
    "summary": "Non-consensual sexual assault punishable at the head of BNS Chapter V on offences against women and children.",
    "keywords_multilingual": "BNS 64 दुष्कर्म लैंगिक अत्याचार बलात्कार punishment for rape"
  },
  {
    "section_id": "IN:BNS:303",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "303",
    "status": "ACTIVE_2024",
    "title": "Theft — With Community Service for Petty First Offence < ₹5,000 (BNS §303 Split from IPC 379)",
    "max_punishment": "Imprisonment up to 3 years (or community service if < ₹5,000 & property restored)",
    "summary": "General theft of movable property without sudden forcible grabbing from a person; introduces community service for first petty theft under ₹5,000 upon return of property.",
    "keywords_multilingual": "BNS 303 सामान्य चोरी ५००० रुपये से कम पहली छोटी चोरी सामुदायिक सेवा theft movable property community service"
  },
  {
    "section_id": "IN:BNS:304",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "304",
    "status": "ACTIVE_2024",
    "title": "Snatching — Chain / Mobile / Purse Snatching (BNS §304 Newly Split from IPC 379)",
    "max_punishment": "Imprisonment up to 3 years and fine",
    "summary": "Newly codified distinct cognizable offence split from general theft (IPC 379): sudden, quick, or forcible seizure or grabbing of movable property (gold chain, mobile phone, bag) from any person.",
    "keywords_multilingual": "BNS 304 चेन स्नैचिंग झपटमारी रस्त्यावरून चालताना सोनसाखळी मंगळसूत्र मोबाईल हिसकावून पळवून नेली चेन छीनकर भागा ચેન સ્નેચિંગ செயின் பறிப்பு గొలుసు చోరీ street chain snatching mobile purse grabbing forcible seizure"
  },
  {
    "section_id": "IN:BNS:309",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "309",
    "status": "ACTIVE_2024",
    "title": "Robbery (BNS §309 — Replaces IPC 392)",
    "max_punishment": "Rigorous imprisonment up to 10 years (14 on highway)",
    "summary": "Theft or extortion accomplished through instant violence, hurt, or fear of death.",
    "keywords_multilingual": "BNS 309 लूटपाट जबरी चोरी हथियार दिखाकर लूट robbery"
  },
  {
    "section_id": "IN:BNS:310",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "310",
    "status": "ACTIVE_2024",
    "title": "Dacoity — Consolidated Robbery by 5+ Persons (BNS §310 Merged from IPC 395/396/399/402)",
    "max_punishment": "Imprisonment for life or rigorous up to 10 years",
    "summary": "Consolidated statutory provision merging IPC 395, 396, 399, and 402 covering conjoint robbery, assembly, and preparation by five or more persons.",
    "keywords_multilingual": "BNS 310 डकैती दरोडा ५ या अधिक लोगों की डकैती dacoity consolidated"
  },
  {
    "section_id": "IN:BNS:318(4)",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "318(4)",
    "status": "ACTIVE_2024",
    "title": "Cheating & Dishonestly Inducing Delivery of Property (BNS §318(4) — Replaces IPC 420)",
    "max_punishment": "Imprisonment up to 7 years and fine",
    "summary": "Deceptive financial, investment, or property fraud inducing delivery of money or valuable security, replacing famous IPC Section 420.",
    "keywords_multilingual": "BNS 318(4) IPC 420 धोखाधड़ी ठगी आर्थिक फसवणूक पैसे हडपणे गुंतवणूक फसवणूक மோசடி cheating financial fraud inducement"
  },
  {
    "section_id": "IN:BNS:331",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "331",
    "status": "ACTIVE_2024",
    "title": "House-Trespass or Nocturnal House-Breaking (BNS §331 Merged from IPC 453–460)",
    "max_punishment": "Imprisonment up to 14 years when nocturnal for theft",
    "summary": "Consolidated residential burglary and nocturnal house-breaking provision replacing IPC 457.",
    "keywords_multilingual": "BNS 331 रात में घर का ताला तोड़कर चोरी घरफोडी सेंधमारी nocturnal house breaking burglary"
  },
  {
    "section_id": "IN:BNS:85",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "85",
    "status": "ACTIVE_2024",
    "title": "Cruelty by Husband or Relatives of Husband (BNS §85 — Replaces IPC 498A)",
    "max_punishment": "Imprisonment up to 3 years and fine",
    "summary": "Domestic cruelty and dowry-linked coercive harassment within marriage, replacing IPC 498A.",
    "keywords_multilingual": "BNS 85 IPC 498A घरेलू हिंसा दहेज प्रताड़ना सासरचा छळ कौटुंबिक छळ domestic cruelty husband relatives"
  },
  {
    "section_id": "IN:BNS:191",
    "act_code": "IN:BNS",
    "act_name": "Bharatiya Nyaya Sanhita, 2023",
    "section_number": "191",
    "status": "ACTIVE_2024",
    "title": "Rioting (BNS §191 Merged from IPC 146/147/148)",
    "max_punishment": "Imprisonment up to 2 years (5 years if armed)",
    "summary": "Consolidated rioting offence by unlawful assembly of five or more persons.",
    "keywords_multilingual": "BNS 191 दंगा बलवा सशस्त्र दंगा rioting unlawful assembly"
  },
  {
    "section_id": "IN:BNSS:173",
    "act_code": "IN:BNSS",
    "act_name": "Bharatiya Nagarik Suraksha Sanhita, 2023",
    "section_number": "173",
    "status": "ACTIVE_2024",
    "title": "Nationwide Zero-FIR & Electronic e-FIR Mandate (BNSS §173 Split from CrPC 154)",
    "max_punishment": "Binding Police Statutory Duty (Refusal Penalized)",
    "summary": "Replaces CrPC 154 to mandate nationwide Zero-FIR registration at ANY police station irrespective of territorial jurisdiction where crime occurred, plus electronic e-FIR filing signed within 3 days.",
    "keywords_multilingual": "BNSS 173 CrPC 154 ज़ीरो एफआईआर ई-एफआईआर दूसरे जिले के पुलिस थाने में FIR दर्ज करने से मना नहीं कर सकते झिरो एफआयआर कोणत्याही पोलीस स्टेशनमध्ये तक्रार ઝીરો એફઆઈઆર பூஜ்ய எஃப்ஐஆர் Zero FIR e-FIR territorial jurisdiction police station refusal"
  },
  {
    "section_id": "IN:BNSS:176(3)",
    "act_code": "IN:BNSS",
    "act_name": "Bharatiya Nagarik Suraksha Sanhita, 2023",
    "section_number": "176(3)",
    "status": "ACTIVE_2024",
    "title": "Mandatory Forensic Expert Crime-Scene Investigation & Videography (BNSS §176(3) Split from CrPC 154/157)",
    "max_punishment": "Mandatory Forensic Procedure (>=7 Year Offences)",
    "summary": "Mandates that for every offence punishable by 7 years imprisonment or more, the officer-in-charge shall cause a forensic expert to visit the crime scene to collect forensic evidence and record the process on mobile/electronic video.",
    "keywords_multilingual": "BNSS 176(3) फॉरेंसिक टीम जांच वीडियोग्राफी ७ साल से अधिक सजा वाले गंभीर अपराध में फॉरेंसिक एक्सपर्ट जांच अनिवार्य फॉरेन्सिक तपासणी forensic crime scene visit videography 7 years offence"
  }
]

LEGAL_TRANSITIONS = [
  {
    "src_id": "IN:IPC:302",
    "tgt_id": "IN:BNS:103(1)",
    "mapping_type": "exact_renumbered",
    "change_note": "Core intentional murder retained under BNS 103(1)"
  },
  {
    "src_id": "IN:IPC:302",
    "tgt_id": "IN:BNS:103(2)",
    "mapping_type": "split_specialized",
    "change_note": "Mob lynching by 5+ persons carved out from IPC 302 as dedicated sub-section BNS 103(2)"
  },
  {
    "src_id": "IN:IPC:304A",
    "tgt_id": "IN:BNS:106(1)",
    "mapping_type": "split_enhanced",
    "change_note": "Max sentence raised from 2 years (IPC 304A) to 5 years for rash/negligent death"
  },
  {
    "src_id": "IN:IPC:304A",
    "tgt_id": "IN:BNS:106(2)",
    "mapping_type": "split_specialized",
    "change_note": "Fatal vehicular hit-and-run without reporting to police/magistrate carved out at up to 10 years"
  },
  {
    "src_id": "IN:IPC:304B",
    "tgt_id": "IN:BNS:80",
    "mapping_type": "exact_renumbered",
    "change_note": "Dowry death moved to dedicated BNS Chapter V on Women & Children"
  },
  {
    "src_id": "IN:IPC:306",
    "tgt_id": "IN:BNS:108",
    "mapping_type": "exact_renumbered",
    "change_note": "Abetment of suicide retained at up to 10 years"
  },
  {
    "src_id": "IN:IPC:307",
    "tgt_id": "IN:BNS:109",
    "mapping_type": "exact_renumbered",
    "change_note": "Attempt to murder retained under BNS 109"
  },
  {
    "src_id": "IN:IPC:326",
    "tgt_id": "IN:BNS:118(2)",
    "mapping_type": "exact_renumbered",
    "change_note": "Grievous hurt by dangerous weapons consolidated under BNS 118(2)"
  },
  {
    "src_id": "IN:IPC:354",
    "tgt_id": "IN:BNS:74",
    "mapping_type": "exact_renumbered",
    "change_note": "Assault to outrage modesty prioritized in Chapter V (BNS 74)"
  },
  {
    "src_id": "IN:IPC:363",
    "tgt_id": "IN:BNS:137",
    "mapping_type": "exact_renumbered",
    "change_note": "Kidnapping consolidated under BNS 137"
  },
  {
    "src_id": "IN:IPC:376",
    "tgt_id": "IN:BNS:64",
    "mapping_type": "exact_renumbered",
    "change_note": "Rape offence moved to front of BNS Chapter V (BNS 64)"
  },
  {
    "src_id": "IN:IPC:379",
    "tgt_id": "IN:BNS:303",
    "mapping_type": "split_reformed",
    "change_note": "General theft retained; community service added for first petty offence < ₹5,000 restored"
  },
  {
    "src_id": "IN:IPC:379",
    "tgt_id": "IN:BNS:304",
    "mapping_type": "split_specialized",
    "change_note": "Street chain/mobile snatching carved out from IPC 379 into distinct cognizable offence BNS 304"
  },
  {
    "src_id": "IN:IPC:392",
    "tgt_id": "IN:BNS:309",
    "mapping_type": "exact_renumbered",
    "change_note": "Robbery renumbered to BNS 309"
  },
  {
    "src_id": "IN:IPC:395",
    "tgt_id": "IN:BNS:310",
    "mapping_type": "merged_consolidated",
    "change_note": "IPC 395, 396, 399, 402 dacoity provisions consolidated into single BNS 310"
  },
  {
    "src_id": "IN:IPC:420",
    "tgt_id": "IN:BNS:318(4)",
    "mapping_type": "exact_renumbered",
    "change_note": "Cheating dishonestly inducing delivery of property renumbered from IPC 420 to BNS 318(4)"
  },
  {
    "src_id": "IN:IPC:457",
    "tgt_id": "IN:BNS:331",
    "mapping_type": "merged_consolidated",
    "change_note": "House-trespass and nocturnal house-breaking sections consolidated into BNS 331"
  },
  {
    "src_id": "IN:IPC:498A",
    "tgt_id": "IN:BNS:85",
    "mapping_type": "exact_renumbered",
    "change_note": "Cruelty by husband or relatives moved to Chapter V (BNS 85)"
  },
  {
    "src_id": "IN:IPC:147",
    "tgt_id": "IN:BNS:191",
    "mapping_type": "merged_consolidated",
    "change_note": "IPC 146, 147, 148 rioting provisions consolidated into BNS 191"
  },
  {
    "src_id": "IN:CRPC:154",
    "tgt_id": "IN:BNSS:173",
    "mapping_type": "split_expanded",
    "change_note": "FIR section expanded to mandate nationwide Zero-FIR at any police station and electronic e-FIR"
  },
  {
    "src_id": "IN:CRPC:154",
    "tgt_id": "IN:BNSS:176(3)",
    "mapping_type": "split_expanded",
    "change_note": "Adds mandatory forensic expert crime-scene visit and videography for offences >= 7 years"
  }
]

SUPREME_COURT_PRECEDENTS = [
  {
    "case_id": "2016-1-103-111",
    "title": "Bobbili Ramakrishna Raju Yadav & Ors. v. State of Andhra Pradesh",
    "year": 2016,
    "judges": [
      "T. S. Thakur",
      "A. K. Sikri",
      "R. Banumathi"
    ],
    "topics": [
      "Dowry",
      "Quashing of Proceedings",
      "Entrustment of Property",
      "Stridhan"
    ],
    "cites_sections": [
      "IN:IPC:304B",
      "IN:IPC:498A"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-1059-1070",
    "title": "TEKAN ALIAS TEKRAM v. STATE OF MADHYA PRADESH",
    "year": 2016,
    "judges": [
      "M. Y. Eqbal",
      "Arun Mishra"
    ],
    "topics": [
      "Rape",
      "Victim Compensation",
      "Disability Rights",
      "Rehabilitation"
    ],
    "cites_sections": [
      "IN:IPC:376"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-1080-1083",
    "title": "State of Madhya Pradesh v. Rajaram, Udaibhan and Hakim Singh",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Shiva Kirti Singh"
    ],
    "topics": [
      "Sentencing Principles",
      "Undue Leniency",
      "Deterrence",
      "Quantum of Punishment"
    ],
    "cites_sections": [
      "IN:IPC:307",
      "IN:IPC:326"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-137-150",
    "title": "Susanta Das & Ors. v. State of Orissa",
    "year": 2016,
    "judges": [
      "Fakir Mohamed Ibrahim Kalifulla",
      "Uday Umesh Lalit"
    ],
    "topics": [
      "Common Intention",
      "Murder and Grievous Hurt",
      "Appreciation of Evidence",
      "Eyewitness Testimony"
    ],
    "cites_sections": [
      "IN:IPC:302",
      "IN:IPC:307",
      "IN:IPC:326"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-179-186",
    "title": "State of Assam v. Ramen Dowarah",
    "year": 2016,
    "judges": [
      "A. N. Joseph",
      "Arun Mishra"
    ],
    "topics": [
      "Rape",
      "Murder",
      "Dying Declaration",
      "Consensual Sexual Intercourse"
    ],
    "cites_sections": [
      "IN:IPC:302",
      "IN:IPC:376"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-194-206",
    "title": "Dharam Pal v. State of Haryana & Ors.",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Prafulla C. Pant"
    ],
    "topics": [
      "Transfer of Criminal Investigation",
      "Re-investigation",
      "Fair Trial",
      "Victim Rights"
    ],
    "cites_sections": [
      "IN:IPC:376"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-207-215",
    "title": "Supreme Court Women Lawyers Association (SCWLA) v. Union of India & Anr.",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "N. V. Ramana"
    ],
    "topics": [
      "Child sexual abuse",
      "Chemical castration",
      "Judicial vs. legislative power",
      "Fundamental rights enforcement"
    ],
    "cites_sections": [
      "IN:IPC:354",
      "IN:IPC:376"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-468-483",
    "title": "RAM SARAN VARSHNEY AND OTHERS v. STATE OF UTTAR PRADESH AND ANOTHER",
    "year": 2016,
    "judges": [
      "Jagdish Singh Khehar",
      "N. V. Ramana"
    ],
    "topics": [
      "Dowry Harassment",
      "Quashing of Criminal Proceedings",
      "Further Investigation",
      "Marriage and Divorce"
    ],
    "cites_sections": [
      "IN:IPC:498A"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-49-55",
    "title": "State of Rajasthan v. Ram Kailash alias Ram Vilas",
    "year": 2016,
    "judges": [
      "M. Y. Eqbal",
      "Arun Mishra"
    ],
    "topics": [
      "Murder vs Culpable Homicide",
      "Doctrine of Transfer of Malice",
      "Intent and Knowledge in Criminal Law",
      "Arms Act Offences"
    ],
    "cites_sections": [
      "IN:IPC:302"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-555-563",
    "title": "DARSHAN SINGH v. STATE OF PUNJAB",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Prafulla C. Pant"
    ],
    "topics": [
      "Criminal Appeal Jurisdiction",
      "Plea of Alibi",
      "Eyewitness Testimony",
      "Murder"
    ],
    "cites_sections": [
      "IN:IPC:302",
      "IN:IPC:307"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-623-650",
    "title": "S. P. Gupta and Anr.",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "N. V. Ramana"
    ],
    "topics": [
      "Withdrawal of Prosecution",
      "Abuse of Process of Court",
      "Criminal Procedure",
      "Victim's Rights"
    ],
    "cites_sections": [
      "IN:IPC:420"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-1-913-930",
    "title": "SADHU SARAN SINGH v. STATE OF U.P. AND ORS.",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "N. V. Ramana"
    ],
    "topics": [
      "Appeal against acquittal",
      "Appellate court's power to interfere",
      "Ocular evidence versus medical evidence",
      "Absence of independent witness"
    ],
    "cites_sections": [
      "IN:IPC:147",
      "IN:IPC:302",
      "IN:IPC:307"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-11-509-520",
    "title": "K.V. Prakash Babu v. State of Karnataka",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Amitava Roy"
    ],
    "topics": [
      "Mental Cruelty",
      "Abetment to Suicide",
      "Extra-marital Relationship",
      "Dowry Harassment"
    ],
    "cites_sections": [
      "IN:IPC:306"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-12-131-144",
    "title": "State of Uttar Pradesh v. Subhash Chandra Jaiswal",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Amitava Roy"
    ],
    "topics": [
      "Judicial Restraint",
      "Separation of Powers",
      "Writ Jurisdiction",
      "Police Administration"
    ],
    "cites_sections": [
      "IN:IPC:420"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-2-1060-1073",
    "title": "Amal Kumar Jha v. State of Chhattisgarh & Anr.",
    "year": 2016,
    "judges": [
      "V. Gopala Gowda",
      "Arun Mishra"
    ],
    "topics": [
      "Sanction for prosecution of public servants",
      "Quashing of criminal proceedings",
      "Discharge of official duty",
      "Criminal negligence"
    ],
    "cites_sections": [
      "IN:IPC:304A"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-2-128-143",
    "title": "Anant Prakash Sinha @ Anant Sinha v. State of Haryana & Anr.",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Shiva Kirti Singh"
    ],
    "topics": [
      "Addition or alteration of charge",
      "Criminal breach of trust",
      "Dowry harassment",
      "Right to fair trial"
    ],
    "cites_sections": [
      "IN:IPC:498A"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-2-284-291",
    "title": "Shahid Khan v. State of Rajasthan",
    "year": 2016,
    "judges": [
      "Jagdish Singh Khehar",
      "C. Nagappan"
    ],
    "topics": [
      "Murder",
      "Eyewitness Testimony",
      "Delay in Recording Statement",
      "Corroboration of Evidence"
    ],
    "cites_sections": [
      "IN:IPC:147",
      "IN:IPC:302"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-2-486-503",
    "title": "State Through CBI, Chennai v. Arul Kumar",
    "year": 2016,
    "judges": [
      "A. K. Sikri",
      "R. K. Agrawal"
    ],
    "topics": [
      "Tender of pardon",
      "Approver confessional statement",
      "Jurisdiction of Magistrate vs. Special Judge",
      "Commitment proceedings"
    ],
    "cites_sections": [
      "IN:IPC:420"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-2-570-582",
    "title": "State of Karnataka v. Dattaraj & Others",
    "year": 2016,
    "judges": [
      "Jagdish Singh Khehar",
      "S. A. Bobde"
    ],
    "topics": [
      "Dowry Death",
      "Cruelty by Husband and Relatives",
      "Evidence and Witness Testimony",
      "Customary Gifts Versus Dowry"
    ],
    "cites_sections": [
      "IN:IPC:304B",
      "IN:IPC:498A"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-2-675-681",
    "title": "B. VIRUPAKSHAIH v. STATE OF KARNATAKA AND ORS.",
    "year": 2016,
    "judges": [
      "Pinaki Chandra Ghose",
      "R.K. Agrawal"
    ],
    "topics": [
      "Criminal Conspiracy",
      "Witness Credibility",
      "Recovery of Weapons",
      "Benefit of Doubt"
    ],
    "cites_sections": [
      "IN:IPC:147",
      "IN:IPC:302"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-2-867-871",
    "title": "Ramesh Kumar @Babla v. State of Punjab",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Shiva Kirti Singh"
    ],
    "topics": [
      "Attempt to Murder",
      "Voluntarily Causing Hurt",
      "Grievous and Simple Hurt",
      "Probation of Offenders Act"
    ],
    "cites_sections": [
      "IN:IPC:307",
      "IN:IPC:326"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-3-145-158",
    "title": "Satish Shetty v. State of Karnataka",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Shiva Kirti Singh"
    ],
    "topics": [
      "Dowry Death",
      "Cruelty by Husband",
      "Abetment to Suicide",
      "Presumption under Section 113A"
    ],
    "cites_sections": [
      "IN:IPC:304B",
      "IN:IPC:306",
      "IN:IPC:498A"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-3-181-186",
    "title": "STATE OF HARYANA v. HUSSAIN",
    "year": 2016,
    "judges": [
      "Abhay Manohar Sapre",
      "Ashok Bhushan"
    ],
    "topics": [
      "Criminal Appeal against Acquittal",
      "Re-appreciation of Evidence",
      "Appreciation of Evidence",
      "House Breaking by Night"
    ],
    "cites_sections": [
      "IN:IPC:457"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-3-379-389",
    "title": "R. RACHAIAH V. HOME SECRETARY, BANGALORE",
    "year": 2016,
    "judges": [
      "A. K. Sikri",
      "R.K. Agrawal"
    ],
    "topics": [
      "Alteration of charges",
      "Recall of witnesses",
      "Cross-examination",
      "Vitiation of trial"
    ],
    "cites_sections": [
      "IN:IPC:302",
      "IN:IPC:306"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-3-492-499",
    "title": "SUJATHA RAVI KIRAN @ SUJATASAHU V. STATE OF KERALA & ORS.",
    "year": 2016,
    "judges": [
      "T. S. Thakur",
      "R. Banumathi",
      "Uday Umesh Lalit"
    ],
    "topics": [
      "Transfer of Criminal Cases",
      "Quashing of Proceedings",
      "CBI Investigation",
      "Domestic Violence"
    ],
    "cites_sections": [
      "IN:IPC:354",
      "IN:IPC:498A"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-3-561-567",
    "title": "TATTU LODHI @ PANCHAM LODHI v. STATE OF MADHYA PRADESH",
    "year": 2016,
    "judges": [
      "J. Chelameswar",
      "Shiva Kirti Singh",
      "Abhay Manohar Sapre"
    ],
    "topics": [
      "Circumstantial Evidence",
      "Rape of Minor",
      "Murder",
      "Death Penalty"
    ],
    "cites_sections": [
      "IN:IPC:302",
      "IN:IPC:363"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-5-335-359",
    "title": "C.B.I. & ANR. v. SPS Rathore",
    "year": 2016,
    "judges": [
      "V. Gopala Gowda",
      "R.K. Agrawal"
    ],
    "topics": [
      "Outraging modesty",
      "Delay in lodging complaint",
      "Eye witness testimony",
      "Handwriting expert evidence"
    ],
    "cites_sections": [
      "IN:IPC:354"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-5-438-451",
    "title": "B.A. UMESH v. REGISTRAR GENERAL, HIGH COURT OF KARNATAKA",
    "year": 2016,
    "judges": [
      "Ranjan Gogoi",
      "Prafulla C. Pant",
      "A. M. Khanwilkar"
    ],
    "topics": [
      "Death Penalty",
      "Sentencing",
      "Child Witness Testimony",
      "Aggravating and Mitigating Circumstances"
    ],
    "cites_sections": [
      "IN:IPC:302",
      "IN:IPC:376",
      "IN:IPC:392"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-5-957-971",
    "title": "AJAY KUMAR SINGH v. THE FLAG OFFICER COMMANDING-IN-CHIEF & ORS.",
    "year": 2016,
    "judges": [
      "T. S. Thakur",
      "R. Banumathi"
    ],
    "topics": [
      "Criminal Appeal",
      "Service Law",
      "Reinstatement",
      "Court Martial"
    ],
    "cites_sections": [
      "IN:IPC:392"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-7-154-175",
    "title": "MANOJ KUMAR SHARMA & ORS. v. STATE OF CHHATTISGARH & ANR.",
    "year": 2016,
    "judges": [
      "Madan B. Lokur",
      "R.K. Agrawal"
    ],
    "topics": [
      "Quashing of FIR",
      "Territorial Jurisdiction",
      "Delay in Lodging FIR",
      "Inquiry vs Investigation under CrPC"
    ],
    "cites_sections": [
      "IN:CRPC:154",
      "IN:IPC:304B",
      "IN:IPC:498A"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-8-166-176",
    "title": "Benson v. State of Kerala",
    "year": 2016,
    "judges": [
      "Dipak Misra",
      "Uday Umesh Lalit"
    ],
    "topics": [
      "Concurrent Sentencing",
      "Judicial Discretion",
      "Criminal Procedure",
      "Theft"
    ],
    "cites_sections": [
      "IN:IPC:379",
      "IN:IPC:392"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  },
  {
    "case_id": "2016-8-334-362",
    "title": "HARPAL SINGH @ CHHOTA v. STATE OF PUNJAB",
    "year": 2016,
    "judges": [
      "A. K. Sikri",
      "Amitava Roy"
    ],
    "topics": [
      "Abduction for ransom",
      "Conspiracy",
      "Kidnapping",
      "Eyewitness credibility"
    ],
    "cites_sections": [
      "IN:IPC:395"
    ],
    "source": "legal-judgments-graph-kg (Supreme Court of India 2016)",
    "license": "CC-BY-4.0"
  }
]
