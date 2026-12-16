#!/usr/bin/env bash
# One-command 6:00 PM IST cutover & verification script for BharatGen Param 2 Embeddathon 2026 (`JanSetu-Graph`).
#
# Usage:
#   1. Pre-6pm offline CI smoke verification (zero neural weights, verifies Samyama HNSW + Cypher + UI):
#        ./scripts/cutover_6pm_live.sh --smoke [--serve]
#
#   2. Live 6:00 PM IST BharatGen Param 2 Embedding cutover:
#        export PARAM_API_KEY="<your-techfest-param2-key>"   # (or place in .env)
#        export BHARATGEN_API_URL="https://api-3cf4b59f.bharatgen.com/v1/embeddings"
#        export BHARATGEN_EMBED_MODEL="param2-embedding"
#        ./scripts/cutover_6pm_live.sh [--serve]

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [[ -f "$ROOT_DIR/.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source "$ROOT_DIR/.env"
  set +a
fi

PYTHON_BIN="${PYTHON_BIN:-/home/vm-1/projects/venv/bin/python}"
if [[ ! -x "$PYTHON_BIN" ]]; then
  PYTHON_BIN="$(command -v python3)"
fi

CONTAINER_NAME="${SAMYAMA_CONTAINER_NAME:-samyama-jansetu}"
SAMYAMA_PORT="${SAMYAMA_PORT:-18085}"
APP_PORT="${JANSETU_PORT:-8090}"
SAMYAMA_IMAGE="${SAMYAMA_IMAGE:-ghcr.io/samyama-ai/samyama-graph:1.18.0}"

MODE="param2"
SERVE=0
for arg in "$@"; do
  case "$arg" in
    --smoke) MODE="smoke" ;;
    --serve) SERVE=1 ;;
    -h|--help)
      sed -n '2,15p' "$0"
      exit 0
      ;;
    *)
      echo "Unknown option: $arg (use --smoke, --serve, or --help)" >&2
      exit 1
      ;;
  esac
done

if [[ "$MODE" == "param2" ]]; then
  if [[ -z "${BHARATGEN_API_KEY:-}" && -z "${PARAM_API_KEY:-}" ]]; then
    echo "[ERROR] BHARATGEN_API_KEY / PARAM_API_KEY is not set! Export the Techfest API key (or save in .env), or run with --smoke." >&2
    exit 1
  fi
  export JANSETU_DRYRUN_SMOKE=0
  echo "=== [1/4] Archiving any pre-6pm smoke audit log for 100% pure Param 2 compliance ==="
  "$PYTHON_BIN" -c "from jansetu.embedder import Param2EmbedClient; Param2EmbedClient().reset_audit_log(archive_existing=True)"
else
  export JANSETU_DRYRUN_SMOKE=1
  echo "=== [1/4] Running in pre-6pm CI SMOKE mode (JANSETU_DRYRUN_SMOKE=1, zero neural weights) ==="
fi

echo "=== [2/4] Recreating fresh Samyama Graph container ($CONTAINER_NAME on 127.0.0.1:$SAMYAMA_PORT) ==="
docker rm -f "$CONTAINER_NAME" >/dev/null 2>&1 || true
docker run --rm -d --name "$CONTAINER_NAME" -p "127.0.0.1:${SAMYAMA_PORT}:8080" "$SAMYAMA_IMAGE" >/dev/null

export JANSETU_SAMYAMA_URL="http://127.0.0.1:${SAMYAMA_PORT}"
for _ in $(seq 1 25); do
  if curl -fsS "${JANSETU_SAMYAMA_URL}/api/status" 2>/dev/null | grep -q '"healthy"'; then
    break
  fi
  sleep 0.5
done
curl -fsS "${JANSETU_SAMYAMA_URL}/api/status" && echo ""

echo "=== [3/4] Building India civic & legal-KG corpus & running 78-query 24-language evaluation benchmark ==="
"$PYTHON_BIN" data/build_india_civic_dataset.py
"$PYTHON_BIN" eval/run_evaluation.py

echo "=== [4/4] Verifying Model-Call Compliance Ledger ==="
"$PYTHON_BIN" -c "import json; from jansetu.embedder import Param2EmbedClient; print(json.dumps(Param2EmbedClient().audit_summary(), indent=2, ensure_ascii=False))"

if [[ "$SERVE" -eq 1 ]]; then
  echo "=== Starting FastAPI UI on http://0.0.0.0:${APP_PORT} ==="
  exec "$PYTHON_BIN" -m uvicorn app:app --host 0.0.0.0 --port "$APP_PORT"
fi
