"""CLI progress output for qa_engine (stderr only; stdout stays JSON)."""
from __future__ import annotations

import sys
import threading
import time
from contextlib import contextmanager
from typing import Iterator


class ProgressReporter:
    """Human-readable stages for terminal runs."""

    def __init__(self, enabled: bool = True) -> None:
        self.enabled = enabled
        self._spinner_stop: threading.Event | None = None
        self._spinner_thread: threading.Thread | None = None
        self._batch_title: str = ""
        self._batch_total: int = 0
        self._batch_current: int = 0

    def info(self, message: str, *, done: bool = False) -> None:
        if not self.enabled:
            return
        mark = "✓" if done else "…"
        print(f" {mark} {message}", file=sys.stderr, flush=True)

    def _start_spinner(self, label: str) -> None:
        if not self.enabled or not sys.stderr.isatty():
            self.info(label)
            return
        self._spinner_stop = threading.Event()

        def spin() -> None:
            frames = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
            i = 0
            while not self._spinner_stop.wait(0.08):
                frame = frames[i % len(frames)]
                sys.stderr.write(f"\r {frame} {label}")
                sys.stderr.flush()
                i += 1
            sys.stderr.write("\r" + " " * (len(label) + 6) + "\r")
            sys.stderr.flush()

        self._spinner_thread = threading.Thread(target=spin, daemon=True)
        self._spinner_thread.start()

    def _stop_spinner(self) -> None:
        if self._spinner_stop is not None:
            self._spinner_stop.set()
        if self._spinner_thread is not None:
            self._spinner_thread.join(timeout=1.0)
        self._spinner_stop = None
        self._spinner_thread = None

    @contextmanager
    def stage(self, label: str) -> Iterator[None]:
        self._start_spinner(label)
        t0 = time.perf_counter()
        try:
            yield
        finally:
            ms = (time.perf_counter() - t0) * 1000
            self._stop_spinner()
            self.info(f"{label} ({ms:.0f} ms)", done=True)

    def _batch_label(self, item: str = "") -> str:
        head = f"{self._batch_title} [{self._batch_current}/{self._batch_total}]"
        return f"{head} {item}".strip()

    def begin_batch(self, title: str, total: int) -> None:
        """Show one spinner line that advances per item (eval cases, etc.)."""
        if not self.enabled or total <= 0:
            return
        self._batch_title = title
        self._batch_total = total
        self._batch_current = 0
        self._start_spinner(self._batch_label())

    def advance_batch(self, item: str) -> None:
        if not self.enabled or self._batch_total <= 0:
            return
        self._batch_current = min(self._batch_current + 1, self._batch_total)
        self._stop_spinner()
        self._start_spinner(self._batch_label(item))

    def end_batch(self) -> None:
        if not self.enabled or self._batch_total <= 0:
            return
        self._stop_spinner()
        self.info(f"{self._batch_title} — {self._batch_total} items", done=True)
        self._batch_total = 0