# On-Call Runbook

Primary service: customer-facing API and authentication. PagerDuty schedule rotates weekly; overrides require manager ack.

## Rotation

Primary rotation is **one week**; secondary backs up escalation. Handoff happens Monday **09:00 UTC** with notes in #incidents. Primary carries the pager; secondary joins bridge within **15 minutes** if primary is unavailable.

Compensation: **$500** stipend per week on-call plus overtime rules per locality. Train new engineers with shadow week before solo primary.

## Response

**P1 incidents** require ack within **5 minutes**. Initial customer-facing status update within **20 minutes**. Incident commander assigned for SEV1/SEV2 per severity doc.

Runbook links live in Confluence under SRE > Runbooks. Post-incident reviews due within **5 business days** for SEV1–SEV2.
