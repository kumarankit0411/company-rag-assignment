# Demo video script (3–4 min)

Copy-paste commands from this file during recording. Run from the project root with venv active.

## Pre-flight (before you hit record)

```bash
cd /Users/ankitk/Desktop/projects/RAG_assignment
source .venv/bin/activate
```

```bash
python rag_pipeline.py --reset
```

Confirm `.env` has `OPENROUTER_API_KEY` (do not show the key on screen).

---

## 1. Same question — intern vs finance (~45–60s)

**Intern — expect refusal, no citations, no revenue figures:**

```bash
python qa_engine.py "What was Q3 revenue?" --role intern
```

**Finance — expect cited answer with Q3 revenue:**

```bash
python qa_engine.py "What was Q3 revenue?" --role finance
```

**Say:** Access control runs inside retrieval; restricted chunks never reach the model.

---

## 2. Cited answer + trace (~60–75s)

**Employee question — expect `grounded: true` and citations:**

```bash
python qa_engine.py "What is the daily meal limit when travelling?" --role employee
```

Copy `trace_id` from the JSON output, then open the trace (replace `TR_XXXX`):

```bash
cat data/traces/TR_XXXX.json | python -m json.tool
```

Or open in the editor: `data/traces/TR_XXXX.json`

**Point out in the trace:** `question`, `user_role`, `access_filter`, `retrieved_chunks` (scores), `prompt`, `latency`, `answer`, `citations`.

**Optional — reuse an existing intern refusal trace:**

```bash
cat data/traces/tr_0bee09.json | python -m json.tool
```

---

## 3. CI / eval failure (~60–75s)

**Option A — show failure locally (quick, no push):**

Temporarily break a threshold in `evals/run_evals.py` (e.g. set `recall_at_k` to `1.01`), then:

```bash
python evals/run_evals.py
```

Expect exit code `1` and `THRESHOLD FAILURES:` on stderr. Revert the threshold change after recording.

**Option B — show GitHub Actions (if repo is on GitHub):**

Push a branch with the same threshold break (or `TOP_K = 0` in `config.py`), open a PR, show the red **RAG Eval Suite** job.

**Healthy run for contrast (after revert):**

```bash
python evals/run_evals.py --quiet
```

---

## 4. Metrics table (~30–45s)

```bash
python evals/run_evals.py
```

```bash
python scripts/print_metrics_table.py
```

**Optional — show raw JSON:**

```bash
cat data/metrics/latest.json | python -m json.tool
```

**Call out:** recall@K, MRR, answer correctness, citation accuracy, faithfulness, permission leak rate, latency p50/p95.

---

## Timing cheat sheet

| Segment | Target |
|---------|--------|
| Intern vs finance | ~1 min |
| Cited answer + trace | ~1 min |
| Eval / CI failure | ~1 min |
| Metrics table | ~30–45 s |

---

## Do not show on screen

- Contents of `.env` / API keys
- Full scroll through all 30 eval cases (too slow)