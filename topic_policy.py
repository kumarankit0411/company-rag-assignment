"""
Topic labels + query-time sufficiency checks (no per-question prompt rules).

Chunks carry topic tags from document metadata. For some questions we require
at least one retrieved chunk to match a topic — otherwise refuse before the LLM.
"""
from __future__ import annotations

# Default topics by doc_id when sidecar JSON omits "topics"
DOC_TOPIC_DEFAULTS: dict[str, list[str]] = {
    "hr_travel_policy": ["hr_policy"],
    "hr_pto_policy": ["hr_policy"],
    "hr_remote_work": ["hr_policy"],
    "hr_benefits_overview": ["hr_policy"],
    "hr_intern_handbook": ["hr_policy"],
    "hr_onboarding_checklist": ["hr_policy"],
    "hr_performance_reviews": ["hr_performance"],
    "hr_parental_leave": ["hr_policy"],
    "hr_code_of_conduct": ["hr_policy"],
    "finance_q3_report": ["finance_revenue"],
    "finance_expense_policy": ["finance_policy"],
    "finance_budget_2025": ["finance_confidential"],
    "finance_audit_memo": ["executive_audit"],
    "finance_arr_metrics": ["finance_arr"],
    "finance_invoice_sla": ["finance_policy"],
    "finance_tax_calendar": ["finance_confidential"],
    "finance_wire_policy": ["finance_wire"],
    "finance_board_summary": ["executive_board"],
    "eng_oncall": ["engineering"],
    "eng_api_versioning": ["engineering"],
    "eng_security_sdle": ["engineering"],
    "eng_data_retention": ["data_retention"],
    "eng_infra_k8s": ["engineering"],
    "eng_incident_sev": ["engineering"],
    "eng_rag_architecture": ["engineering"],
    "eng_slack_bots": ["engineering"],
    "eng_legacy_monolith": ["engineering"],
    "legal_nda_template": ["legal_nda"],
    "legal_privacy_policy": ["legal_privacy"],
    "legal_vendor_dpa": ["legal_confidential"],
    "legal_export_control": ["legal_confidential"],
    "legal_litigation_hold": ["litigation_hold"],
    "legal_soc2_scope": ["legal_confidential"],
}


def normalize_topics(raw: list[str] | str | None, doc_id: str = "") -> list[str]:
    if isinstance(raw, str):
        parts = [p.strip() for p in raw.split(",") if p.strip()]
        if parts:
            return parts
    if isinstance(raw, list) and raw:
        return [str(t).strip() for t in raw if str(t).strip()]
    return list(DOC_TOPIC_DEFAULTS.get(doc_id, ["general"]))


def infer_required_topics(question: str) -> frozenset[str]:
    """Map question to topics that must appear in retrieved context to allow an answer."""
    q = question.lower()
    required: set[str] = set()

    if "litigation hold" in q or ("deletion" in q and "hold" in q):
        required.add("litigation_hold")
    if "q3 revenue" in q:
        required.add("finance_revenue")
    if "current arr" in q or ("arr" in q and "september" in q):
        required.add("finance_arr")
    if "ceo transition" in q or ("ceo" in q and "effective" in q):
        required.add("executive_board")
    if "duplicate vendor" in q or "vendor payment amount" in q:
        required.add("executive_audit")
    if "wire amount" in q or "two finance signers" in q:
        required.add("finance_wire")
    if "mutual nda" in q or "nda term" in q:
        required.add("legal_nda")
    if "rating of 3" in q or ("performance review" in q and "rating" in q):
        required.add("hr_performance")

    return frozenset(required)


def chunk_topics(chunk: dict) -> set[str]:
    csv = chunk.get("topics_csv") or ""
    return {t for t in csv.split(",") if t}


def retrieval_supports_question(question: str, chunks: list[dict]) -> bool:
    """
    If the question implies specific topics, at least one retrieved chunk must
    carry that topic. Prevents answering from tangentially related docs.
    """
    if not chunks:
        return False
    required = infer_required_topics(question)
    if not required:
        return True
    retrieved = set()
    for ch in chunks:
        retrieved |= chunk_topics(ch)
    return bool(required & retrieved)