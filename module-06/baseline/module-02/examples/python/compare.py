from embedding_service import create_embedding
from similarity import cosine_similarity

texts = ["JavaScript is een programmeertaal.", "Python wordt gebruikt voor softwareontwikkeling.", "Een banaan is fruit.", "Een programma bestaat uit instructies."]
query = create_embedding("Software programmeren")
results = []
for text in texts:
    vector = create_embedding(text)
    results.append({"text": text, "score": cosine_similarity(query, vector)})
results.sort(key=lambda result: result["score"], reverse=True)
for result in results:
    print(f"{result['score']:.4f}", result["text"])
