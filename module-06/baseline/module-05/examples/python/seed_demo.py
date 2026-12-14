import uuid
import requests
from core import DOCUMENTS
from module02.config import required
from module02.embedding_service import create_embedding
from module02.qdrant_service import upsert_points


def main():
    base=required("QDRANT_URL")
    if base not in ("http://127.0.0.1:6333","http://localhost:6333") or required("QDRANT_COLLECTION")!="mcp_public_demo" or required("EMBEDDING_DIMENSIONS")!="1536":
        raise ValueError("INVALID_DEMO_CONFIGURATION")
    check=requests.get(base+"/collections/mcp_public_demo/exists",timeout=30)
    if not check.ok or check.json().get("result",{}).get("exists") is not False:
        raise ValueError("DEMO_COLLECTION_NOT_EMPTY_OR_UNAVAILABLE")
    points=[{"id":str(uuid.uuid4()),"vector":create_embedding(d["text"]),"payload":{"source":d["source"],"chunk":0,"text":d["text"],"embeddingModel":required("EMBEDDING_MODEL")}} for d in DOCUMENTS]
    response=requests.put(base+"/collections/mcp_public_demo",json={"vectors":{"size":1536,"distance":"Cosine"}},timeout=30)
    if not response.ok or response.json().get("status")!="ok":
        raise ValueError("COLLECTION_CREATE_FAILED: use a fresh isolated demo instance; never overwrite existing data")
    upsert_points(points)
    print("Seeded six public fictional documents.")

if __name__ == "__main__":
    main()
