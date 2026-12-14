#!/usr/bin/env python3
"""Generate 30+ synthetic company documents with access metadata."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from doc_last_updated import finalize_doc_meta
from dataset_content import (
    BOARD_SUMMARY_PDF_TEXT,
    CODE_OF_CONDUCT_SECTIONS,
    ENGINEERING_DOCS,
    FINANCE_DOCS,
    HR_DOCS,
    LEGACY_MONOLITH_TXT,
    LEGAL_DOCS,
)
from docx import Document

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "documents"


def write_meta(path: Path, meta: dict) -> None:
    path.write_text(json.dumps(finalize_doc_meta(meta), indent=2), encoding="utf-8")


def write_md(dept: str, filename: str, meta: dict, body: str) -> None:
    folder = DOCS / dept
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / filename
    path.write_text(body.strip() + "\n", encoding="utf-8")
    write_meta(path.with_suffix(path.suffix + ".meta.json"), meta)


def write_docx(dept: str, filename: str, meta: dict, sections: list[tuple[str, str]]) -> None:
    folder = DOCS / dept
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / filename
    doc = Document()
    doc.add_heading(meta["title"], level=0)
    for heading, text in sections:
        doc.add_heading(heading, level=1)
        for paragraph in text.strip().split("\n\n"):
            doc.add_paragraph(paragraph.replace("\n", " ").strip())
    doc.save(path)
    write_meta(path.with_suffix(path.suffix + ".meta.json"), meta)


def write_txt(dept: str, filename: str, meta: dict, body: str) -> None:
    folder = DOCS / dept
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / filename
    path.write_text(body.strip() + "\n", encoding="utf-8")
    write_meta(path.with_suffix(path.suffix + ".meta.json"), meta)


def main() -> None:
    if DOCS.exists():
        for p in DOCS.rglob("*"):
            if p.is_file() and p.name != "README.md":
                p.unlink()
    for filename, meta, body in HR_DOCS + FINANCE_DOCS + ENGINEERING_DOCS + LEGAL_DOCS:
        write_md(meta["department"], filename, meta, body)

    write_docx(
        "hr",
        "hr_code_of_conduct.docx",
        {
            "doc_id": "hr_code_of_conduct",
            "title": "Code of Conduct",
            "department": "hr",
            "sensitivity": "public",
            "allowed_roles": ["intern", "employee", "manager", "executive"],
        },
        CODE_OF_CONDUCT_SECTIONS,
    )

    write_txt(
        "engineering",
        "eng_legacy_monolith.txt",
        {
            "doc_id": "eng_legacy_monolith",
            "title": "Legacy Monolith Decommission Plan",
            "department": "engineering",
            "sensitivity": "internal",
            "allowed_roles": ["employee", "manager", "executive"],
        },
        LEGACY_MONOLITH_TXT,
    )

    from generate_sample_pdf import generate_pdf

    generate_pdf(
        DOCS / "finance" / "finance_board_summary.pdf",
        {
            "doc_id": "finance_board_summary",
            "title": "Board Summary",
            "department": "finance",
            "sensitivity": "restricted",
            "allowed_roles": ["executive"],
        },
        BOARD_SUMMARY_PDF_TEXT,
    )

    count = len(list(DOCS.rglob("*.*")))
    print(f"Wrote dataset under {DOCS} ({count} files including meta)")


if __name__ == "__main__":
    main()