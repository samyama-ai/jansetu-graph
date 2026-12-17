# Self-contained single-container deployment for JanSetu-Graph (BharatGen Param 2 Embeddathon 2026)
# Bundles Apache-2.0 Samyama Graph v1.18.0 (pure-Rust HNSW + CSR engine) + FastAPI web server (:7860).
FROM ghcr.io/samyama-ai/samyama-graph:1.18.0 AS samyama_engine

FROM python:3.12-slim-bookworm

COPY --from=samyama_engine /usr/local/bin/samyama /usr/local/bin/samyama

RUN useradd -m -u 1000 user
WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY --chown=user:user app.py README.md LICENSE /app/
COPY --chown=user:user jansetu /app/jansetu
COPY --chown=user:user data/build_india_civic_dataset.py data/india_civic_corpus.json data/eval_benchmark.json data/param2_seed_vectors.json.gz /app/data/
COPY --chown=user:user eval /app/eval
COPY --chown=user:user extra /app/extra
COPY --chown=user:user tests /app/tests
COPY --chown=user:user scripts /app/scripts
RUN chmod +x /app/scripts/*.sh

USER user
ENV PORT=7860 \
    JANSETU_RUNTIME_DIR=/tmp/jansetu_runtime \
    JANSETU_SAMYAMA_URL=http://127.0.0.1:8080 \
    BHARATGEN_API_URL=https://api-3cf4b59f.bharatgen.com/v1/embeddings \
    BHARATGEN_EMBED_MODEL=param2-embedding

EXPOSE 7860
CMD ["/app/scripts/docker_entrypoint.sh"]
