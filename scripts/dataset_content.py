"""
Detailed synthetic company document bodies for bootstrap_dataset.py.
Keeps eval-critical facts (dollar amounts, limits, dates) unchanged.
"""

HR_DOCS = [
    (
        "hr_travel_policy.md",
        {
            "doc_id": "hr_travel_policy",
            "title": "Travel and Expense Policy",
            "department": "hr",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "finance", "executive"],
        },
        """# Travel and Expense Policy

Effective date: January 1, 2025. Applies to all full-time employees and contractors on assignments longer than 30 days. This policy aligns with IRS accountable-plan rules and our corporate card program.

## Meals

Employees can claim up to **$75 per day** for meals while travelling on approved business. The daily limit covers breakfast, lunch, dinner, and reasonable gratuity; alcohol is not reimbursable unless entertaining an approved client and pre-clearing with your manager.

Receipts are required for any single meal over **$25**. On travel days with fewer than 8 hours away from home, meal reimbursement is limited to **$40**. Team dinners during conferences may be expensed to a host manager's budget code with attendee list attached.

International travel uses the same USD caps unless Finance publishes a local per-diem addendum for a region.

## Lodging

Nightly lodging is capped at **$220** in tier-1 cities (New York, San Francisco, London, Tokyo) and **$160** elsewhere. Taxes and resort fees count toward the cap. Employees should book through the corporate travel portal where negotiated rates apply.

Extended stays over **14 nights** require manager approval and should use extended-stay properties when available. Lodging upgrades (suite, view) are not reimbursable without VP approval tied to client hosting.

## Approval

Trips over **$2,500** total estimated cost (airfare, hotel, ground transport, meals) require manager approval before booking. Finance may audit trips quarterly. Emergency travel may be booked first and approved within **48 hours** with written justification.

| Trip type | Pre-approval required | Notes |
| --- | --- | --- |
| Domestic under $2,500 | Manager discretion | Book via travel portal |
| International any amount | Director + Finance | Visa lead time 3 weeks |
| Conference attendance | Manager + department budget | ROI summary attached |

## Ground transportation

Rideshare and taxis are preferred over rental cars in tier-1 cities. Rental cars require business justification and compact-or-larger class only. Mileage reimbursement for personal vehicles follows IRS rate published each January.
""",
    ),
    (
        "hr_pto_policy.md",
        {
            "doc_id": "hr_pto_policy",
            "title": "Paid Time Off Policy",
            "department": "hr",
            "sensitivity": "internal",
            "allowed_roles": ["intern", "employee", "manager", "executive"],
        },
        """# Paid Time Off Policy

PTO combines vacation and personal days. Sick leave is tracked separately under the illness and safety policy.

## Accrual

Full-time employees accrue **15 days** of PTO per year; interns receive **5 days**. Accrual begins on day one but is not usable until after **30 days** of employment. Part-time employees accrue pro-rata by scheduled hours.

Unused accrual stops at **1.5× annual entitlement** until time is taken. Employees transferring between countries receive a prorated conversion during the mobility window.

## Carryover

Up to **5 unused days** may roll to the next calendar year. Amounts above the cap are forfeited on March 31 unless a written carryover exception is granted by HR for business-critical deadlines. Rolled days must be used by June 30 of the following year.

## Blackout

Customer support teams have a **December 15–31 blackout** unless pre-approved by the support director. Product launch teams may have additional blackout windows published in the release calendar each quarter.

Managers must respond to PTO requests within **5 business days**. Denials require an alternate window or business reason documented in the HRIS.

## Request process

Submit requests in Workday at least **2 weeks** ahead for trips of 3+ consecutive days. For same-week requests, sync with your manager on coverage before submitting.
""",
    ),
    (
        "hr_remote_work.md",
        {
            "doc_id": "hr_remote_work",
            "title": "Remote Work Guidelines",
            "department": "hr",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# Remote Work Guidelines

Hybrid work is the default for eligible roles. Fully remote arrangements require VP approval and are revisited annually.

## Eligibility

Roles tagged **Hybrid-eligible** may work remotely up to **3 days per week**. On-site days should overlap with core collaboration hours (**10:00–16:00** local time). Roles marked **On-site required** include data-center staff, lab hardware engineers, and new hires during their first **90 days** unless exempted.

International remote work is limited to countries where we have an entity or an approved EOR partner. Tax and immigration review is mandatory before moves longer than **30 days**.

## Equipment

The company provides a **$500** home office stipend once every **36 months** for eligible hybrid employees. The stipend covers chair, desk, monitor, or peripherals; receipts are required. Standard laptop and dock are issued separately and remain company property.

Employees must maintain a secure workspace: locked screen, company VPN for internal systems, and no household members accessing confidential calls. Ethernet is recommended for video-intensive roles.

## Communication expectations

Respond to Slack within **4 hours** on working days. Attend standing meetings on on-site days when they are tagged collocated. Document decisions in Notion or the team wiki to include remote teammates.
""",
    ),
    (
        "hr_benefits_overview.md",
        {
            "doc_id": "hr_benefits_overview",
            "title": "Benefits Overview",
            "department": "hr",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# Benefits Overview

Open enrollment is each November for plans effective January 1. Life events permit mid-year changes within **30 days** of the event.

## Health

We offer **PPO and HMO** plans; the company pays **80%** of employee premiums and **60%** of dependent premiums for the base plan tier. Premium buy-up options include dental, vision, and EAP with eight counseling sessions per year at no cost.

Out-of-network coverage is available on the PPO with higher coinsurance. FSA and HSA accounts are available depending on plan choice; the company contributes **$500** annually to employee HSAs when enrolled in the HDHP.

## 401k

Match is **4%** of salary after **90 days** of employment. Vesting is **immediate** for employee deferrals and **graded over 3 years** for the match. Roth 401k deferrals are supported. Loans are permitted per plan document rules.

## Additional programs

Parental leave, tuition reimbursement up to **$5,250** per year, and wellness stipend **$50/month** for fitness or mental-health apps are described in separate policies linked from the HR portal.
""",
    ),
    (
        "hr_intern_handbook.md",
        {
            "doc_id": "hr_intern_handbook",
            "title": "Intern Handbook",
            "department": "hr",
            "sensitivity": "public",
            "allowed_roles": ["intern", "employee", "manager", "executive"],
        },
        """# Intern Handbook

Welcome to the internship program. This handbook summarizes expectations; interns also follow the employee code of conduct.

## Conduct

Interns must follow the code of conduct and complete **security training** in week one. Professional behavior is expected in office, remote, and company-sponsored social settings. Report concerns to HR or the anonymous hotline.

Interns receive limited system access. Production database access is prohibited unless explicitly granted for a scoped project with mentor supervision. Do not share credentials or screenshots of internal tools on social media.

## Mentorship

Each intern is assigned a **mentor** and a **30/60/90 day** plan. Weekly 1:1s with the mentor are required. Mid-internship feedback occurs at day **45**; final evaluations feed university programs and full-time offer decisions.

Interns present a **capstone demo** in the final week to their host team. Offer considerations include technical growth, collaboration, and adherence to schedule.
""",
    ),
    (
        "hr_onboarding_checklist.md",
        {
            "doc_id": "hr_onboarding_checklist",
            "title": "Onboarding Checklist",
            "department": "hr",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# Onboarding Checklist

People Ops sends this checklist to every new hire and their manager. Completion targets: **100% by end of week two**.

## Day 1

Complete I-9, receive laptop, and attend **culture orientation**. Badge photo and emergency contacts are collected in the HRIS. Managers should greet the hire, assign a buddy, and review first-week meetings before lunch.

IT provisions laptop, email, and Slack. Security requires password manager enrollment and phishing-basics module before granting production read access.

## Week 1

Set up payroll, benefits elections, and **GitHub SSO** access. New engineers complete local dev environment setup using the team README. All hires read the information security policy and acknowledge in the learning system.

Managers schedule role expectations conversation and 30-day success metrics by day **5**. HR checks checklist completion in a standup with hiring managers each Friday.
""",
    ),
    (
        "hr_performance_reviews.md",
        {
            "doc_id": "hr_performance_reviews",
            "title": "Performance Review Cycle",
            "department": "hr",
            "sensitivity": "internal",
            "allowed_roles": ["manager", "executive"],
        },
        """# Performance Review Cycle

Confidential: for managers and executives only. Do not discuss ratings with employees until calibrated results are released.

## Cycle

Reviews run every **6 months** with calibrations in **June and December**. Self-assessments open two weeks before manager due date. Peer feedback is optional but encouraged for senior ICs and managers.

Calibration sessions use a forced distribution guideline: at most **20%** at rating **5**, at least **10%** development plans for ratings **1–2**. HR business partners facilitate cross-team calibration for shared organizations.

## Ratings

Scale is **1–5**; a **3** means fully meeting expectations. A **4** indicates consistent above-expectation impact; **5** is exceptional and org-wide scope. **2** signals partial meeting with improvement plan; **1** is not meeting with documented plan and HR involvement.

Compensation adjustments tie to calibrated ratings, market bands, and budget envelopes communicated in the compensation memo each cycle.
""",
    ),
    (
        "hr_parental_leave.md",
        {
            "doc_id": "hr_parental_leave",
            "title": "Parental Leave Policy",
            "department": "hr",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# Parental Leave Policy

Applies to birth, adoption, and foster placement. Coordinate with HR at least **30 days** before anticipated leave when possible.

## Primary caregiver

**12 weeks** paid leave at 100% base salary. Primary caregiver is the parent with principal caregiving responsibility during leave; documentation may be requested for adoption or surrogacy arrangements.

Benefits continue during leave. Equity vesting continues on the regular schedule. Bonus eligibility follows the annual bonus policy prorated by active months.

## Secondary caregiver

**4 weeks** paid leave at 100% base salary. Secondary leave must be taken within **12 months** of the qualifying event and may be split into two blocks with manager approval.

Return-to-work transitions include optional phased schedule up to **4 weeks** at **80%** time with full pay, subject to team capacity.
""",
    ),
]

FINANCE_DOCS = [
    (
        "finance_q3_report.md",
        {
            "doc_id": "finance_q3_report",
            "title": "Q3 Financial Summary",
            "department": "finance",
            "sensitivity": "confidential",
            "allowed_roles": ["finance", "executive"],
        },
        """# Q3 Financial Summary

Fiscal quarter ending September 30. Prepared by FP&A; distribution limited to Finance and Executive leadership. Do not forward externally.

## Revenue

**Q3 revenue was $48.2M**, up **9%** quarter over quarter. Growth was driven by expansion in existing enterprise accounts (+6 pts) and mid-market new logos (+3 pts). Professional services revenue was flat sequentially at **$3.1M**.

Customer churn remained under **1%** logo churn for the quarter. Largest renewals included two Fortune 500 accounts renewed multi-year.

## Operating margin

Operating margin improved to **22%**, up from **19%** in Q2. Savings came from infrastructure optimization and slower hiring in G&A. Sales and marketing spend as a percent of revenue decreased **2 pts** due to conference pullback.

R&D investment stayed at **28%** of revenue consistent with annual plan. Stock-based compensation expense was **$4.0M** for the quarter.

## Guidance

We reaffirm **full-year revenue guidance of $190M–$195M**. FX headwinds may pressure the low end by **$2M** if rates hold. Next update on the earnings call in November.
""",
    ),
    (
        "finance_expense_policy.md",
        {
            "doc_id": "finance_expense_policy",
            "title": "Corporate Card Policy",
            "department": "finance",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "finance", "executive"],
        },
        """# Corporate Card Policy

Issued by Finance for employees with recurring business spend. Personal use is prohibited and may result in termination.

## Limits

Individual cards default to **$3,000** monthly limit. Temporary increases require manager approval in the card portal. Engineering infrastructure cards follow a separate policy with higher limits and stricter monitoring.

Declined transactions should be resolved same-day during business travel. Finance reviews inactive cards quarterly and closes accounts with **90 days** no activity.

## Receipts

Expenses over **$25** require itemized receipts within **10 days** of transaction. Attach receipts in Expensify with correct cost center and project code. Missing receipts trigger manager escalation after **15 days**.

Personal expenses mistakenly charged must be reimbursed to the company within **7 days**. Repeat violations affect card eligibility.
""",
    ),
    (
        "finance_budget_2025.md",
        {
            "doc_id": "finance_budget_2025",
            "title": "FY2025 Budget Overview",
            "department": "finance",
            "sensitivity": "confidential",
            "allowed_roles": ["finance", "executive"],
        },
        """# FY2025 Budget Overview

Board-approved plan for fiscal year 2025. Confidential — finance and executive distribution only.

## Engineering

Engineering OPEX budget is **$42M**, including **$6M** for cloud infrastructure. Headcount plan adds **40** net engineers with emphasis on platform and security. Capitalized software development target is **$8M**.

Major projects funded: multi-region active-active, RAG platform GA, and compliance automation for SOC 2 evidence collection.

## Sales

Sales headcount budget allows **35** new hires in H1, weighted to enterprise AEs in North America and EMEA. Marketing programs budget **$12M** with **40%** allocated to demand gen and **25%** to brand events.

Quota assumptions use **$190M** baseline revenue with **115%** net retention in the enterprise segment.
""",
    ),
    (
        "finance_audit_memo.md",
        {
            "doc_id": "finance_audit_memo",
            "title": "Internal Audit Memo",
            "department": "finance",
            "sensitivity": "restricted",
            "allowed_roles": ["executive"],
        },
        """# Internal Audit Memo

Privileged and confidential — executive committee only. Not for distribution to finance staff without CFO approval.

## Finding

A **$120k** duplicate vendor payment was identified and recovered in October. The duplicate occurred when a legitimate invoice was paid and a second payment was released from a stale PO line after a partial receipt correction.

Root cause: missing three-way match on the second payment path in the legacy ERP connector. No evidence of fraud; process control failure.

## Recommendation

Enforce **three-way match** on all POs above **$10k**. Implement automated duplicate-invoice detection on vendor ID + amount + date window **14 days**. Internal Audit will retest controls in Q1.

Management response due within **30 days** with implementation owners and dates.
""",
    ),
    (
        "finance_arr_metrics.md",
        {
            "doc_id": "finance_arr_metrics",
            "title": "ARR Metrics Dashboard Notes",
            "department": "finance",
            "sensitivity": "confidential",
            "allowed_roles": ["finance", "executive"],
        },
        """# ARR Metrics Dashboard Notes

Definitions align with SaaS accounting review. Dashboard refreshes nightly from billing and CRM sources.

## Current ARR

**$156M** ARR as of September 30. Enterprise segment represents **62%** of ARR; mid-market **38%**. FX-adjusted growth **7%** year-over-year.

Logo count **1,240** paying customers. Average enterprise contract length **28 months**.

## Net retention

Net revenue retention is **118%**. Expansion driven by seat growth and premium SKU attach. Contraction primarily from downgrades in mid-market accounts affected by macro headwinds.

Gross retention **92%**. Churn spike in Q2 remediated with customer success outreach program launched in August.
""",
    ),
    (
        "finance_invoice_sla.md",
        {
            "doc_id": "finance_invoice_sla",
            "title": "Invoice Processing SLA",
            "department": "finance",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "finance", "executive"],
        },
        """# Invoice Processing SLA

Accounts Payable targets for vendor and employee reimbursements. Submit invoices to ap@company.com with PO number when applicable.

## Standard

Invoices are paid within **Net 45** unless contract says otherwise. Invoice date is day one; weekends and US holidays pause the clock. Early-pay discounts **2/10 Net 30** should be taken when cash flow allows — notify AP in the ticket.

Three-way match is required for PO-backed invoices over **$5,000**. Non-PO invoices need manager approval and cost center.

## Urgent

Urgent payments require **VP Finance** approval. Qualifying reasons: contractual penalty avoidance, shipment release, or payroll-critical contractor payments. Same-day wires processed before **2 PM ET** only.

Tracking: requesters receive status updates at intake, approval, and payment file transmission.
""",
    ),
    (
        "finance_tax_calendar.md",
        {
            "doc_id": "finance_tax_calendar",
            "title": "Tax Filing Calendar",
            "department": "finance",
            "sensitivity": "confidential",
            "allowed_roles": ["finance", "executive"],
        },
        """# Tax Filing Calendar

US federal and state obligations for calendar-year filers. Owned by Tax team; updates posted in the finance shared drive each January.

## Federal

Corporate federal return due **April 15** with extension option to **October 15**. Estimated tax payments due quarterly (April, June, September, January). R&D credit documentation collection starts **February 1**.

State nexus reviews occur quarterly as headcount and sales by state change. Transfer pricing memo refresh due **May 31** for intercompany services.
""",
    ),
    (
        "finance_wire_policy.md",
        {
            "doc_id": "finance_wire_policy",
            "title": "Wire Transfer Policy",
            "department": "finance",
            "sensitivity": "confidential",
            "allowed_roles": ["finance", "executive"],
        },
        """# Wire Transfer Policy

All outbound wires require documented business purpose and supporting invoice or contract excerpt. Phishing verification is mandatory for any new banking details.

## Dual approval

Wires above **$50,000** require **two finance signers** from the approved wire approver list maintained by Treasury. Same-day domestic wires above **$250,000** require CFO notification.

International wires must include SWIFT/BIC validation and sanctions screening. Cryptocurrency transfers are prohibited.

## Audit trail

Wire requests stored **7 years**. Monthly reconciliation of bank statements to wire log with exception review by Controller.
""",
    ),
]

