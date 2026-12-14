# Incident Severity Definitions

Use the highest applicable severity when multiple symptoms present. Customer comms templates live in Statuspage playbooks.

## SEV1

Complete outage of customer-facing API. Authentication widely failing counts as SEV1 even if partial UI remains. Executive notification within **30 minutes**. Bridge open until stable **30 minutes**.

Examples: regional API unavailable, data corruption affecting billing, active security breach with customer impact.

## SEV2

Material degradation affecting **>10%** of users. Elevated error rates, latency **2×** SLA for core endpoints, or partial feature loss with no workaround. Customer status update recommended within **60 minutes**.

SEV3 and SEV4 cover limited user impact and internal-only issues; see full matrix in Confluence.
