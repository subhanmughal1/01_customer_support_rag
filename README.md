# Customer Support RAG Agent

Automated query-resolution agent that combines an LLM with vector search over
a curated FAQ knowledge base, cutting manual ticket handling for repetitive
questions.

## How it works
1. `knowledge_base.py` holds the FAQ content (in production this is synced
   from Notion/Confluence via an n8n pipeline hitting `/reindex`).
2. `retriever.py` builds a TF-IDF vector index over the FAQs and returns the
   top-k most relevant entries for any question — no external embedding
   service or GPU required.
3. `app.py` exposes a FastAPI `/chat` endpoint. It retrieves the relevant
   context, then asks Claude to write a grounded answer. If no
   `ANTHROPIC_API_KEY` is set, it falls back to returning the best-matching
   FAQ answer directly, so the demo works fully offline too.

## Run it
```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...   # optional — enables LLM-generated answers
uvicorn app:app --reload --port 8001
```

## Try it
```bash
curl -X POST http://127.0.0.1:8001/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "how do I upgrade my plan?"}'
```

## Re-indexing (simulating the n8n pipeline)
```bash
curl -X POST http://127.0.0.1:8001/reindex \
  -H "Content-Type: application/json" \
  -d '{"documents": [{"id": "kb-011", "question": "...", "answer": "...", "category": "Billing"}]}'
```

## Possible extensions I added ideas for
- Swap `TfidfRetriever` for a real vector DB (Pinecone, Qdrant, pgvector) for
  true semantic (not just keyword) matching.
- Add a confidence threshold that automatically escalates low-relevance
  questions to a human agent queue instead of guessing.
- Log every query + retrieved sources for analytics on knowledge base gaps
  (which questions keep coming up with no good match).
