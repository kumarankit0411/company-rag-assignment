# Internal Audit Memo

Privileged and confidential — executive committee only. Not for distribution to finance staff without CFO approval.

## Finding

A **$120k** duplicate vendor payment was identified and recovered in October. The duplicate occurred when a legitimate invoice was paid and a second payment was released from a stale PO line after a partial receipt correction.

Root cause: missing three-way match on the second payment path in the legacy ERP connector. No evidence of fraud; process control failure.

## Recommendation

Enforce **three-way match** on all POs above **$10k**. Implement automated duplicate-invoice detection on vendor ID + amount + date window **14 days**. Internal Audit will retest controls in Q1.

Management response due within **30 days** with implementation owners and dates.
