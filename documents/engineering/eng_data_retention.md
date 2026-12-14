# Data Retention Specification

Engineering implementation of Legal retention schedule. Deletion jobs are idempotent and logged for audit.

## Application logs

Production logs retained **90 days** in hot storage. Archived to object storage with **7 year** retention for security investigations. Debug trace sampling **1%** unless incident flag raises temporarily.

PII scrubbing applies before log indexing in third-party tools. IP addresses hashed after **30 days** in analytics pipelines.

## User data

Deleted accounts are purged within **30 days** from active stores. Backups roll off within **90 days** per backup retention policy. Legal hold suspends deletion for named accounts — see litigation hold procedure.

Customer data export available via privacy API; engineering SLA **72 hours** for manual escalations.
