"""Load the sentence-transformers embedder once, from local cache when possible."""
from __future__ import annotations

import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from sentence_transformers import SentenceTransformer

_model: SentenceTransformer | None = None


def get_embedding_model(model_id: str | None = None) -> SentenceTransformer:
    """Reuse one in-process model; avoid Hugging Face Hub when cached locally."""
    global _model
    if _model is not None:
        return _model

    from sentence_transformers import SentenceTransformer

    from config import EMBEDDING_LOCAL_ONLY, EMBEDDING_MODEL

    name = model_id or EMBEDDING_MODEL
    if EMBEDDING_LOCAL_ONLY:
        try:
            _model = SentenceTransformer(name, local_files_only=True)
            return _model
        except (OSError, ValueError, FileNotFoundError):
            print(
                "Embedding model not found in local cache — downloading once. "
                "Future runs use the cache if EMBEDDING_LOCAL_ONLY=true.",
                file=sys.stderr,
            )
    _model = SentenceTransformer(name)
    return _model