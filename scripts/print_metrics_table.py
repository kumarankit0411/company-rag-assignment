#!/usr/bin/env python3
"""Print a markdown table from data/metrics/latest.json."""
from __future__ import annotations

import json
from pathlib import Path

METRICS = Path(__file__).resolve().parent.parent / "data" / "metrics" / "latest.json"

ROWS = [
    ("Recall@K", "recall_at_k", "{:.2%}"),
    ("MRR", "mrr", "{:.2%}"),
    ("Answer correctness", "answer_correctness", "{:.2%}"),
    ("Citation accuracy", "citation_accuracy", "{:.2%}"),
    ("Faithfulness", "faithfulness", "{:.2%}"),
    ("Permission leak rate", "permission_leak_rate", "{:.2%}"),
    ("Latency p50", "latency_p50_ms", "{:.0f} ms"),
    ("Latency p95", "latency_p95_ms", "{:.0f} ms"),
]


def main() -> None:
    if not METRICS.exists():
        print("Run `python evals/run_evals.py` first.")
        return
    data = json.loads(METRICS.read_text())
    print("| Metric | Value |")
    print("|--------|-------|")
    for label, key, fmt in ROWS:
        val = data.get(key, 0)
        if "%" in fmt:
            print(f"| {label} | {fmt.format(val)} |")
        else:
            print(f"| {label} | {fmt.format(val)} |")
    print(f"\n_cases: {data.get('n_cases')}, live LLM: {data.get('used_live_llm')}_")


if __name__ == "__main__":
    main()