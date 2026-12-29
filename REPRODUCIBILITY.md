# Reproducing the JanSetu-Graph numbers of Paper 38

The paper: *Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch: Non-Bijective
Statutory Chaining, Split-Conformal Abstention, and the Linear-Readout Expressivity
Dichotomy*, [arXiv:2612.29724v1](https://arxiv.org/abs/2612.29724v1) (posted
2026-12-17). `run.sh` re-runs the JanSetu-Graph evaluation
([`eval/run_evaluation.py`](eval/run_evaluation.py)) against a real Samyama Graph
engine and checks the arXiv v1 numbers listed below. It does not cover every number
in the paper: see [What this does not re-run](#what-this-does-not-re-run).

## Which commit

The commit recorded for arXiv v1 is **a95b0a8**
(`a95b0a85fa6e27fcdaa92a81571b96fcea5babbc`, v2.4.1). `main` (ada89dd) is 4 commits
ahead of it:

| Commit | Change |
|---|---|
| de59228 | v3.0: loads the 5,640-record JanSetu-4K catalogue into the same graph; adds a `jurisdiction` field to each clause of `data/india_civic_corpus.json` |
| d9fbbea | rename to a standalone research release; hosts the paper PDF |
| 3f3130c | updates the hosted paper PDF |
| ada89dd | search fix: seed-clause jurisdiction filtering and ranking |

The arXiv v1 numbers below are identical at a95b0a8 and on current `main`, except
the graph size. `./run.sh --paper-commit` (a95b0a8) and `./run.sh` (main, ada89dd) both
reproduce every metric and all 78 per-query rows of
`evaluation/evaluation_report.json`, which is byte-identical at both commits (sha256
`6c9eb7c4…`, see [`SHA256SUMS`](SHA256SUMS)). The graph has 278 nodes and 468 edges
at a95b0a8, as in the paper, and 5,970 nodes and 9,854 edges on `main`, because v3
adds the catalogue to the same graph. So `./run.sh` reports the graph size and skips
it, and `./run.sh --paper-commit` checks it.

## Quick check (no API keys)

```bash
git clone https://github.com/samyama-ai/jansetu-graph.git
cd jansetu-graph
python3 -m pip install numpy==2.6.0
./run.sh                  # re-runs this checkout (v3 on main)
./run.sh --paper-commit   # re-runs a95b0a8, the commit recorded for arXiv v1
```

Measured on a fresh clone on a Linux x86_64 laptop with Python 3.12.3 and numpy 2.6.0:
`./run.sh` took 43 s end to end, of which the evaluation took 25 s, most of it loading
the catalogue into the graph. `./run.sh --paper-commit` took 4 s, of which the
evaluation took 1 s. The rest is the engine download, which depends on the
connection. `PYTHON=/path/to/python` picks the interpreter.

### Requirements

- Linux on x86_64 or aarch64, for the engine release binary. On any other system, set
  `SAMYAMA_BIN` to a Samyama Graph v1.18.0 server binary; it is also used instead of
  the download when set.
- `bash`, `git`, `curl`, `tar`, `sha256sum`, and Python 3.10+ with numpy (tested with
  2.6.0). Nothing else from `requirements.txt` is needed.
- A clone with full history for `--paper-commit`, so that a95b0a8 is present (a
  `--depth 1` clone does not have it).
- Network access only for the engine download (about 17 MB from the public
  [v1.18.0 release](https://github.com/samyama-ai/samyama-graph/releases/tag/v1.18.0)).

### What `run.sh` does

1. Copies the code and data to a temporary directory, so the repository is never
   written: the tracked files as they are in the working tree, or with
   `--paper-commit` the tree of a95b0a8 via `git archive`. It checks the four inputs
   against [`SHA256SUMS`](SHA256SUMS), so a changed input is caught before anything
   runs.
2. Downloads the Samyama Graph v1.18.0 release tarball for the machine and checks it
   against the sha256 the release publishes (hard-coded in `run.sh`), unless
   `SAMYAMA_BIN` is set.
3. Starts that engine with `--ephemeral` (empty store, nothing written to disk) on
   two free loopback ports. On exit it stops only that process and deletes the
   temporary directory.
4. Runs `eval/run_evaluation.py` with any `BHARATGEN_*`, `JANSETU_*` and
   `PARAM_API_KEY` variables removed. Every Param-2 vector then comes from the
   committed cache `data/param2_seed_vectors.json.gz`: a text that is not in the
   cache stops the run instead of calling the API.
5. Runs [`repro_check.py`](repro_check.py) (standard library). It fails unless every
   metric and all 78 per-query rows match the committed
   `evaluation/evaluation_report.json`, the run sent 0 texts to the API and made 0
   LLM, reranker or other-embedding calls, and each arXiv v1 number below is
   reproduced. Latencies and the API-usage block are not compared.

## arXiv v1 numbers checked

| arXiv v1 | Number | Recomputed from |
|---|---|---|
| Table 1, Param-2 (Conformal max floor) row, Civic Flat | 86.49% (32/37) | flat top-1 per in-domain query |
| same row, Civic Graph | 100.0% (37/37) | graph top-1 per in-domain query |
| same row, Trap Flat | 66.67% (8/12) | flat top-1 per supersession trap |
| same row, Trap Graph | 100.0% (12/12) | graph top-1 per supersession trap |
| same row, Bipartite Joint | 100.0% (28/28) | joint tool + slot per MCP query |
| Table 1 footnote, max OOD cosine | 0.7162 | top-1 cosine per OOD query |
| §4, the graph | 21 civic clauses with 6 `:SUPERSEDED_BY` chains; 36 grievances in 6 clusters with 90 `:SIMILAR_ISSUE` edges; 30 exemplars for 6 MCP tools; 8 scope slots; 38 seed statutes | the ingest counts and the clustering |
| §1, the graph size | 278 nodes, 468 edges (`--paper-commit` only) | the ingest counts |
| §1 and §4, cached vectors | 254 Param-2 vectors | `data/param2_seed_vectors.json.gz` |
| §1 and §4, the benchmark | 24 language varieties; 78 queries: 37 in-domain (12 supersession traps), 13 base OOD probes, 28 MCP (4 verb-frame OOD traps) | `data/eval_benchmark.json`, via the per-query rows |

The percentages are recounted from the regenerated per-query rows, not read from the
rounded metrics.

## Pinning

- **Inputs.** [`SHA256SUMS`](SHA256SUMS) lists `data/india_civic_corpus.json`,
  `data/eval_benchmark.json`, `data/param2_seed_vectors.json.gz` and
  `evaluation/evaluation_report.json` twice: as on this branch, and as at a95b0a8
  (the `a95b0a8/` entries). Only the corpus differs between the two. v3 adds a
  `jurisdiction` field to each clause; the field is not part of the text that is
  embedded.
- **Code.** `--paper-commit` runs the tree of the full commit id above. `./run.sh`
  runs the checkout.
- **Engine.** The v1.18.0 release tarball, by its published sha256.
- **Python.** numpy 2.6.0 in [`.github/workflows/reproduce.yml`](.github/workflows/reproduce.yml),
  which runs both modes on every pull request and push to `main`, and weekly.

## What this does not re-run

- **The Param-2 API calls.** The 254 vectors were produced by BharatGen's
  `param2-embedding` API during the original run and are reused from the committed
  cache, as in the paper. Regenerating them needs that API; arXiv v2 notes that the
  contest API closed after 2026-12-17 and that the model weights are gated.
- **Latencies.** Table 1's 1.489 ms (HNSW), 0.227 ms (HNSW+CSR) and 7.601 ms
  (Py-HNSW) depend on the machine. `run.sh` re-measures and prints the HNSW times, but
  does not compare them.
- **The other rows of Table 1**: `multilingual-e5-base`, `BAAI/bge-m3`,
  `BM25-Script4Gram`, `nomic-embed-text`, `law-ai/InLegalBERT`, the Param-2 Uniform
  95th-pct floor row, and the `gemma3:4b` / `qwen3:4b` baselines. Nor the Tool-Only
  Slot and reranker (`bge-reranker-v2-m3`) columns. They come from separate
  multi-encoder harnesses that are not in this repository.
- **The rest of the evaluation**: the 24 hard near-domain OOD confusers (§4), the
  Legal-589 Supreme Court citation-graph evaluation (RQ2), the anisotropy and conformal
  analysis (RQ3), BioMedQA-40, AsymRole-24 and H4-Dichotomy-45 (RQ4), and the
  821-query live-database benchmark (RQ5). These come from separate harnesses and
  other graphs.
- **The v3 / JanSetu-4K numbers** in `evaluation/eval_4k_report.json` (written by
  `jansetu/catalog_4k.py`). They are reported for arXiv v2 and are not checked here.
