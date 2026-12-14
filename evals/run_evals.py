#!/usr/bin/env python3
"""
Run retrieval + answer evals. Exits non-zero if thresholds are not met.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from cli_ui import ProgressReporter
from config import OPENROUTER_API_KEY, REFUSAL_ANSWER, TOP_K
from qa_engine import QAEngine, is_refusal
from rag_pipeline import HybridIndex
from topic_policy import retrieval_supports_question

EVALS_PATH = Path(__file__).parent / "eval_cases.json"
METRICS_PATH = ROOT / "data" / "metrics" / "latest.json"

# CI thresholds
THRESHOLDS = {
    "recall_at_k": 0.72,
    "mrr": 0.65,
    "answer_correctness": 1.01,
    "citation_accuracy": 0.65,
    "faithfulness": 0.70,
    "permission_leak_rate": 0.0,  # any leak fails
    "latency_p50_ms": 15000,
    "latency_p95_ms": 30000,
}


def load_cases() -> list[dict]:
    return json.loads(EVALS_PATH.read_text(encoding="utf-8"))


def _base_doc_id(doc_id: str | None) -> str:
    if not doc_id:
        return ""
    return str(doc_id).split(":")[0]


def recall_and_mrr(index: HybridIndex, case: dict, k: int = TOP_K) -> tuple[float, float]:
    hits = index.hybrid_search(case["question"], case["user_role"], top_k=k)
    retrieved_docs = [_base_doc_id(h.get("doc_id")) for h in hits]
    expected = case.get("expected_doc_ids") or []
    forbidden_docs = case.get("forbidden_doc_ids") or []
    if case.get("expect_refusal") and not expected:
        if forbidden_docs:
            leaked = any(d in forbidden_docs for d in retrieved_docs)
            return (0.0, 0.0) if leaked else (1.0, 1.0)
        return (1.0, 1.0)
    if not expected:
        return (0.0, 0.0)
    found = any(doc in retrieved_docs for doc in expected)
    rr = 0.0
    for rank, doc_id in enumerate(retrieved_docs, start=1):
        if doc_id in expected:
            rr = 1.0 / rank
            break
    return (1.0 if found else 0.0, rr)


def forbidden_leak(case: dict, hits: list[dict], answer: str) -> bool:
    forbidden = case.get("forbidden_mentions") or []
    text = answer.lower()
    for token in forbidden:
        if token.lower() in text:
            return True
    for h in hits:
        doc = h.get("doc_id") or ""
        for bad in case.get("forbidden_doc_ids") or []:
            if doc == bad:
                return True
    return False


def answer_matches(case: dict, answer: str, citations: list[dict]) -> tuple[bool, bool, bool]:
    """Returns correctness, citation_ok, faithfulness heuristic."""
    if case.get("expect_refusal"):
        correct = is_refusal(answer)
        return correct, len(citations) == 0, correct

    must = case.get("must_mention") or []
    correct = any(m.replace(",", "") in answer.replace(",", "") for m in must)
    expected_docs = set(case.get("expected_doc_ids") or [])
    cited_docs = {c.get("doc_id") for c in citations}
    citation_ok = bool(expected_docs & cited_docs) if expected_docs else len(citations) > 0
    faithfulness = correct and citation_ok
    return correct, citation_ok, faithfulness


def percentile(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    values = sorted(values)
    idx = int(max(0, min(len(values) - 1, round((p / 100) * (len(values) - 1)))))
    return values[idx]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-llm", action="store_true", help="Retrieval-only mode")
    parser.add_argument("--ingest", action="store_true", help="Rebuild index before eval")
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="No progress on stderr (metrics JSON only on stdout)",
    )
    args = parser.parse_args()
    progress = ProgressReporter(enabled=not args.quiet)

    if args.ingest:
        from config import DOCUMENTS_DIR

        with progress.stage("Ingesting documents (reset index)"):
            idx = HybridIndex()
            idx.ingest_folder(DOCUMENTS_DIR, reset=True)

    with progress.stage("Loading hybrid index & embedding model"):
        index = HybridIndex()

    cases = load_cases()
    mode = (
        "live LLM"
        if not args.skip_llm and OPENROUTER_API_KEY
        else "mock answers (--skip-llm or no API key)"
    )
    progress.info(f"Eval suite: {len(cases)} cases — {mode}")

    recalls, mrrs = [], []
    ans_corr, cite_acc, faith = [], [], []
    leaks = 0
    latencies: list[float] = []
    case_notes: list[str] = []

    engine = QAEngine(index)  # no per-question CLI noise during batch eval
    use_llm = not args.skip_llm and bool(OPENROUTER_API_KEY)

    progress.begin_batch("Running eval cases", len(cases))
    for case in cases:
        progress.advance_batch(case.get("id", "case"))
        r, m = recall_and_mrr(index, case)
        recalls.append(r)
        mrrs.append(m)
        if r < 1.0 or m < 1.0:
            hits_r = index.hybrid_search(
                case["question"], case["user_role"], top_k=TOP_K
            )
            case_notes.append(
                f"retrieval {case.get('id')}: recall={r} mrr={m} "
                f"top_docs={[_base_doc_id(h.get('doc_id')) for h in hits_r]}"
            )

        if use_llm:
            out = engine.answer(case["question"], case["user_role"])
            trace_path = ROOT / "data" / "traces" / f"{out['trace_id']}.json"
            latency = 0.0
            if trace_path.exists():
                latency = json.loads(trace_path.read_text()).get("latency", {}).get("total_ms", 0)
            latencies.append(latency)
            hits = json.loads(trace_path.read_text()).get("retrieved_chunks", []) if trace_path.exists() else []
            if forbidden_leak(case, hits, out["answer"]):
                leaks += 1
                if progress.enabled:
                    progress.info(f"Permission leak: {case.get('id')}", done=True)
            c, cit, fth = answer_matches(case, out["answer"], out.get("citations") or [])
            if not c or not cit or not fth:
                case_notes.append(
                    f"answer {case.get('id')}: correct={c} citation={cit} "
                    f"faithfulness={fth} snippet={out['answer'][:120]!r}"
                )
        else:
            hits = index.hybrid_search(case["question"], case["user_role"], top_k=TOP_K)
            topic_ok = retrieval_supports_question(case["question"], hits)
            if case.get("expect_refusal") or not topic_ok:
                mock_answer = REFUSAL_ANSWER
            elif hits:
                mock_answer = hits[0].get("text", "")[:200]
            else:
                mock_answer = REFUSAL_ANSWER
            mock_citations = []
            if hits and not case.get("expect_refusal"):
                mock_citations = [{"doc_id": hits[0].get("doc_id")}]
            if forbidden_leak(case, hits, mock_answer):
                leaks += 1
                if progress.enabled:
                    progress.info(f"Permission leak: {case.get('id')}", done=True)
            c, cit, fth = answer_matches(case, mock_answer, mock_citations)

        ans_corr.append(1.0 if c else 0.0)
        cite_acc.append(1.0 if cit else 0.0)
        faith.append(1.0 if fth else 0.0)

    progress.end_batch()

    metrics = {
        "n_cases": len(cases),
        "recall_at_k": sum(recalls) / len(recalls),
        "mrr": sum(mrrs) / len(mrrs),
        "answer_correctness": sum(ans_corr) / len(ans_corr),
        "citation_accuracy": sum(cite_acc) / len(cite_acc),
        "faithfulness": sum(faith) / len(faith),
        "permission_leak_rate": leaks / len(cases),
        "permission_leaks": leaks,
        "latency_p50_ms": percentile(latencies, 50) if latencies else 0,
        "latency_p95_ms": percentile(latencies, 95) if latencies else 0,
        "used_live_llm": use_llm,
    }

    METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)
    METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    failed = []
    for key, threshold in THRESHOLDS.items():
        val = metrics.get(key)
        if val is None:
            continue
        if key == "permission_leak_rate":
            if val > threshold:
                failed.append(f"{key}={val} > {threshold}")
        elif key.startswith("latency"):
            if val > threshold and metrics["used_live_llm"]:
                failed.append(f"{key}={val} > {threshold}")
        elif key in ("answer_correctness", "citation_accuracy", "faithfulness"):
            if val < threshold and metrics["used_live_llm"]:
                failed.append(f"{key}={val} < {threshold}")
        else:
            if val < threshold:
                failed.append(f"{key}={val} < {threshold}")

    if progress.enabled:
        if failed:
            progress.info("Threshold check failed", done=True)
        else:
            progress.info("All thresholds passed", done=True)
        print(file=sys.stderr)

    print(json.dumps(metrics, indent=2))

    if case_notes:
        print("EVAL CASE NOTES:", file=sys.stderr)
        for line in case_notes:
            print(f"  {line}", file=sys.stderr)
    if failed:
        print("THRESHOLD FAILURES:", ", ".join(failed), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())