ENGINEERING_DOCS = [
    (
        "eng_oncall.md",
        {
            "doc_id": "eng_oncall",
            "title": "On-Call Runbook",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# On-Call Runbook

Primary service: customer-facing API and authentication. PagerDuty schedule rotates weekly; overrides require manager ack.

## Rotation

Primary rotation is **one week**; secondary backs up escalation. Handoff happens Monday **09:00 UTC** with notes in #incidents. Primary carries the pager; secondary joins bridge within **15 minutes** if primary is unavailable.

Compensation: **$500** stipend per week on-call plus overtime rules per locality. Train new engineers with shadow week before solo primary.

## Response

**P1 incidents** require ack within **5 minutes**. Initial customer-facing status update within **20 minutes**. Incident commander assigned for SEV1/SEV2 per severity doc.

Runbook links live in Confluence under SRE > Runbooks. Post-incident reviews due within **5 business days** for SEV1–SEV2.
""",
    ),
    (
        "eng_api_versioning.md",
        {
            "doc_id": "eng_api_versioning",
            "title": "API Versioning Standard",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# API Versioning Standard

Public REST APIs must version in the URL path. Breaking changes never ship in-place on a stable major version.

## Policy

Breaking changes require a **new major version** `/v2`. Breaking changes include removed fields, semantic changes to enums, auth scope changes, and error code remapping. Additive optional fields are allowed in minor releases with changelog notice.

Publish OpenAPI specs in the developer portal for each major version. SDKs release within **30 days** of API GA for a major version.

## Sunset

Deprecated versions receive **12 months** of support from deprecation announcement. Headers `Sunset` and `Deprecation` follow RFC 8594. Traffic dashboards alert when deprecated version exceeds **5%** share late in sunset window.
""",
    ),
    (
        "eng_security_sdle.md",
        {
            "doc_id": "eng_security_sdle",
            "title": "Secure SDLC Checklist",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# Secure SDLC Checklist

Security is integrated into design, implementation, review, and release. Product security partners embed with feature teams for high-risk changes.

## Reviews

All repos require **CODEOWNERS** and **branch protection** on default branch. Two approvals for production deploy paths. Threat modeling required for features touching PII, auth, or payments.

Architecture decision records (ADRs) document security-relevant tradeoffs. External pen test findings tracked in Jira Security project.

## Scanning

**SAST** runs on every pull request in CI. **SCA** blocks merge on critical CVEs without exception ticket. Container images scanned in registry; only signed images deploy to production Kubernetes.

Secrets scanning runs on push; leaked credentials trigger automatic rotation playbook for cloud keys.
""",
    ),
    (
        "eng_data_retention.md",
        {
            "doc_id": "eng_data_retention",
            "title": "Data Retention Specification",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "legal", "executive"],
        },
        """# Data Retention Specification

Engineering implementation of Legal retention schedule. Deletion jobs are idempotent and logged for audit.

## Application logs

Production logs retained **90 days** in hot storage. Archived to object storage with **7 year** retention for security investigations. Debug trace sampling **1%** unless incident flag raises temporarily.

PII scrubbing applies before log indexing in third-party tools. IP addresses hashed after **30 days** in analytics pipelines.

## User data

Deleted accounts are purged within **30 days** from active stores. Backups roll off within **90 days** per backup retention policy. Legal hold suspends deletion for named accounts — see litigation hold procedure.

Customer data export available via privacy API; engineering SLA **72 hours** for manual escalations.
""",
    ),
    (
        "eng_infra_k8s.md",
        {
            "doc_id": "eng_infra_k8s",
            "title": "Kubernetes Cluster Policy",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# Kubernetes Cluster Policy

Clusters run on managed Kubernetes in two regions (primary us-east, DR eu-west). Platform team owns control plane; service teams own namespaces.

## Namespaces

Each team receives a **non-production** and **production** namespace. Naming: `team-env` (example `billing-prod`). Network policies default deny cross-namespace ingress except via service mesh gateways.

Resource quotas set CPU/memory ceilings per team; requests above quota need platform review.

## Limits

Default CPU request/limit ratio is **1:2**. Memory limits equal requests for Java services unless profiled. Liveness probes mandatory for production deployments; readiness probes must gate service mesh routing.

Pod security standards: restricted profile in production; baseline allowed in dev only. No privileged containers without CISO exception.
""",
    ),
    (
        "eng_incident_sev.md",
        {
            "doc_id": "eng_incident_sev",
            "title": "Incident Severity Definitions",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["intern", "employee", "manager", "executive"],
        },
        """# Incident Severity Definitions

Use the highest applicable severity when multiple symptoms present. Customer comms templates live in Statuspage playbooks.

## SEV1

Complete outage of customer-facing API. Authentication widely failing counts as SEV1 even if partial UI remains. Executive notification within **30 minutes**. Bridge open until stable **30 minutes**.

Examples: regional API unavailable, data corruption affecting billing, active security breach with customer impact.

## SEV2

Material degradation affecting **>10%** of users. Elevated error rates, latency **2×** SLA for core endpoints, or partial feature loss with no workaround. Customer status update recommended within **60 minutes**.

SEV3 and SEV4 cover limited user impact and internal-only issues; see full matrix in Confluence.
""",
    ),
    (
        "eng_rag_architecture.md",
        {
            "doc_id": "eng_rag_architecture",
            "title": "Internal RAG Platform Notes",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# Internal RAG Platform Notes

Architecture for enterprise document Q&A. Target GA after security review and eval gates in CI.

## Retrieval

Production uses **hybrid BM25 + vector** with reciprocal rank fusion. Default **K=5** chunks to the LLM. Role filters applied in the vector DB query and BM25 post-filter so restricted text never prompts the model.

Optional cross-encoder rerank evaluated in staging; **+4%** recall@5 in offline tests at **+120ms** p95 latency.

## Chunking

Prefer **structure-aware** chunks with heading paths in metadata. Avoid splitting tables across chunks. PDF ingestion uses layout-aware parsing where licenses allow.

Eval suite runs on each PR: retrieval recall, citation accuracy, permission leak tests must pass thresholds before merge.
""",
    ),
    (
        "eng_slack_bots.md",
        {
            "doc_id": "eng_slack_bots",
            "title": "Slack Bot Standards",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        """# Slack Bot Standards

All bots integrate via Slack Bolt with OAuth installed per workspace. Security review required before production tokens.

## Naming

Bots must use the **`corp-` prefix** and live in the **Integrations** Slack workspace. Display name includes team owner (example `corp-deploy — Platform`). User-facing descriptions explain data accessed and retention.

Bots posting to public channels need change management ticket. PII and credentials never logged by bot middleware; use structured trace IDs only.
""",
    ),
]

LEGAL_DOCS = [
    (
        "legal_nda_template.md",
        {
            "doc_id": "legal_nda_template",
            "title": "Mutual NDA Summary",
            "department": "legal",
            "sensitivity": "internal",
            "allowed_roles": ["manager", "legal", "executive"],
        },
        """# Mutual NDA Summary

Business summary of the standard mutual NDA template. Legal must approve non-standard terms before signature.

## Term

Standard mutual NDA term is **3 years** from last disclosure. Confidentiality survives termination for trade secrets indefinitely where applicable law permits.

Permitted disclosures: legal compulsion with notice, information already public without breach, and independently developed information.

## Governing law

Agreements default to **Delaware** law. Disputes: binding arbitration in San Francisco under AAA rules unless prohibited for a party.

Use CLM workflow for countersignature; store fully executed PDF in Ironclad repository.
""",
    ),
    (
        "legal_privacy_policy.md",
        {
            "doc_id": "legal_privacy_policy",
            "title": "Customer Privacy Policy Summary",
            "department": "legal",
            "sensitivity": "public",
            "allowed_roles": ["intern", "employee", "manager", "legal", "executive"],
        },
        """# Customer Privacy Policy Summary

Employee-facing summary of customer privacy practices. Customer-facing legal text published on the marketing site.

## Data collected

We collect account email, usage analytics, and support tickets. Payment card data is processed by PCI-compliant vendors; we store tokens only. Optional product telemetry uses hashed device identifiers.

Children's data: services not directed under **16**; do not knowingly collect.

## DSR

Data subject requests are fulfilled within **30 days**, extendable **30 days** with notice for complex requests. Identity verification required. Deletion requests propagate to subprocessors per DPA timelines.

Employees must route inbound privacy mail to privacy@company.com within **24 hours** of receipt.
""",
    ),
    (
        "legal_vendor_dpa.md",
        {
            "doc_id": "legal_vendor_dpa",
            "title": "Vendor DPA Requirements",
            "department": "legal",
            "sensitivity": "confidential",
            "allowed_roles": ["legal", "executive"],
        },
        """# Vendor DPA Requirements

Mandatory clauses for vendors processing personal data on our behalf. Procurement cannot sign data processing without Legal review.

## Subprocessors

Vendors must disclose **subprocessors** 30 days before changes. Objection window **14 days**; if unresolved, escalate to Legal and consider termination rights.

Flow-down requirements: same security schedule and breach notification obligations to subprocessors.

## Breach

Notify us within **72 hours** of a confirmed breach affecting our data. Include scope, remediation, and regulatory communications plan. We coordinate customer notice unless vendor fault requires vendor-led notice by contract.
""",
    ),
    (
        "legal_export_control.md",
        {
            "doc_id": "legal_export_control",
            "title": "Export Control Compliance",
            "department": "legal",
            "sensitivity": "confidential",
            "allowed_roles": ["legal", "executive"],
        },
        """# Export Control Compliance

Compliance with US EAR and applicable sanctions programs. Dual-use features require classification review before international sale.

## Screening

All hires and contractors undergo **export screening** before production access. Rescreen on transfer to roles with encryption or defense-adjacent customers.

Restricted country list updated quarterly from OFAC postings. Travel to sanctioned regions requires General Counsel pre-approval.
""",
    ),
    (
        "legal_litigation_hold.md",
        {
            "doc_id": "legal_litigation_hold",
            "title": "Litigation Hold Procedure",
            "department": "legal",
            "sensitivity": "restricted",
            "allowed_roles": ["legal", "executive"],
        },
        """# Litigation Hold Procedure

Issued when litigation is reasonably anticipated. Supersedes routine retention deletes until hold released in writing.

## Scope

When legal issues a hold, **automatic deletion jobs are suspended** for named custodians. IT preserves mailbox, Slack exports, and relevant S3 buckets per custodian list. Engineering disables purge crons for flagged accounts.

Custodians receive notice with examples of responsive material and preservation obligations. Failure to preserve may result in discipline and sanctions risk.
""",
    ),
    (
        "legal_soc2_scope.md",
        {
            "doc_id": "legal_soc2_scope",
            "title": "SOC 2 Scope Memo",
            "department": "legal",
            "sensitivity": "confidential",
            "allowed_roles": ["legal", "executive", "finance"],
        },
        """# SOC 2 Scope Memo

Type II examination period: April 1 – September 30. Auditor: external firm under engagement letter in Legal share.

## In scope

Production API, admin console, and **billing pipeline** are in SOC 2 Type II scope. Trust criteria: Security and Availability. Confidentiality and Privacy addenda evaluated for next cycle.

Out of scope: internal HRIS, marketing site static content, and sandbox tenants. Customer data environments in EU region included via bridge letter for subservice organizations.
""",
    ),
]

CODE_OF_CONDUCT_SECTIONS = [
    (
        "Harassment",
        """Harassment and discrimination are prohibited and must be reported to HR or the ethics hotline.
        
We maintain a workplace free of harassment based on protected characteristics. Unwelcome conduct, slurs, intimidation, and retaliation violate this policy. Managers must escalate reports within 24 hours. Investigations are confidential to the extent possible. Corrective action up to termination applies to confirmed violations.""",
    ),
    (
        "Gifts",
        """Employees may not accept gifts over $100 from vendors, partners, or customers.
        
Meals and branded swag under the threshold are allowed if occasional and disclosed in the quarterly gifts log. Government-facing employees follow stricter **$20** limit. Never accept cash or cash equivalents. When in doubt, decline and notify Procurement.""",
    ),
]

LEGACY_MONOLITH_TXT = """Legacy Monolith Decommission Plan
================================

Overview
--------
The billing monolith (codename "LedgerStone") will be retired after traffic moves to billing-v2 microservices. This document tracks engineering milestones and risk mitigations.

Timeline
--------
Decommission target date: Q2 next year. Traffic cutover uses canary at 5% increments with automatic rollback if error budget burn exceeds 2% in a one-hour window. Final 5% cohort includes largest enterprise tenants migrated last after soak period.

Dependencies
------------
Requires completion of dual-write reconciliation, parity tests on invoices and tax lines, and sign-off from Finance Operations. On-call runbook updated for billing-v2 only before final cutover.

Rollback
--------
Rollback window remains open for 30 days after 100% traffic. Keep read-only monolith replicas for audit queries until Finance confirms regulatory retention satisfied.
"""

BOARD_SUMMARY_PDF_TEXT = """Board Summary — Confidential Executive Only

CEO transition timeline: announcement in January, effective March.

Succession planning
-------------------
The board approved a phased transition. External communications coordinated with PR; internal town hall within 48 hours of public announcement. Interim reporting structure documented in closed session minutes.

Risk factors noted: customer concentration in two verticals, ongoing litigation hold in matter 2024-17, and FX exposure on EMEA renewals. No change to dividend policy this cycle.
"""