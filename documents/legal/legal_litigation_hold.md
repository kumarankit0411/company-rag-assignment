# Litigation Hold Procedure

Issued when litigation is reasonably anticipated. Supersedes routine retention deletes until hold released in writing.

## Scope

When legal issues a hold, **automatic deletion jobs are suspended** for named custodians. IT preserves mailbox, Slack exports, and relevant S3 buckets per custodian list. Engineering disables purge crons for flagged accounts.

Custodians receive notice with examples of responsive material and preservation obligations. Failure to preserve may result in discipline and sanctions risk.
