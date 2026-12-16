#!/usr/bin/env bash
set -euo pipefail

export JANSETU_RUNTIME_DIR="${JANSETU_RUNTIME_DIR:-/tmp/jansetu_runtime}"
export JANSETU_SAMYAMA_URL="http://127.0.0.1:8080"
mkdir -p "$JANSETU_RUNTIME_DIR/logs" /tmp/samyama_data

echo "[entrypoint] Starting Samyama Graph v1.18.0 (Pure-Rust HNSW + CSR) on 127.0.0.1:8080..."
/usr/local/bin/samyama --host 127.0.0.1 --data-path /tmp/samyama_data &

for _ in $(seq 1 40); do
  if python3 -c "import urllib.request; assert b'healthy' in urllib.request.urlopen('http://127.0.0.1:8080/api/status', timeout=2).read()" 2>/dev/null; then
    break
  fi
  sleep 0.25
done

echo "[entrypoint] Ingesting India Civic & Grievance Corpus into Samyama Graph..."
python3 -c "from jansetu.graph_engine import SamyamaCivicGraphEngine; print(SamyamaCivicGraphEngine().ingest_corpus())"

exec uvicorn app:app --host 0.0.0.0 --port "${PORT:-7860}"
