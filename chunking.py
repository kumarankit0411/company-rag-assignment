"""Structure-aware chunking with optional fixed-size baseline for experiments."""
from __future__ import annotations

from dataclasses import dataclass

from filesystem_tools import LoadedDocument


@dataclass
class Chunk:
    chunk_id: str
    doc_id: str
    title: str
    department: str
    allowed_roles: list[str]
    sensitivity: str
    topics: list[str]
    heading_path: str
    text: str
    source_path: str
    last_updated: str = ""

    def to_dict(self) -> dict:
        return {
            "chunk_id": self.chunk_id,
            "doc_id": self.doc_id,
            "title": self.title,
            "department": self.department,
            "allowed_roles": self.allowed_roles,
            "sensitivity": self.sensitivity,
            "topics": self.topics,
            "heading_path": self.heading_path,
            "text": self.text,
            "source_path": self.source_path,
            "last_updated": self.last_updated,
        }


def heading_path_str(parts: list[str]) -> str:
    return " > ".join(parts) if parts else "Document"


def structure_aware_chunks(doc: LoadedDocument) -> list[Chunk]:
    chunks: list[Chunk] = []
    meta = doc.meta
    roles = meta.allowed_roles or []
    for idx, (path_parts, text) in enumerate(doc.text_blocks):
        text = text.strip()
        if not text:
            continue
        prefix = f"[{heading_path_str(path_parts)}]\n" if path_parts else ""
        chunks.append(
            Chunk(
                chunk_id=f"{meta.doc_id}:{idx}",
                doc_id=meta.doc_id,
                title=meta.title,
                department=meta.department,
                allowed_roles=roles,
                sensitivity=meta.sensitivity,
                topics=list(meta.topics),
                heading_path=heading_path_str(path_parts),
                text=prefix + text,
                source_path=meta.source_path,
                last_updated=meta.last_updated,
            )
        )
    return chunks


def fixed_size_chunks(doc: LoadedDocument, size: int = 400, overlap: int = 80) -> list[Chunk]:
    """Naive sliding window over concatenated text (for notebook comparison)."""
    full_parts = []
    for path_parts, text in doc.text_blocks:
        full_parts.append(f"{heading_path_str(path_parts)}\n{text}")
    full = "\n\n".join(full_parts)
    chunks: list[Chunk] = []
    meta = doc.meta
    start = 0
    idx = 0
    while start < len(full):
        end = min(len(full), start + size)
        piece = full[start:end].strip()
        if piece:
            chunks.append(
                Chunk(
                    chunk_id=f"{meta.doc_id}:fixed:{idx}",
                    doc_id=meta.doc_id,
                    title=meta.title,
                    department=meta.department,
                    allowed_roles=meta.allowed_roles or [],
                    sensitivity=meta.sensitivity,
                    topics=list(meta.topics),
                    heading_path="Fixed window",
                    text=piece,
                    source_path=meta.source_path,
                    last_updated=meta.last_updated,
                )
            )
            idx += 1
        if end >= len(full):
            break
        start = end - overlap
    return chunks