# Performance metrics (deliverable #4)

Generate the latest table:

```bash
python evals/run_evals.py
python scripts/print_metrics_table.py
```

Results are written to `data/metrics/latest.json`. Use those values in your submission table (recall@K, MRR, answer correctness, citation accuracy, faithfulness, permission leak rate, latency p50/p95).