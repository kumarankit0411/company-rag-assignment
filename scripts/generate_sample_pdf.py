"""Create a minimal text PDF for ingestion testing."""
from __future__ import annotations

import json
from pathlib import Path

from pypdf import PdfWriter
from pypdf.generic import (
    DecodedStreamObject,
    DictionaryObject,
    NameObject,
    NumberObject,
)


def _simple_pdf_bytes(text: str) -> bytes:
    """Build a one-page PDF with drawn text (content stream, no external deps)."""
    lines = text.replace("\r", "").split("\n")[:40]
    y = 750
    content_lines = ["BT", "/F1 12 Tf"]
    for line in lines:
        safe = line.replace("(", "\\(").replace(")", "\\)")
        content_lines.append(f"50 {y} Td ({safe}) Tj 0 -16 Td")
        y -= 16
    content_lines.append("ET")
    stream = "\n".join(content_lines).encode("latin-1", errors="replace")

    writer = PdfWriter()
    page = writer.add_blank_page(width=612, height=792)

    font = DictionaryObject(
        {
            NameObject("/Type"): NameObject("/Font"),
            NameObject("/Subtype"): NameObject("/Type1"),
            NameObject("/BaseFont"): NameObject("/Helvetica"),
        }
    )
    font_ref = writer._add_object(font)  # type: ignore[attr-defined]

    resources = DictionaryObject(
        {
            NameObject("/Font"): DictionaryObject({NameObject("/F1"): font_ref}),
        }
    )
    resources_ref = writer._add_object(resources)  # type: ignore[attr-defined]

    stream_obj = DecodedStreamObject()
    stream_obj.set_data(stream)
    stream_ref = writer._add_object(stream_obj)  # type: ignore[attr-defined]

    page[NameObject("/Resources")] = resources_ref
    page[NameObject("/Contents")] = stream_ref

    from io import BytesIO

    buf = BytesIO()
    writer.write(buf)
    return buf.getvalue()


def generate_pdf(path: Path, meta: dict, text: str) -> None:
    from doc_last_updated import finalize_doc_meta

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(_simple_pdf_bytes(text))
    meta_path = path.with_suffix(path.suffix + ".meta.json")
    meta_path.write_text(json.dumps(finalize_doc_meta(meta), indent=2), encoding="utf-8")