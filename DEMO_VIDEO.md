# Demo recording — commands

Run from the repository root with the virtualenv active.

## Setup

```bash
cd company-rag-assignment
source .venv/bin/activate
python rag_pipeline.py --reset
```

Ensure `OPENROUTER_API_KEY` is set in `.env` (do not display the key on camera).

---

## 1. Same question — intern vs finance

```bash
python qa_engine.py "What was Q3 revenue?" --role intern
```

```bash
python qa_engine.py "What was Q3 revenue?" --role finance
```

---

## 2. Cited answer + trace

```bash
python qa_engine.py "What is the daily meal limit when travelling?" --role employee
```

```bash
cat data/traces/TR_XXXX.json | python -m json.tool
```

Replace `TR_XXXX` with `trace_id` from the JSON output.

Example refusal trace (intern Q3):

```bash
cat data/traces/tr_0bee09.json | python -m json.tool
```

---

## 3. Eval / CI failure

Temporary threshold change in `evals/run_evals.py`, then:

```bash
python evals/run_evals.py
```

Or push a branch and show the failed **RAG Eval Suite** job on GitHub Actions.

Healthy run:

```bash
python evals/run_evals.py --quiet
```

---

## 4. Metrics table

```bash
python evals/run_evals.py
```

```bash
python scripts/print_metrics_table.py
```

```bash
cat data/metrics/latest.json | python -m json.tool
```