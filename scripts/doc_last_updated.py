"""ISO last_updated dates for synthetic document sidecars (YYYY-MM-DD)."""

from __future__ import annotations

DOC_LAST_UPDATED: dict[str, str] = {
    "hr_travel_policy": "2025-01-01",
    "hr_pto_policy": "2024-11-15",
    "hr_remote_work": "2025-02-01",
    "hr_benefits_overview": "2024-10-01",
    "hr_intern_handbook": "2024-09-01",
    "hr_onboarding_checklist": "2025-03-10",
    "hr_performance_reviews": "2024-12-01",
    "hr_parental_leave": "2025-01-15",
    "hr_code_of_conduct": "2024-06-01",
    "finance_q3_report": "2024-10-28",
    "finance_expense_policy": "2025-01-01",
    "finance_budget_2025": "2024-11-20",
    "finance_audit_memo": "2024-09-30",
    "finance_arr_metrics": "2024-10-05",
    "finance_invoice_sla": "2024-08-12",
    "finance_tax_calendar": "2024-12-15",
    "finance_wire_policy": "2025-02-18",
    "finance_board_summary": "2025-01-08",
    "eng_oncall": "2025-03-01",
    "eng_api_versioning": "2024-07-22",
    "eng_security_sdle": "2024-11-01",
    "eng_data_retention": "2025-02-10",
    "eng_infra_k8s": "2024-09-18",
    "eng_incident_sev": "2025-01-20",
    "eng_rag_architecture": "2024-12-10",
    "eng_slack_bots": "2024-05-30",
    "eng_legacy_monolith": "2024-10-15",
    "legal_nda_template": "2024-04-01",
    "legal_privacy_policy": "2025-01-01",
    "legal_vendor_dpa": "2024-08-20",
    "legal_export_control": "2024-11-25",
    "legal_litigation_hold": "2024-12-05",
    "legal_soc2_scope": "2024-09-01",
}


def finalize_doc_meta(meta: dict) -> dict:
    out = dict(meta)
    if not out.get("last_updated"):
        out["last_updated"] = DOC_LAST_UPDATED.get(out.get("doc_id", ""), "2025-01-15")
    return out