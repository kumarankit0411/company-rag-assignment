"""Central configuration for paths, models, and API keys."""
from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def _env_bool(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in ("1", "true", "yes", "on")


# Use cached weights only (no Hub metadata checks). Falls back to one download if missing.
EMBEDDING_LOCAL_ONLY = _env_bool("EMBEDDING_LOCAL_ONLY", True)
if _env_bool("HF_HUB_OFFLINE", EMBEDDING_LOCAL_ONLY):
    os.environ["HF_HUB_OFFLINE"] = "1"
os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
os.environ.setdefault("TRANSFORMERS_VERBOSITY", "error")

PROJECT_ROOT = Path(__file__).resolve().parent
DOCUMENTS_DIR = PROJECT_ROOT / "documents"
INDEX_DIR = PROJECT_ROOT / "data" / "index"
CHROMA_DIR = INDEX_DIR / "chroma"
BM25_PATH = INDEX_DIR / "bm25_corpus.json"
TRACES_DIR = PROJECT_ROOT / "data" / "traces"

# Embeddings (local HuggingFace — no key required for ingestion)
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# Retrieval
TOP_K = int(os.getenv("TOP_K", "5"))
RRF_K = int(os.getenv("RRF_K", "60"))

# OpenRouter LLM
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")

# Default access when metadata is missing (most restrictive per assignment)
DEFAULT_ALLOWED_ROLES: list[str] = ["executive"]

# All roles used in the dataset / evals
VALID_ROLES = frozenset(
    {"intern", "employee", "manager", "finance", "legal", "executive"}
)

REFUSAL_ANSWER = "I don't have enough information to answer that."