import sys
import uuid
from config import BASE, required
from document_reader import read_documents
from chunker import chunk_text
from embedding_service import create_embedding
from qdrant_service import create_collection, upsert_points, delete_document_points


def main():
    documents = read_documents(BASE / "../documents")
    if not documents:
        raise ValueError("Geen documenten")
    create_collection()
    total = 0
    for doc in documents:
        chunks = chunk_text(doc["text"], 500, 100)
        points = []
        for i, chunk in enumerate(chunks):
            vector = create_embedding(chunk)
            points.append({
                "id": str(uuid.uuid4()),
                "vector": vector,
                "payload": {
                    "source": doc["source"],
                    "chunk": i + 1,
                    "text": chunk,
                    "embeddingModel": required("EMBEDDING_MODEL")
                }
            })
        # Eerst alle embeddings maken; pas daarna de vorige points verwijderen.
        delete_document_points(doc["source"])
        if points:
            upsert_points(points)
        total += len(points)
        print(doc["source"], len(points), "chunks")
    print("Documenten:", len(documents), "Chunks:", total)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        print("Indexering mislukt. Controleer configuratie en beschikbaarheid.", file=sys.stderr)
        sys.exit(1)
