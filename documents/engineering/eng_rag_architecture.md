# Internal RAG Platform Notes

Architecture for enterprise document Q&A. Target GA after security review and eval gates in CI.

## Retrieval

Production uses **hybrid BM25 + vector** with reciprocal rank fusion. Default **K=5** chunks to the LLM. Role filters applied in the vector DB query and BM25 post-filter so restricted text never prompts the model.

Optional cross-encoder rerank evaluated in staging; **+4%** recall@5 in offline tests at **+120ms** p95 latency.

## Chunking

Prefer **structure-aware** chunks with heading paths in metadata. Avoid splitting tables across chunks. PDF ingestion uses layout-aware parsing where licenses allow.

Eval suite runs on each PR: retrieval recall, citation accuracy, permission leak tests must pass thresholds before merge.
