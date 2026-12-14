"""
Ingest company documents into a permission-tagged hybrid index (semantic + BM25).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import chromadb
import numpy as np
from rank_bm25 import BM25Okapi

from access_control import role_may_access
from embedding_model import get_embedding_model
from chunking import Chunk, structure_aware_chunks
from config import (
    BM25_PATH,
    CHROMA_DIR,
    DOCUMENTS_DIR,
    EMBEDDING_MODEL,
    INDEX_DIR,
    RRF_K,
    TOP_K,
    VALID_ROLES,
)
from filesystem_tools import iter_document_paths, load_document


COLLECTION_NAME = "company_docs"


def _role_metadata_flags(allowed_roles: list[str]) -> dict[str, int]:
    """Chroma metadata filters require scalar fields — one flag per role."""
    from access_control import normalize_allowed_roles

    roles = normalize_allowed_roles(allowed_roles)
    flags = {}
    for role in VALID_ROLES:
        if role == "executive":
            continue
        flags[f"access_{role}"] = 1 if role in roles else 0
    flags["allowed_roles_csv"] = ",".join(sorted(roles))
    return flags


def chunk_to_chroma_metadata(chunk: Chunk) -> dict[str, Any]:
    meta = {
        "chunk_id": chunk.chunk_id,
        "doc_id": chunk.doc_id,
        "title": chunk.title,
        "department": chunk.department,
        "sensitivity": chunk.sensitivity,
        "heading_path": chunk.heading_path,
        "source_path": chunk.source_path,
        "topics_csv": ",".join(sorted(chunk.topics)),
        **_role_metadata_flags(chunk.allowed_roles),
    }
    if chunk.last_updated:
        meta["last_updated"] = chunk.last_updated
    return meta


class HybridIndex:
    def __init__(self, embedding_model: str = EMBEDDING_MODEL):
        INDEX_DIR.mkdir(parents=True, exist_ok=True)
        CHROMA_DIR.mkdir(parents=True, exist_ok=True)
        self.model = get_embedding_model(embedding_model)
        self.client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"},
        )
        self.bm25: BM25Okapi | None = None
        self.bm25_chunks: list[dict] = []
        self._load_bm25()

    def _load_bm25(self) -> None:
        if BM25_PATH.exists():
            data = json.loads(BM25_PATH.read_text(encoding="utf-8"))
            self.bm25_chunks = data
            tokenized = [c["tokens"] for c in data]
            if tokenized:
                self.bm25 = BM25Okapi(tokenized)

    def _tokenize(self, text: str) -> list[str]:
        return text.lower().split()

    def _where_for_role(self, user_role: str) -> dict | None:
        user_role = user_role.strip().lower()
        if user_role == "executive":
            return None
        if user_role not in VALID_ROLES:
            return {"access_employee": 1}  # impossible for unknown — return empty via filter
        return {f"access_{user_role}": 1}

    def ingest_folder(self, docs_dir: Path, reset: bool = False) -> int:
        if reset:
            self.client.delete_collection(COLLECTION_NAME)
            self.collection = self.client.get_or_create_collection(
                name=COLLECTION_NAME,
                metadata={"hnsw:space": "cosine"},
            )
            if BM25_PATH.exists():
                BM25_PATH.unlink()

        all_chunks: list[Chunk] = []
        for path in iter_document_paths(docs_dir):
            loaded = load_document(path)
            all_chunks.extend(structure_aware_chunks(loaded))

        if not all_chunks:
            return 0

        ids = [c.chunk_id for c in all_chunks]
        documents = [c.text for c in all_chunks]
        metadatas = [chunk_to_chroma_metadata(c) for c in all_chunks]
        embeddings = self.model.encode(documents, show_progress_bar=True).tolist()

        # Upsert in batches
        batch = 100
        for i in range(0, len(ids), batch):
            self.collection.upsert(
                ids=ids[i : i + batch],
                documents=documents[i : i + batch],
                metadatas=metadatas[i : i + batch],
                embeddings=embeddings[i : i + batch],
            )

        self.bm25_chunks = []
        for c in all_chunks:
            self.bm25_chunks.append(
                {
                    "chunk_id": c.chunk_id,
                    "doc_id": c.doc_id,
                    "text": c.text,
                    "title": c.title,
                    "heading_path": c.heading_path,
                    "allowed_roles": c.allowed_roles,
                    "topics_csv": ",".join(sorted(c.topics)),
                    "last_updated": c.last_updated,
                    "tokens": self._tokenize(c.text),
                }
            )
        BM25_PATH.write_text(json.dumps(self.bm25_chunks, indent=2), encoding="utf-8")
        tokenized = [c["tokens"] for c in self.bm25_chunks]
        self.bm25 = BM25Okapi(tokenized)
        return len(all_chunks)

    def _semantic_search(
        self, query: str, user_role: str, n: int
    ) -> list[tuple[str, float, dict]]:
        where = self._where_for_role(user_role)
        q_emb = self.model.encode([query]).tolist()
        kwargs: dict[str, Any] = {
            "query_embeddings": q_emb,
            "n_results": n,
            "include": ["documents", "metadatas", "distances"],
        }
        if where is not None:
            kwargs["where"] = where
        result = self.collection.query(**kwargs)
        out: list[tuple[str, float, dict]] = []
        ids = result["ids"][0] if result["ids"] else []
        dists = result["distances"][0] if result["distances"] else []
        metas = result["metadatas"][0] if result["metadatas"] else []
        docs = result["documents"][0] if result["documents"] else []
        for cid, dist, meta, doc in zip(ids, dists, metas, docs):
            meta = meta or {}
            meta["text"] = doc
            score = 1.0 - float(dist) if dist is not None else 0.0
            out.append((cid, score, meta))
        return out

    def _bm25_search(self, query: str, user_role: str, n: int) -> list[tuple[str, float, dict]]:
        if not self.bm25 or not self.bm25_chunks:
            return []
        scores = self.bm25.get_scores(self._tokenize(query))
        ranked = np.argsort(scores)[::-1]
        out: list[tuple[str, float, dict]] = []
        for idx in ranked:
            row = self.bm25_chunks[int(idx)]
            if not role_may_access(row.get("allowed_roles", []), user_role):
                continue
            out.append(
                (
                    row["chunk_id"],
                    float(scores[int(idx)]),
                    {
                        "chunk_id": row["chunk_id"],
                        "doc_id": row["doc_id"],
                        "title": row["title"],
                        "heading_path": row["heading_path"],
                        "allowed_roles_csv": ",".join(row.get("allowed_roles") or []),
                        "topics_csv": row.get("topics_csv", ""),
                        "last_updated": row.get("last_updated", ""),
                        "text": row["text"],
                    },
                )
            )
            if len(out) >= n:
                break
        return out

    @staticmethod
    def _rrf_merge(
        semantic: list[tuple[str, float, dict]],
        keyword: list[tuple[str, float, dict]],
        k: int = RRF_K,
    ) -> list[dict]:
        fused: dict[str, dict] = {}

        def add(rank_list: list[tuple[str, float, dict]], source: str) -> None:
            for rank, (cid, score, meta) in enumerate(rank_list, start=1):
                rrf = 1.0 / (k + rank)
                if cid not in fused:
                    fused[cid] = {
                        "chunk_id": cid,
                        "doc_id": meta.get("doc_id"),
                        "title": meta.get("title"),
                        "heading_path": meta.get("heading_path"),
                        "text": meta.get("text", ""),
                        "semantic_score": 0.0,
                        "keyword_score": 0.0,
                        "rrf_score": 0.0,
                    }
                fused[cid]["rrf_score"] += rrf
                if source == "semantic":
                    fused[cid]["semantic_score"] = score
                else:
                    fused[cid]["keyword_score"] = score
                for key in (
                    "allowed_roles_csv",
                    "department",
                    "sensitivity",
                    "topics_csv",
                    "last_updated",
                ):
                    if meta.get(key):
                        fused[cid][key] = meta[key]

        add(semantic, "semantic")
        add(keyword, "keyword")
        merged = sorted(fused.values(), key=lambda x: x["rrf_score"], reverse=True)
        return merged[:TOP_K]

    def hybrid_search(
        self, query: str, user_role: str, top_k: int = TOP_K
    ) -> list[dict]:
        over = max(top_k * 4, 20)
        sem = self._semantic_search(query, user_role, over)
        kw = self._bm25_search(query, user_role, over)
        results = self._rrf_merge(sem, kw)[:top_k]
        return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Build hybrid RAG index from documents/")
    parser.add_argument(
        "--docs",
        type=Path,
        default=DOCUMENTS_DIR,
        help="Folder containing company documents",
    )
    parser.add_argument("--reset", action="store_true", help="Drop and rebuild index")
    args = parser.parse_args()
    index = HybridIndex()
    n = index.ingest_folder(args.docs, reset=args.reset)
    print(f"Ingested {n} chunks from {args.docs}")


if __name__ == "__main__":
    main()