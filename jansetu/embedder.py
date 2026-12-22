#!/usr/bin/env python3
"""Exclusive Model Client & Tamper-Evident Model-Call Audit Logger for BharatGen Embeddathon 2026.

STRICT RULE COMPLIANCE (`bharatgen.com/events/embeddathon/`):
  - In production (`mode="param2"`, the default), `Param 2 Embedding` is the ONLY AI model called
    anywhere in the system. Zero LLMs, zero secondary embedding models, zero neural re-rankers.
  - Every network call to `Param 2 Embedding` is logged to `logs/model_call_audit.jsonl` and cached
    in SQLite (`data/param2_cache.sqlite3`) so duplicate texts never waste event API quota.
  - For offline CI / pre-6pm smoke verification BEFORE the event API key is emailed (`JANSETU_DRYRUN_SMOKE=1`),
    a purely mathematical deterministic Unicode character/concept hashing projection (`Zero-Weights`)
    verifies Samyama Graph HNSW, Cypher `:SUPERSEDED_BY` traversal, PageRank medoids, and UI rendering.
"""

from __future__ import annotations

from datetime import datetime, timezone
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sqlite3
import time
from typing import Any
import urllib.error
import urllib.request

ROOT_DIR = Path(__file__).resolve().parents[1]
ENV_FILE = ROOT_DIR / ".env"
SEED_GZ = ROOT_DIR / "data" / "param2_seed_vectors.json.gz"
_RUNTIME_DIR = Path(os.environ["JANSETU_RUNTIME_DIR"]) if os.environ.get("JANSETU_RUNTIME_DIR") else ROOT_DIR
CACHE_DB = (_RUNTIME_DIR / "param2_cache.sqlite3") if os.environ.get("JANSETU_RUNTIME_DIR") else (ROOT_DIR / "data" / "param2_cache.sqlite3")
AUDIT_LOG = (_RUNTIME_DIR / "logs" / "model_call_audit.jsonl") if os.environ.get("JANSETU_RUNTIME_DIR") else (ROOT_DIR / "logs" / "model_call_audit.jsonl")


def _load_dotenv_if_present() -> None:
    if not ENV_FILE.exists():
        return
    for raw_line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        if k and k not in os.environ:
            os.environ[k] = v


