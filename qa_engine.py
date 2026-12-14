"""
Permission-aware cited QA over the hybrid index using OpenRouter.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from typing import Any

import httpx

from access_control import access_filter_for_role
from cli_ui import ProgressReporter
from config import (
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    OPENROUTER_MODEL,
    REFUSAL_ANSWER,
    TOP_K,
)
from rag_pipeline import HybridIndex
from topic_policy import infer_required_topics, retrieval_supports_question
from tracing import AnswerTrace, StageLatency, Timer, new_trace_id

SYSTEM_PROMPT = """You are a company knowledge assistant. The context chunks in the user message are already permission-filtered for that user's role.
Rules:
1. Answer ONLY using those chunks. Every factual claim must include an inline citation marker [1], [2], etc. matching the chunk numbers.
2. If the chunks do not support an answer, reply exactly: I don't have enough information to answer that.
3. Do not use outside knowledge. Do not guess.
4. Do not refer to policies, documents, or details that are not present in the provided chunks.
5. Keep answers concise (2-5 sentences unless listing policy details)."""


def build_context_block(chunks: list[dict]) -> str:
    parts = []
    for i, ch in enumerate(chunks, start=1):
        extra = ""
        if ch.get("last_updated"):
            extra = f"Last updated: {ch.get('last_updated')}\n"
        parts.append(
            f"[{i}] doc_id={ch.get('doc_id')} chunk_id={ch.get('chunk_id')}\n"
            f"Title: {ch.get('title')}\n"
            f"Section: {ch.get('heading_path')}\n"
            f"{extra}"
            f"{ch.get('text', '')}"
        )
    return "\n\n---\n\n".join(parts)


def call_openrouter(prompt: str, system: str = SYSTEM_PROMPT) -> str:
    if not OPENROUTER_API_KEY:
        raise RuntimeError(
            "OPENROUTER_API_KEY is not set. Copy .env.example to .env and add your key."
        )
    payload = {
        "model": OPENROUTER_MODEL,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.1,
    }
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/kumarankit0411/company-rag-assignment",
        "X-Title": "Company RAG QA",
    }
    with httpx.Client(timeout=60.0) as client:
        r = client.post(
            f"{OPENROUTER_BASE_URL}/chat/completions",
            headers=headers,
            json=payload,
        )
        r.raise_for_status()
        data = r.json()
    return data["choices"][0]["message"]["content"].strip()


def parse_citations(answer: str, chunks: list[dict]) -> list[dict]:
    refs = sorted({int(x) for x in re.findall(r"\[(\d+)\]", answer)})
    citations = []
    for ref in refs:
        if ref < 1 or ref > len(chunks):
            continue
        ch = chunks[ref - 1]
        excerpt = (ch.get("text") or "")[:240].replace("\n", " ")
        citations.append(
            {
                "ref": ref,
                "doc_id": ch.get("doc_id"),
                "title": ch.get("title"),
                "chunk_id": ch.get("chunk_id"),
                "excerpt": excerpt + ("..." if len(ch.get("text", "")) > 240 else ""),
            }
        )
    return citations


def is_refusal(text: str) -> bool:
    normalized = text.strip().lower().rstrip(".")
    return normalized == REFUSAL_ANSWER.lower().rstrip(".")


class QAEngine:
    def __init__(
        self,
        index: HybridIndex | None = None,
        progress: ProgressReporter | None = None,
    ):
        self.progress = progress
        if index is None:
            if progress:
                with progress.stage("Loading hybrid index & embedding model"):
                    index = HybridIndex()
            else:
                index = HybridIndex()
        self.index = index

    def answer(self, question: str, user_role: str) -> dict[str, Any]:
        trace_id = new_trace_id()
        total = Timer()
        access_filter = {
            **access_filter_for_role(user_role),
        }
        p = self.progress

        t_ret = Timer()
        if p:
            with p.stage(f"Hybrid search (role={user_role})"):
                chunks = self.index.hybrid_search(question, user_role, top_k=TOP_K)
        else:
            chunks = self.index.hybrid_search(question, user_role, top_k=TOP_K)
        retrieval_ms = t_ret.elapsed_ms()

        if p:
            p.info(
                f"Retrieved {len(chunks)} chunk(s) after access filter",
                done=True,
            )

        required_topics = infer_required_topics(question)
        topic_ok = retrieval_supports_question(question, chunks)
        access_filter["required_topics"] = sorted(required_topics)
        access_filter["topic_policy_satisfied"] = topic_ok
        if p and required_topics:
            p.info(
                f"Topic policy: requires {sorted(required_topics)} — "
                f"{'satisfied' if topic_ok else 'not satisfied'}",
                done=True,
            )

        if not chunks or not topic_ok:
            if p:
                reason = "No accessible context" if not chunks else "Topic policy — skipping LLM"
                p.info(f"{reason}", done=True)
            trace = AnswerTrace(
                trace_id=trace_id,
                question=question,
                user_role=user_role,
                access_filter=access_filter,
                retrieved_chunks=[],
                prompt="",
                raw_llm_response="",
                answer=REFUSAL_ANSWER,
                citations=[],
                grounded=False,
                latency=StageLatency(
                    retrieval_ms=retrieval_ms,
                    llm_ms=0.0,
                    total_ms=total.elapsed_ms(),
                ),
            )
            if p:
                with p.stage("Saving trace"):
                    trace.save()
            else:
                trace.save()
            return self._public_response(trace)

        context = build_context_block(chunks)
        user_prompt = (
            f"User role: {user_role} (context below is already filtered for this role)\n"
            f"Question: {question}\n\n"
            f"Context chunks:\n{context}\n\n"
            "Answer with inline [n] citations, or use the exact refusal phrase from your instructions."
        )

        t_llm = Timer()
        llm_label = f"Generating answer ({OPENROUTER_MODEL})"
        try:
            if p:
                with p.stage(llm_label):
                    raw = call_openrouter(user_prompt)
            else:
                raw = call_openrouter(user_prompt)
        except RuntimeError:
            if p:
                p.info("OPENROUTER_API_KEY missing — returning refusal", done=True)
            raw = REFUSAL_ANSWER
        llm_ms = t_llm.elapsed_ms()

        citations = [] if is_refusal(raw) else parse_citations(raw, chunks)
        grounded = not is_refusal(raw) and len(citations) > 0

        if not is_refusal(raw) and not citations:
            raw = REFUSAL_ANSWER
            grounded = False

        trace = AnswerTrace(
            trace_id=trace_id,
            question=question,
            user_role=user_role,
            access_filter=access_filter,
            retrieved_chunks=chunks,
            prompt=user_prompt,
            raw_llm_response=raw,
            answer=raw,
            citations=citations,
            grounded=grounded,
            latency=StageLatency(
                retrieval_ms=retrieval_ms,
                llm_ms=llm_ms,
                total_ms=total.elapsed_ms(),
            ),
        )
        if p:
            with p.stage("Saving trace"):
                trace.save()
        else:
            trace.save()
        return self._public_response(trace)

    @staticmethod
    def _public_response(trace: AnswerTrace) -> dict[str, Any]:
        return {
            "question": trace.question,
            "user_role": trace.user_role,
            "answer": trace.answer,
            "citations": trace.citations,
            "grounded": trace.grounded,
            "trace_id": trace.trace_id,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Ask a question with role-based RAG")
    parser.add_argument("question", type=str)
    parser.add_argument("--role", type=str, default="employee")
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="No progress on stderr (JSON only)",
    )
    args = parser.parse_args()
    progress = ProgressReporter(enabled=not args.quiet)
    if progress.enabled:
        progress.info(f'Question: "{args.question}"')
    engine = QAEngine(progress=progress)
    out = engine.answer(args.question, args.role)
    if progress.enabled:
        progress.info(f"Done — trace_id={out['trace_id']}", done=True)
        print(file=sys.stderr)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()