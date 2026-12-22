# Self-contained single-container deployment for JanSetu-Graph v3.0 (5,640 Public India Records)
# Bundles Apache-2.0 Samyama Graph v1.18.0 (pure-Rust HNSW + CSR engine) + FastAPI (:7860)
# + pre-cached open-weight multilingual-e5-small CPU bridge so arbitrary live queries never 502.
FROM ghcr.io/samyama-ai/samyama-graph:1.18.0 AS samyama_engine

FROM python:3.12-slim-bookworm

COPY --from=samyama_engine /usr/local/bin/samyama /usr/local/bin/samyama

RUN useradd -m -u 1000 user
WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --extra-index-url https://download.pytorch.org/whl/cpu torch==2.6.0+cpu && \
    pip install --no-cache-dir -r /app/requirements.txt

RUN mkdir -p /app/e5_small_model && \
    python3 -c "from transformers import AutoTokenizer, AutoModel; AutoTokenizer.from_pretrained('intfloat/multilingual-e5-small').save_pretrained('/app/e5_small_model'); AutoModel.from_pretrained('intfloat/multilingual-e5-small').save_pretrained('/app/e5_small_model')" && \
    rm -rf /root/.cache/huggingface && \
    chown -R user:user /app/e5_small_model

COPY --chown=user:user app.py README.md LICENSE /app/
COPY --chown=user:user jansetu /app/jansetu
COPY --chown=user:user data/build_india_civic_dataset.py data/india_civic_corpus.json data/eval_benchmark.json data/param2_seed_vectors.json.gz data/india_4k_catalog.json.gz data/india_4k_e5small_384d.npz data/jansetu_bridge_e5small_384d.npz data/eval_4k_queries.json /app/data/
COPY --chown=user:user eval /app/eval
COPY --chown=user:user extra /app/extra
COPY --chown=user:user tests /app/tests
COPY --chown=user:user scripts /app/scripts
RUN chmod +x /app/scripts/*.sh

USER user
ENV PORT=7860 \
    JANSETU_LOCAL_MODEL_DIR=/app/e5_small_model \
    TRANSFORMERS_OFFLINE=1 \
    JANSETU_RUNTIME_DIR=/tmp/jansetu_runtime \
    JANSETU_SAMYAMA_URL=http://127.0.0.1:8080 \
    BHARATGEN_API_URL=https://api-3cf4b59f.bharatgen.com/v1/embeddings \
    BHARATGEN_EMBED_MODEL=param2-embedding \
    BHARATGEN_MAX_RETRIES=1 \
    BHARATGEN_HTTP_TIMEOUT=3.5

EXPOSE 7860
CMD ["/app/scripts/docker_entrypoint.sh"]