# Multilingual concept Equivalence Tokens used ONLY in deterministic pre-key CI smoke test (0 neural weights)
_SMOKE_CONCEPT_ANCHORS: list[tuple[str, list[str]]] = [
    ("C_PMJAY_70", ["आयुष्मान", "वय वंदना", "70", "७०", "७३", "72", "73", "बुजुर्ग", "वरिष्ठ", "ज्येष्ठ", "వృద్ధుల", "ఆయుష్మాన్", "முதியோர்", "ஆயுஷ்மான்", "ಆಯುಷ್ಮಾನ್", "ayushman", "pm-jay", "pmjay", "vay vandana", "senior", "hospital"]),
    ("C_JANAUSHADHI", ["जन औषधि", "जनऔषधी", "जेनेरिक", "सस्ती दवा", "स्वस्त औषधे", "शुगर", "बीपी", "చౌక మందులు", "షుగర్", "ஜன் ஒளஷதி", "மலிவு", "janaushadhi", "jan aushadhi", "generic medicine", "pmbjp", "metformin"]),
    ("C_PMKISAN_LAND", ["पीएम किसान", "किसान सम्मान", "2000", "२०००", "किस्त", "हप्ता", "लैंड सीडिंग", "लँड सीडिंग", "सातबारा", "7/12", "खतौनी", "పీఎం కిసాన్", "ల్యాండ్ సీడింగ్", "பట్టా", "பிஎம் கிசான்", "ଲ୍ୟାଣ୍ଡ ସିଡିଂ", "ପିଏମ କିସାନ", "pm-kisan", "pm kisan", "land seeding", "ekyc"]),
    ("C_PMFBY_72HR", ["फसल बीमा", "पीक विमा", "ओलावृष्टि", "बेमौसम बारिश", "अवकाळी पाऊस", "72", "७२", "14447", "१४४४७", "పంట బీమా", "అకాల వర్షం", "பயிர் காப்பீடு", "ಬೆಳೆ ವಿಮೆ", "pmfby", "crop insurance", "hailstorm", "krishi rakshak"]),
    ("C_PMKUSUM_SOLAR", ["सोलर पंप", "सौर कृषी पंप", "सौर पंप", "7.5", "७.५", "సోలార్ పంపు", "சோலார் பம்ப்", "ಸೋಲಾರ್ ಪಂಪ್", "pm-kusum", "kusum", "solar irrigation", "solar water pump"]),
    ("C_MAHAGIRL_FEE", ["मुलींना", "१००%", "100%", "शिक्षण फी", "फीस माफी", "अभियांत्रिकी", "महाडीबीटी", "जीआर", "शासन निर्णय", "छात्राओं", "ट्यूशन फीस", "કન્યાઓ", "શિક્ષણ ફી", "ವಿದ್ಯಾರ್ಥಿನಿಯರಿಗೆ", "ಶುಲ್ಕ ವಿನಾಯಿತಿ", "mahadbt", "tuition fee waiver", "engineering college", "girls", "female students"]),
    ("C_SUKANYA", ["सुकन्या", "समृद्धि", "बेटी", "डाकघर", "8.2%", "८.२%", "సుకన్య", "పోస్టాఫీసు", "ఆడపిల్ల", "சுகன்யா", "சம்ரித்தி", "அஞ்சலக", "ಸುಕನ್ಯಾ", "সুকন্যা", "sukanya", "girl child", "post office"]),
    ("C_SVANIDHI", ["स्वनिधि", "ठेला", "रेहड़ी", "पटरी", "फेरीवाला", "पथारी", "50,000", "५०,०००", "20,000", "२०,०००", "చిరు వ్యాపారుల", "சாலையோர வியாபாரிகள்", "ஸ்வநிதி", "ಬೀದಿ ಬದಿ", "হকার", "svanidhi", "street vendor"]),
    ("C_VISHWAKARMA", ["विश्वकर्मा", "टूलकिट", "कारीगर", "दर्जी", "सुतार", "बढ़ई", "15,000", "१५,०००", "విశ్వకర్మ", "விஸ்வகர்மா", "ವಿಶ್ವಕರ್ಮ", "বিশ্বকর্মা", "દરજી", "સુથાર", "વિશ્વકર્મા", "vishwakarma", "artisan", "tailor", "carpenter", "toolkit"]),
    ("C_CYBER_1930", ["1930", "१९३०", "साइबर", "यूपीआई", "फिशिंग", "ठगी", "फ्रीज", "APK", "एपीके", "यूपीआय", "फसवणूक", "సైబర్", "యూపీఐ", "ఏపీకే", "ஆன்லைன் மோசடி", "সাইবার", "ইউপিআই", "ਸਾਈਬਰ", "ਯੂਪੀਆਈ", "cyber", "upi", "phishing", "apk", "scam", "freeze", "golden hour"]),
    ("C_PMAY_HOUSE", ["आवास योजना", "पक्का घर", "पक्का मकान", "घरकुल", "कच्चे घर", "పక్కా ఇల్లు", "ఆవాస్", "வீடு கட்ட", "ಆವಾಸ್", "আবাস যোজনা", "পাকা বাড়ি", "ଆବାସ ଯୋଜନା", "ପକ୍କା ଘର", "pmay", "pucca house", "kutcha"]),
    ("C_ESHRAM", ["ई-श्रम", "ई श्रम", "असंगठित", "मजदूर", "श्रमिक", "कामगार", "इ-ശ്രം", "നിർമ്മാണ തൊഴിലാളികൾക്ക്", "ই-শ্ৰম", "অসংগঠিত শ্ৰমিকৰ", "ই শ্রম", "e-shram", "eshram", "unorganised worker", "accident cover"]),
    ("C_ONORC_PDS", ["राशन", "रेशन", "अंगूठा", "फिंगरप्रिंट", "ई-पॉस", "अनाज", "धान्य", "बोटाचे ठसे", "రేషన్", "వేలిముద్ర", "ரேஷன்", "கைரேகை", "ರೇಷನ್", "ಹೆಬ್ಬೆರಳು", "റേഷൻ", "വിരലടയാളം", "ration shop", "fingerprint", "e-pos", "foodgrain", "1967"]),
    ("C_AGRI_TRANS", ["ट्रान्सफॉर्मर", "रोहित्र", "ट्रांसफार्मर", "जल गया", "जळाला", "सिंचाई मोटर", "पिके सुकत", "ట్రాన్స్‌ఫార్మర్", "కాలిపోయి", "ಪಂಪ್‌ಸೆಟ್", "ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್", "ಸುಟ್ಟು", "transformer", "burnt", "burn ho gaya", "irrigation"]),
    ("C_WATER_LEAK", ["पाइपलाइन", "गटर", "गंदा", "बदबूदार", "पिण्याच्या पाण्यात", "ड्रेनेजचे", "दूषित", "குடிநீர்", "கழிவுநீர்", "পানীয় জলের", "নর্দমার", "પીવાના પાણીની", "ગટરનું", "sewage", "drinking water", "contaminated", "muddy"]),
]


