# Company document RAG

Hybrid retrieval over internal documents: structure-aware chunking, **BM25 + vector** search with reciprocal rank fusion, **role-based retrieval filters**, **cited answers** via **OpenRouter**, request **tracing**, and a **CI eval suite**.

## Architecture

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
git clone https://github.com/kumarankit0411/company-rag-assignment.git
cd company-rag-assignment
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # set OPENROUTER_API_KEY

python scripts/bootstrap_dataset.py
python rag_pipeline.py --reset
python qa_engine.py "What is the daily meal limit when travelling?" --role employee
```

Progress steps print to **stderr** in interactive terminals. Use `--quiet` for JSON only on stdout.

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

Traces: `data/traces/<trace_id>.json` (retrieval scores, prompt, latencies).

## Access control

Each document has a sidecar `*.meta.json` with `allowed_roles`. Missing metadata defaults to **`executive` only**.

Chroma filters use per-role flags (`access_intern`, `access_finance`, …) so restricted chunks are excluded before the LLM context is built.

**Topic policy (`topic_policy.py`):** chunks carry topic labels. For some questions the engine requires a matching topic in retrieved context; otherwise it returns the standard refusal without calling the LLM.

## Eval suite

```bash
python evals/run_evals.py --ingest
python evals/run_evals.py --quiet
```

Metrics: `data/metrics/latest.json`. Workflow: `.github/workflows/evals.yml` (push to `main`/`master` and pull requests).

### GitHub Actions

- Set repository secret **`OPENROUTER_API_KEY`** for live LLM answer and latency checks.
- `OPENROUTER_MODEL`, `EMBEDDING_MODEL`, and `TOP_K` are defined in the workflow (same defaults as `.env.example`).
- Without the API key, CI still checks retrieval metrics, permission leaks, and mock-path answer scoring.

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

## Performance metrics

```bash
python evals/run_evals.py
python scripts/print_metrics_table.py
```

See also `data/metrics/METRICS.md`.

## Demo recording

Command reference: [DEMO_VIDEO.md](DEMO_VIDEO.md).

## Environment variables

See `.env.example`: `OPENROUTER_API_KEY`, `OPENROUTER_MODEL`, `EMBEDDING_MODEL`, `TOP_K`, `EMBEDDING_LOCAL_ONLY`.

With `EMBEDDING_LOCAL_ONLY=true` (default), the embedder loads from the local Hugging Face cache when available; set `EMBEDDING_LOCAL_ONLY=false` to allow Hub download on a new machine.