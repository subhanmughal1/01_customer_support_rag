"""
Customer Support RAG Agent
---------------------------
FastAPI service that answers customer questions by:
  1. Retrieving the most relevant FAQ entries with TF-IDF vector search.
  2. Passing that retrieved context + the user's question to Claude for a
     grounded, natural-language answer (falls back to raw retrieval if no
     ANTHROPIC_API_KEY is set, so the demo still works offline).

In production, `knowledge_base.py` would instead be populated by an n8n
pipeline that watches a Notion/Confluence/Google Doc source and re-indexes
this service via the /reindex endpoint whenever content changes — that's
what "ingested without redeploying the backend" means in practice.
"""

import os
from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel

from knowledge_base import KNOWLEDGE_BASE
from retriever import TfidfRetriever

app = FastAPI(title="Customer Support RAG Agent")

retriever = TfidfRetriever()


def _build_corpus(kb):
    return [
        {
            "id": item["id"],
            "text": f"{item['question']} {item['answer']}",
            "question": item["question"],
            "answer": item["answer"],
            "category": item["category"],
        }
        for item in kb
    ]


retriever.fit(_build_corpus(KNOWLEDGE_BASE))


class ChatRequest(BaseModel):
    message: str
    top_k: int = 3


class ChatResponse(BaseModel):
    answer: str
    sources: list
    used_llm: bool


class ReindexRequest(BaseModel):
    documents: list  # [{id, question, answer, category}, ...]


def call_claude(question: str, context_chunks) -> Optional[str]:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return None
    try:
        import anthropic

        client = anthropic.Anthropic(api_key=api_key)
        context_text = "\n\n".join(
            f"[{c.metadata.get('category', 'General')}] Q: {c.metadata.get('question')}\nA: {c.metadata.get('answer')}"
            for c in context_chunks
        )
        prompt = (
            "You are a helpful customer support agent. Answer the customer's "
            "question using ONLY the knowledge base context below. If the "
            "context doesn't cover it, say you'll escalate to a human agent.\n\n"
            f"Context:\n{context_text}\n\nCustomer question: {question}"
        )
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=400,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.content[0].text
    except Exception as e:  # pragma: no cover - defensive fallback
        return f"(LLM call failed, falling back to retrieval: {e})"


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    chunks = retriever.search(req.message, top_k=req.top_k)
    llm_answer = call_claude(req.message, chunks)

    if llm_answer:
        answer = llm_answer
        used_llm = True
    else:
        # Offline fallback: just surface the best matching FAQ directly.
        if chunks and chunks[0].score > 0.05:
            answer = chunks[0].metadata["answer"]
        else:
            answer = "I couldn't find anything relevant. Escalating this to a human agent."
        used_llm = False

    return ChatResponse(
        answer=answer,
        sources=[
            {
                "id": c.id,
                "question": c.metadata.get("question"),
                "category": c.metadata.get("category"),
                "relevance": round(c.score, 3),
            }
            for c in chunks
        ],
        used_llm=used_llm,
    )


@app.post("/reindex")
def reindex(req: ReindexRequest):
    """Called by an n8n workflow whenever the source knowledge base changes."""
    retriever.fit(_build_corpus(req.documents))
    return {"status": "reindexed", "documents": len(req.documents)}


@app.get("/health")
def health():
    return {"status": "ok", "documents_indexed": len(retriever.documents)}