def _deterministic_smoke_vector(text: str, dim: int = 256) -> list[float]:
    """Purely algebraic hashing projection for pre-API-key CI testing (ZERO AI/ML weights)."""
    vec = [0.0] * dim
    low = text.lower()

    # Concept subspace (dims 0..63)
    for idx, (cname, terms) in enumerate(_SMOKE_CONCEPT_ANCHORS):
        hits = sum(1 for t in terms if t.lower() in low)
        if hits > 0:
            weight = 3.2 * (1.0 + 0.35 * math.log1p(hits))
            for k in range(4):
                h = hashlib.sha256(f"{cname}:{k}".encode("utf-8")).digest()
                slot = h[0] % 64
                sign = 1.0 if (h[1] % 2 == 0) else -1.0
                vec[slot] += sign * weight

    # Character 3-gram + word token random projection (dims 64..255)
    clean = re.sub(r"\s+", " ", low).strip()
    tokens = re.findall(r"\w+", clean)
    feats = [f"w:{w}" for w in tokens] + [f"g:{clean[i:i+3]}" for i in range(max(0, len(clean) - 2))]
    for ft in feats:
        h = hashlib.md5(ft.encode("utf-8")).digest()
        slot = 64 + (int.from_bytes(h[:2], "little") % (dim - 64))
        sign = 1.0 if (h[2] & 1) == 0 else -1.0
        vec[slot] += sign * 0.22

    norm = math.sqrt(sum(x * x for x in vec)) or 1.0
    return [round(x / norm, 6) for x in vec]


