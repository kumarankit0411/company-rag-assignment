"""
Load PDF, DOCX, TXT, and Markdown from a folder tree.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator

from docx import Document as DocxDocument
from pypdf import PdfReader


SUPPORTED_SUFFIXES = {".pdf", ".docx", ".txt", ".md", ".markdown"}


@dataclass
class DocumentMeta:
    doc_id: str
    title: str
    department: str
    allowed_roles: list[str]
    sensitivity: str = "internal"
    topics: list[str] = field(default_factory=list)
    source_path: str = ""
    last_updated: str = ""

    @classmethod
    def from_file(cls, path: Path, doc_id: str | None = None) -> DocumentMeta:
        sidecar = path.with_suffix(path.suffix + ".meta.json")
        if not sidecar.exists():
            sidecar = path.parent / f"{path.stem}.meta.json"
        data: dict = {}
        if sidecar.exists():
            data = json.loads(sidecar.read_text(encoding="utf-8"))
        resolved_id = doc_id or data.get("doc_id", path.stem)
        from topic_policy import normalize_topics

        return cls(
            doc_id=resolved_id,
            title=data.get("title", path.stem.replace("_", " ").title()),
            department=data.get("department", "general"),
            allowed_roles=data.get("allowed_roles", []),
            sensitivity=data.get("sensitivity", "internal"),
            topics=normalize_topics(data.get("topics"), resolved_id),
            source_path=str(path),
            last_updated=(data.get("last_updated") or "").strip(),
        )


@dataclass
class LoadedDocument:
    meta: DocumentMeta
    text_blocks: list[tuple[list[str], str]]  # (heading_path, text)
    raw_tables: list[str] = field(default_factory=list)


def iter_document_paths(root: Path) -> Iterator[Path]:
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES:
            if path.name.endswith(".meta.json"):
                continue
            yield path


def load_pdf(path: Path) -> list[tuple[list[str], str]]:
    reader = PdfReader(str(path))
    blocks: list[tuple[list[str], str]] = []
    current_path: list[str] = []
    buffer: list[str] = []

    heading_re = re.compile(r"^(#{1,4}\s+.+|[A-Z][A-Z0-9\s\-]{4,}$)")

    def flush():
        nonlocal buffer
        if buffer:
            blocks.append((list(current_path), "\n".join(buffer).strip()))
            buffer = []

    for page in reader.pages:
        text = page.extract_text() or ""
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            if heading_re.match(line) and len(line) < 120:
                flush()
                title = line.lstrip("#").strip()
                if line.startswith("#"):
                    level = len(line) - len(line.lstrip("#"))
                    current_path = current_path[: level - 1] + [title]
                else:
                    current_path = [title]
            else:
                buffer.append(line)
    flush()
    if not blocks:
        full = "\n".join(
            (p.extract_text() or "") for p in reader.pages
        ).strip()
        if full:
            blocks.append(([], full))
    return blocks


def load_docx(path: Path) -> list[tuple[list[str], str]]:
    doc = DocxDocument(str(path))
    blocks: list[tuple[list[str], str]] = []
    path_stack: list[str] = []
    buffer: list[str] = []

    def flush():
        nonlocal buffer
        if buffer:
            blocks.append((list(path_stack), "\n".join(buffer).strip()))
            buffer = []

    for para in doc.paragraphs:
        style = (para.style.name or "").lower()
        text = para.text.strip()
        if not text:
            continue
        if "heading" in style:
            flush()
            try:
                level = int(re.search(r"\d+", style).group())  # type: ignore
            except (AttributeError, TypeError):
                level = 1
            path_stack = path_stack[: level - 1] + [text]
        else:
            buffer.append(text)

    flush()

    for table in doc.tables:
        rows = []
        for row in table.rows:
            rows.append(" | ".join(cell.text.strip() for cell in row.cells))
        if rows:
            blocks.append((list(path_stack) + ["Table"], "\n".join(rows)))

    if not blocks:
        blocks.append(([], ""))
    return blocks


def load_markdown_or_txt(path: Path) -> list[tuple[list[str], str]]:
    text = path.read_text(encoding="utf-8")
    blocks: list[tuple[list[str], str]] = []
    path_stack: list[str] = []
    buffer: list[str] = []
    in_table = False
    table_lines: list[str] = []

    def flush():
        nonlocal buffer
        if buffer:
            blocks.append((list(path_stack), "\n".join(buffer).strip()))
            buffer = []

    def flush_table():
        nonlocal in_table, table_lines
        if table_lines:
            blocks.append((list(path_stack) + ["Table"], "\n".join(table_lines)))
            table_lines = []
        in_table = False

    for line in text.splitlines():
        if line.strip().startswith("|") and "|" in line[1:]:
            flush()
            in_table = True
            table_lines.append(line)
            continue
        if in_table:
            flush_table()
        m = re.match(r"^(#{1,6})\s+(.+)$", line)
        if m:
            flush()
            level = len(m.group(1))
            path_stack = path_stack[: level - 1] + [m.group(2).strip()]
        elif line.strip():
            buffer.append(line)
        elif buffer:
            flush()
    flush()
    if in_table:
        flush_table()
    if not blocks and text.strip():
        blocks.append(([], text.strip()))
    return blocks


def load_document(path: Path) -> LoadedDocument:
    meta = DocumentMeta.from_file(path)
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        blocks = load_pdf(path)
    elif suffix == ".docx":
        blocks = load_docx(path)
    else:
        blocks = load_markdown_or_txt(path)
    return LoadedDocument(meta=meta, text_blocks=blocks)