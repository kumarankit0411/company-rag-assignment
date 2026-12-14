"""Persist one JSON trace per QA request."""
from __future__ import annotations

import json
import time
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from config import TRACES_DIR


def new_trace_id() -> str:
    return f"tr_{uuid.uuid4().hex[:6]}"


@dataclass
class StageLatency:
    retrieval_ms: float = 0.0
    llm_ms: float = 0.0
    total_ms: float = 0.0


@dataclass
class AnswerTrace:
    trace_id: str
    question: str
    user_role: str
    access_filter: dict[str, Any]
    retrieved_chunks: list[dict[str, Any]]
    prompt: str
    raw_llm_response: str
    answer: str
    citations: list[dict[str, Any]]
    grounded: bool
    latency: StageLatency = field(default_factory=StageLatency)

    def save(self) -> Path:
        TRACES_DIR.mkdir(parents=True, exist_ok=True)
        path = TRACES_DIR / f"{self.trace_id}.json"
        path.write_text(json.dumps(asdict(self), indent=2), encoding="utf-8")
        return path


class Timer:
    def __init__(self) -> None:
        self._t0 = time.perf_counter()

    def elapsed_ms(self) -> float:
        return (time.perf_counter() - self._t0) * 1000