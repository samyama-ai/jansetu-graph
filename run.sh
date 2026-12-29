#!/usr/bin/env bash
# Reproduce the JanSetu-Graph numbers of Paper 38 (arXiv:2612.29724v1) from the
# committed inputs and the cached Param-2 vectors. No API keys; Python 3.10+
# with numpy. The only network access is the download of the public Samyama
# Graph v1.18.0 release (skipped when SAMYAMA_BIN points to a binary).
#
#   ./run.sh                 re-run this checkout (v3 on main, about 1-2 min)
#   ./run.sh --paper-commit  re-run a95b0a8, the commit recorded for arXiv v1
#
# See REPRODUCIBILITY.md for what this does and does not re-run.
set -euo pipefail
cd "$(dirname "$0")"
REPO="$(pwd)"

PY="${PYTHON:-python3}"
PAPER_COMMIT=a95b0a85fa6e27fcdaa92a81571b96fcea5babbc
ENGINE_VERSION=1.18.0
# Published by the release next to each tarball (<tarball>.sha256).
ENGINE_SHA256_x86_64=e40c183c1ce3e1471685730ba901851163af363b2b3aa7a197082866a5962bf4
ENGINE_SHA256_aarch64=b1dddc1a13f4cc98a8d942d10172e36a136ee2783fea40272dde66b7c6fb6228

usage() { echo "usage: ./run.sh [--paper-commit]" >&2; }
MODE=checkout
case "${1:-}" in
    "") ;;
    --paper-commit) MODE=paper ;;
    -h|--help) usage; exit 0 ;;
    *) usage; exit 2 ;;
esac

# The evaluation must read Param-2 vectors from the committed cache only, so
# no key, endpoint or prefix from the caller's environment may reach it.
for v in $(compgen -e | grep -E '^(BHARATGEN_|JANSETU_|PARAM_API_KEY$)' || true); do
    unset "$v"
done

WORK="$(mktemp -d "${TMPDIR:-/tmp}/jansetu-repro.XXXXXX")"
ENGINE_PID=""
cleanup() {
    if [ -n "$ENGINE_PID" ] && kill -0 "$ENGINE_PID" 2>/dev/null; then
        kill "$ENGINE_PID" 2>/dev/null || true
        wait "$ENGINE_PID" 2>/dev/null || true
    fi
    rm -rf "$WORK"
}
trap cleanup EXIT
trap 'exit 130' INT TERM

if [ "$MODE" = paper ]; then
    SRC="$WORK/a95b0a8"
    echo "1/5  extracting $PAPER_COMMIT (v2.4.1, the commit recorded for arXiv v1)"
    if ! git cat-file -e "$PAPER_COMMIT^{commit}" 2>/dev/null; then
        echo "FAIL: commit $PAPER_COMMIT is not in this clone; fetch the full history (git fetch --unshallow)." >&2
        exit 1
    fi
    mkdir -p "$SRC"
    git archive "$PAPER_COMMIT" | tar -x -C "$SRC"
    echo "     checking its inputs against SHA256SUMS (a95b0a8/ entries)"
    (cd "$WORK" && grep '  a95b0a8/' "$REPO/SHA256SUMS" | sha256sum -c --quiet -)
else
    SRC="$WORK/checkout"
    echo "1/5  copying this checkout (tracked files, as in the working tree) to a temporary directory"
    mkdir -p "$SRC"
    git ls-files -z | tar --null -T - -cf - | tar -xf - -C "$SRC"
    echo "     checking its inputs against SHA256SUMS"
    (cd "$SRC" && grep -v '  a95b0a8/' "$REPO/SHA256SUMS" | sha256sum -c --quiet -)
fi
# The committed report is what the re-run must reproduce; keep it before the
# evaluation overwrites its copy.
cp "$SRC/evaluation/evaluation_report.json" "$WORK/committed_report.json"

echo "2/5  getting Samyama Graph v$ENGINE_VERSION"
if [ -n "${SAMYAMA_BIN:-}" ]; then
    BIN="$SAMYAMA_BIN"
    echo "     using SAMYAMA_BIN=$BIN"
else
    case "$(uname -s)/$(uname -m)" in
        Linux/x86_64) ARCH=x86_64; WANT="$ENGINE_SHA256_x86_64" ;;
        Linux/aarch64|Linux/arm64) ARCH=aarch64; WANT="$ENGINE_SHA256_aarch64" ;;
        *) echo "FAIL: no v$ENGINE_VERSION release binary for $(uname -s)/$(uname -m); set SAMYAMA_BIN to a Samyama Graph v$ENGINE_VERSION server binary." >&2
           exit 1 ;;
    esac
    NAME="samyama-v$ENGINE_VERSION-$ARCH-unknown-linux-gnu"
    URL="https://github.com/samyama-ai/samyama-graph/releases/download/v$ENGINE_VERSION/$NAME.tar.gz"
    echo "     downloading $URL"
    curl -fsSL --retry 3 --connect-timeout 30 -o "$WORK/engine.tar.gz" "$URL"
    echo "$WANT  $WORK/engine.tar.gz" | sha256sum -c --quiet -
    tar -xzf "$WORK/engine.tar.gz" -C "$WORK"
    BIN="$WORK/$NAME/samyama"
fi
[ -x "$BIN" ] || { echo "FAIL: $BIN is not an executable file" >&2; exit 1; }

echo "3/5  starting the engine (--ephemeral, loopback only)"
read -r RESP_PORT HTTP_PORT < <("$PY" -c '
import socket
socks = [socket.socket() for _ in range(2)]
for s in socks:
    s.bind(("127.0.0.1", 0))
print(*(s.getsockname()[1] for s in socks))
')
mkdir -p "$WORK/engine-cwd"
(cd "$WORK/engine-cwd" && exec "$BIN" --ephemeral --host 127.0.0.1 --port "$RESP_PORT" --http-port "$HTTP_PORT") \
    > "$WORK/engine.log" 2>&1 &
ENGINE_PID=$!
URL_BASE="http://127.0.0.1:$HTTP_PORT"
for _ in $(seq 1 120); do
    if ! kill -0 "$ENGINE_PID" 2>/dev/null; then
        echo "FAIL: the engine exited during start-up; its log:" >&2
        tail -n 20 "$WORK/engine.log" >&2
        exit 1
    fi
    if curl -fsS -o /dev/null "$URL_BASE/api/status" 2>/dev/null; then
        break
    fi
    sleep 0.5
done
curl -fsS -o /dev/null "$URL_BASE/api/status" || { echo "FAIL: the engine did not answer on $URL_BASE" >&2; exit 1; }

echo "4/5  running eval/run_evaluation.py (Param-2 vectors from data/param2_seed_vectors.json.gz only)"
START=$(date +%s)
if ! (cd "$SRC" && JANSETU_SAMYAMA_URL="$URL_BASE" JANSETU_RUNTIME_DIR="$WORK/runtime" \
        "$PY" eval/run_evaluation.py > "$WORK/eval.log" 2>&1); then
    echo "FAIL: the evaluation stopped; the end of its output:" >&2
    tail -n 20 "$WORK/eval.log" >&2
    exit 1
fi
echo "     done in $(( $(date +%s) - START )) s"

echo "5/5  comparing with the committed report and the arXiv v1 numbers"
"$PY" "$REPO/repro_check.py" --mode "$MODE" \
    --committed "$WORK/committed_report.json" \
    --regenerated "$SRC/evaluation/evaluation_report.json" \
    --seed-vectors "$SRC/data/param2_seed_vectors.json.gz"
