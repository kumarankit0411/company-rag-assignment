# Dataset

- **33** source files across **4 departments**: `hr/`, `finance/`, `engineering/`, `legal/`
- Formats: Markdown (majority), **DOCX**, **TXT**, **PDF**
- Each file has a sidecar `*.meta.json`:

```json
{
  "doc_id": "finance_q3_report",
  "title": "Q3 Financial Summary",
  "department": "finance",
  "sensitivity": "confidential",
  "allowed_roles": ["finance", "executive"],
  "last_updated": "2024-10-28"
}
```

If `allowed_roles` is omitted in metadata, ingestion defaults to **`executive` only**.

Regenerate everything:

```bash
python scripts/bootstrap_dataset.py
```