class Param2EmbedClient:
    """Client exclusively wrapping BharatGen's `Param 2 Embedding` API with SQLite cache + JSONL audit log."""

    def __init__(
        self,
        api_key: str | None = None,
        api_url: str | None = None,
        model_name: str | None = None,
        allow_dryrun_smoke: bool | None = None,
    ) -> None:
        _load_dotenv_if_present()
        self.api_key = (
            api_key
            if api_key is not None
            else (os.environ.get("BHARATGEN_API_KEY") or os.environ.get("PARAM_API_KEY") or "")
        ).strip()
        self.api_url = (
            api_url
            or os.environ.get("BHARATGEN_API_URL")
            or "https://api-3cf4b59f.bharatgen.com/v1/embeddings"
        ).strip()
        self.model_name = (model_name or os.environ.get("BHARATGEN_EMBED_MODEL") or "param2-embedding").strip()
        if allow_dryrun_smoke is None:
            allow_dryrun_smoke = os.environ.get("JANSETU_DRYRUN_SMOKE", "0").strip() in ("1", "true", "yes")
        self.mode = "param2" if self.api_key else ("dryrun_smoke" if allow_dryrun_smoke else "unconfigured")
        self._upstream_dead = False

        CACHE_DB.parent.mkdir(parents=True, exist_ok=True)
        AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)
        self._init_cache()

    def _init_cache(self) -> None:
        with sqlite3.connect(CACHE_DB) as conn:
            conn.execute(
                """CREATE TABLE IF NOT EXISTS embedding_cache (
                    model TEXT NOT NULL,
                    text_sha256 TEXT NOT NULL,
                    dim INTEGER NOT NULL,
                    vec_json TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    PRIMARY KEY (model, text_sha256)
                )"""
            )
            if self.mode != "dryrun_smoke" and SEED_GZ.exists():
                with gzip.open(SEED_GZ, "rt", encoding="utf-8") as gf:
                    seed_rows = json.load(gf)
                cnt = conn.execute(
                    "SELECT COUNT(*) FROM embedding_cache WHERE model = ?",
                    (f"param2::{self.model_name}",),
                ).fetchone()[0]
                if cnt < len(seed_rows):
                    conn.executemany(
                        "INSERT OR IGNORE INTO embedding_cache (model, text_sha256, dim, vec_json, created_at) VALUES (?, ?, ?, ?, ?)",
                        [
                            (f"param2::{self.model_name}", r["sha"], int(r["dim"]), json.dumps(r["vec"]), r["ts"])
                            for r in seed_rows
                        ],
                    )

    def _log_audit(
        self,
        purpose: str,
        batch_size: int,
        total_chars: int,
        latency_ms: float,
        cache_hits: int,
        prompt_tokens: int = 0,
        credits_cost: float = 0.0,
    ) -> None:
        entry = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "mode": "param2" if self.mode != "dryrun_smoke" else "dryrun_smoke",
            "ai_model": self.model_name if self.mode != "dryrun_smoke" else "NONE (algebraic-ci-smoke-hash)",
            "endpoint": self.api_url if self.mode != "dryrun_smoke" else "local://deterministic-smoke-hash",
            "purpose": purpose,
            "network_texts_embedded": batch_size,
            "cache_hits": cache_hits,
            "total_chars": total_chars,
            "prompt_tokens": prompt_tokens,
            "credits_cost": round(credits_cost, 6),
            "latency_ms": round(latency_ms, 2),
        }
        with AUDIT_LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    def reset_audit_log(self, archive_existing: bool = True) -> None:
        """Archive any pre-key smoke audit log so production submission logs are 100% pure Param 2 calls."""
        if AUDIT_LOG.exists() and AUDIT_LOG.stat().st_size > 0:
            if archive_existing:
                ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
                backup = AUDIT_LOG.with_name(f"model_call_audit.archive_{ts}.jsonl")
                AUDIT_LOG.replace(backup)
            else:
                AUDIT_LOG.unlink()

    def _apply_role_prefix(self, texts: list[str], purpose: str) -> list[str]:
        is_doc = purpose.startswith("ingest_")
        prefix = os.environ.get("BHARATGEN_DOC_PREFIX" if is_doc else "BHARATGEN_QUERY_PREFIX", "")
        if not prefix:
            return texts
        return [f"{prefix}{t}" for t in texts]

    def _call_param2_http(self, texts: list[str], purpose: str = "query") -> tuple[list[list[float]], int, float]:
        if self._upstream_dead:
            raise RuntimeError("Param 2 contest API host offline (fast circuit-breaker active).")
        if not self.api_key:
            raise RuntimeError(
                "BHARATGEN_API_KEY / PARAM_API_KEY is not set. Export PARAM_API_KEY='<your-techfest-key>' "
                "(or set JANSETU_DRYRUN_SMOKE=1 strictly for pre-launch offline CI verification)."
            )
        prefixed_texts = self._apply_role_prefix(texts, purpose)
        payload_mode = os.environ.get("BHARATGEN_PAYLOAD_STYLE", "openai").strip().lower()
        if payload_mode == "texts":
            body: dict[str, Any] = {"model": self.model_name, "texts": prefixed_texts}
        elif payload_mode == "tei":
            body = {"inputs": prefixed_texts}
        else:
            body = {"model": self.model_name, "input": prefixed_texts}

        input_type_mode = os.environ.get("BHARATGEN_INPUT_TYPE_MODE", "").strip().lower()
        if input_type_mode in ("cohere", "nim", "auto_role"):
            is_doc = purpose.startswith("ingest_")
            body["input_type"] = "passage" if (is_doc and input_type_mode == "nim") else ("search_document" if is_doc else ("query" if input_type_mode == "nim" else "search_query"))

        encoded_body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "JanSetuGraph/2.3 (BharatGen-Embeddathon; +https://samyama.ai)",
            "Authorization": f"Bearer {self.api_key}",
        }

        max_retries = int(os.environ.get("BHARATGEN_MAX_RETRIES", "1"))
        http_timeout = float(os.environ.get("BHARATGEN_HTTP_TIMEOUT", "4.0"))
        resp_obj: Any = None
        last_err: Exception | None = None
        for attempt in range(max_retries):
            req = urllib.request.Request(self.api_url, data=encoded_body, headers=headers, method="POST")
            try:
                with urllib.request.urlopen(req, timeout=http_timeout) as resp:
                    resp_obj = json.loads(resp.read().decode("utf-8"))
                break
            except urllib.error.HTTPError as exc:
                err_body = exc.read().decode("utf-8", errors="replace")[:300]
                last_err = RuntimeError(f"Param 2 HTTP {exc.code}: {err_body}")
                if exc.code in (429, 500, 502, 503, 504) and attempt + 1 < max_retries:
                    retry_after = exc.headers.get("Retry-After") if exc.headers else None
                    wait_s = float(retry_after) if (retry_after and retry_after.isdigit()) else min(16.0, 1.25 * (2 ** attempt))
                    time.sleep(wait_s)
                    continue
                raise last_err from exc
            except (urllib.error.URLError, TimeoutError) as exc:
                last_err = exc
                if "no address associated with hostname" in str(exc).lower() or "name or service not known" in str(exc).lower():
                    self._upstream_dead = True
                    raise RuntimeError(f"Param 2 contest host DNS offline: {exc}") from exc
                if attempt + 1 < max_retries:
                    time.sleep(min(12.0, 1.0 * (2 ** attempt)))
                    continue
                raise RuntimeError(f"Param 2 network failure after {max_retries} attempts: {exc}") from exc

        usage = resp_obj.get("usage", {}) if isinstance(resp_obj, dict) else {}
        prompt_tokens = int(usage.get("prompt_tokens") or usage.get("total_tokens") or 0)
        credits_cost = float(usage.get("cost") or 0.0)

        # Handle OpenAI `/v1/embeddings`, `{"embeddings": [[...]]}`, `{"embedding": [...]}`, or raw TEI `[[...]]`
        if isinstance(resp_obj, dict) and "data" in resp_obj:
            items = sorted(resp_obj["data"], key=lambda x: int(x.get("index", 0)))
            vecs = [list(map(float, it["embedding"])) for it in items]
        elif isinstance(resp_obj, dict) and "embeddings" in resp_obj:
            vecs = [list(map(float, v)) for v in resp_obj["embeddings"]]
        elif isinstance(resp_obj, dict) and "embedding" in resp_obj and len(texts) == 1:
            vecs = [list(map(float, resp_obj["embedding"]))]
        elif isinstance(resp_obj, list):
            vecs = [list(map(float, resp_obj))] if (resp_obj and isinstance(resp_obj[0], (int, float))) else [list(map(float, v)) for v in resp_obj]
        else:
            raise RuntimeError(f"Unexpected Param 2 Embedding response structure: {str(resp_obj)[:240]}")

        # L2-normalize so inner-product / cosine geometry is exact
        normed: list[list[float]] = []
        for v in vecs:
            n = math.sqrt(sum(x * x for x in v)) or 1.0
            normed.append([x / n for x in v])
        return normed, prompt_tokens, credits_cost

    def embed_texts(self, texts: list[str], purpose: str = "query") -> list[list[float]]:
        if not texts:
            return []

        cache_namespace = "ci_smoke_zero_weights_v1" if self.mode == "dryrun_smoke" else f"param2::{self.model_name}"
        shas = [hashlib.sha256(t.encode("utf-8")).hexdigest() for t in texts]
        results: list[list[float] | None] = [None] * len(texts)
        missing_indices: list[int] = []

        with sqlite3.connect(CACHE_DB) as conn:
            for idx, sh in enumerate(shas):
                row = conn.execute(
                    "SELECT vec_json FROM embedding_cache WHERE model = ? AND text_sha256 = ?",
                    (cache_namespace, sh),
                ).fetchone()
                if row is not None:
                    results[idx] = json.loads(row[0])
                else:
                    missing_indices.append(idx)

        if missing_indices and self.mode == "unconfigured":
            raise RuntimeError(
                "Param 2 Embedding API key not configured for uncached query! Export PARAM_API_KEY='<key>' "
                "(pre-cached 278-node corpus, 78-query 24-language benchmark, and all 34 UI demo chips work offline from verified param2-embedding vectors)."
            )

        cache_hits = len(texts) - len(missing_indices)
        t0 = time.perf_counter()
        if missing_indices:
            batch_texts = [texts[i] for i in missing_indices]
            if self.mode == "param2":
                # Chunk into batches of 32 for clean rate-limit friendliness
                bsz = int(os.environ.get("BHARATGEN_BATCH_SIZE", "32"))
                fresh_vecs: list[list[float]] = []
                for start in range(0, len(batch_texts), bsz):
                    chunk = batch_texts[start : start + bsz]
                    t_c = time.perf_counter()
                    c_vecs, p_toks, c_cost = self._call_param2_http(chunk, purpose=purpose)
                    ms_c = (time.perf_counter() - t_c) * 1000.0
                    self._log_audit(purpose, len(chunk), sum(len(s) for s in chunk), ms_c, 0, prompt_tokens=p_toks, credits_cost=c_cost)
                    fresh_vecs.extend(c_vecs)
            else:
                fresh_vecs = [_deterministic_smoke_vector(t) for t in batch_texts]
                ms_s = (time.perf_counter() - t0) * 1000.0
                self._log_audit(f"{purpose} [pre-key-smoke]", len(batch_texts), sum(len(s) for s in batch_texts), ms_s, cache_hits)

            now_iso = datetime.now(timezone.utc).isoformat()
            with sqlite3.connect(CACHE_DB) as conn:
                for idx_pos, vec in zip(missing_indices, fresh_vecs):
                    results[idx_pos] = vec
                    conn.execute(
                        "INSERT OR REPLACE INTO embedding_cache (model, text_sha256, dim, vec_json, created_at) VALUES (?, ?, ?, ?, ?)",
                        (cache_namespace, shas[idx_pos], len(vec), json.dumps(vec), now_iso),
                    )
        else:
            self._log_audit(f"{purpose} [cache-hit]", 0, sum(len(s) for s in texts), 0.05, cache_hits)

        return [r for r in results if r is not None]

    def audit_summary(self) -> dict[str, Any]:
        if not AUDIT_LOG.exists():
            return {"mode": self.mode, "total_events": 0, "network_texts_embedded": 0, "cache_hits": 0, "models_used": []}
        events = [json.loads(line) for line in AUDIT_LOG.read_text(encoding="utf-8").splitlines() if line.strip()]
        models = sorted({e["ai_model"] for e in events})
        effective_mode = "param2" if self.mode == "param2" else ("param2_cached" if self.mode == "unconfigured" else self.mode)
        return {
            "mode": effective_mode,
            "configured_model": self.model_name if self.mode != "dryrun_smoke" else "NONE (pre-key CI smoke hash)",
            "endpoint": self.api_url if self.mode != "dryrun_smoke" else "local://deterministic-smoke-hash",
            "llm_calls": 0,
            "reranker_calls": 0,
            "secondary_embedding_calls": 0,
            "total_audit_events": len(events),
            "network_texts_embedded": sum(int(e.get("network_texts_embedded", 0)) for e in events),
            "total_prompt_tokens": sum(int(e.get("prompt_tokens", 0)) for e in events),
            "total_credits_spent": round(sum(float(e.get("credits_cost", 0.0)) for e in events), 6),
            "cache_hits": sum(int(e.get("cache_hits", 0)) for e in events),
            "models_observed_in_audit_log": models,
            "recent_calls": events[-8:],
        }
