from core import DOCUMENTS
from module02.config import required
from module02.retrieval_service import retrieve


def rag_search(query, limit):
    if required("QDRANT_COLLECTION") != "mcp_public_demo" or required("QDRANT_URL") not in ("http://127.0.0.1:6333", "http://localhost:6333"):
        raise ValueError("INVALID_DEMO_CONFIGURATION")
    hits = retrieve(query, limit, 0.3)
    result = []
    for h in hits:
        d = next((d for d in DOCUMENTS if d["source"] == h["source"] and isinstance(h["text"],str) and h["text"] in d["text"]),None)
        if d:
            result.append({"documentId":d["id"],"source":d["source"],"text":h["text"],"score":h["score"]})
    return result
