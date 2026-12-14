# Company RAG Assignment

Production-style **hybrid RAG** over company documents: structure-aware chunking, **BM25 + vector** search with reciprocal rank fusion, **role-based retrieval filters**, **cited answers** via **OpenRouter**, full **tracing**, and a **CI eval suite**.

## What you built (architecture)

```mermaid
flowchart LR
  subgraph ingest [Ingestion]
    FS[documents/] --> Load[filesystem_tools]
    Load --> Chunk[structure-aware chunking]
    Chunk --> Emb[MiniLM embeddings]
    Chunk --> BM25[BM25 index]
    Emb --> Chroma[(ChromaDB)]
  end
  subgraph query [Question answering]
    Q[question + role] --> ACL[Chroma where access_*]
    ACL --> Hybrid[RRF merge]
    Hybrid --> LLM[OpenRouter]
    LLM --> Out[JSON answer + citations]
    Out --> Trace[data/traces/]
  end
```

## Quick start

```bash
cd RAG_assignment
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add OPENROUTER_API_KEY

# 1) Generate / refresh the 30+ document dataset
python scripts/bootstrap_dataset.py

# 2) Build the hybrid index
python rag_pipeline.py --reset

# 3) Ask a question
python qa_engine.py "What is the daily meal limit when travelling?" --role employee
```

Progress steps print to **stderr** (spinner in interactive terminals). Use `--quiet` or pipe output for JSON only.

### Example JSON response

```json
{
  "question": "What is the daily meal limit when travelling?",
  "user_role": "employee",
  "answer": "Employees can claim up to $75 per day for meals while travelling [1].",
  "citations": [{ "ref": 1, "doc_id": "hr_travel_policy", "chunk_id": "hr_travel_policy:1", "title": "Travel and Expense Policy", "excerpt": "..." }],
  "grounded": true,
  "trace_id": "tr_a1b2c3"
}
```

Inspect a trace: `data/traces/<trace_id>.json` (retrieval scores, prompt, latencies).

## Access control

Each document has a sidecar `*.meta.json` with `allowed_roles`. **Missing metadata defaults to `executive` only** (most restrictive).

At query time, Chroma filters use per-role flags (`access_intern`, `access_finance`, …) so restricted chunks never enter the LLM context.

**Topic sufficiency (`topic_policy.py`):** chunks carry topic labels; for sensitive question types the engine requires a matching topic in retrieved context before calling the LLM (refusal if only tangentially related docs match).

## Eval suite

```bash
python evals/run_evals.py --ingest    # rebuild index + run all cases
python evals/run_evals.py --quiet     # metrics JSON only (e.g. CI)
```

Progress prints to stderr (same as `qa_engine.py`).

Metrics are written to `data/metrics/latest.json`. CI runs on every pull request (see `.github/workflows/evals.yml`).

### GitHub Actions

1. Push this repo to GitHub (public).
2. **Settings → Secrets and variables → Actions** → add `OPENROUTER_API_KEY` (same value as local `.env`) so CI runs **live** answer/latency checks.
3. `OPENROUTER_MODEL`, `EMBEDDING_MODEL`, and `TOP_K` are set in the workflow to match `.env.example`; you do not need secrets for those.
4. Without `OPENROUTER_API_KEY`, the workflow still passes using retrieval + permission-leak thresholds and mock answer scoring.

Workflow file: `.github/workflows/evals.yml` (triggers on `push` to `main`/`master` and on pull requests).

To **demo CI failure**, temporarily lower a threshold in `evals/run_evals.py` or break retrieval (e.g. set `TOP_K=0` in config) and open a PR.

## Repository layout

| Path | Purpose |
|------|---------|
| `rag_pipeline.py` | Ingest + hybrid retrieval |
| `qa_engine.py` | OpenRouter cited QA + tracing |
| `filesystem_tools.py` | PDF / DOCX / MD loaders |
| `documents/` | Dataset (HR, finance, engineering, legal) |
| `evals/` | 30 eval cases + runner |
| `notebooks/experiments.ipynb` | Chunking / hybrid search analysis |

## Jupyter experiments

```bash
jupyter notebook notebooks/experiments.ipynb
```

## Performance table

After evals:

```bash
python scripts/print_metrics_table.py
```

Or read `data/metrics/latest.json` after `evals/run_evals.py`.

## Demo video checklist (3–4 min)

**Copy-paste commands:** see [DEMO_VIDEO.md](DEMO_VIDEO.md).

1. Same question (`What was Q3 revenue?`) as **intern** (refusal) vs **finance** (cited answer).
2. Show cited answer + open matching `data/traces/*.json`.
3. Break a threshold on a branch → show GitHub Actions fail.
4. Show metrics table from `print_metrics_table.py`.

## Environment variables

See `.env.example`: `OPENROUTER_API_KEY`, `OPENROUTER_MODEL`, `EMBEDDING_MODEL`, `TOP_K`.

**Embedding model / Hugging Face:** By default `EMBEDDING_LOCAL_ONLY=true` loads `all-MiniLM-L6-v2` from `~/.cache/huggingface/` with no Hub requests. The first time on a machine it may download once; after that, `qa_engine.py` should start quietly. To force allowing Hub access (e.g. new machine), set `EMBEDDING_LOCAL_ONLY=false`.