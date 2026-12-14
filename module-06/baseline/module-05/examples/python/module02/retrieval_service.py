from .embedding_service import create_embedding
from .qdrant_service import search_points
from .question_validator import is_valid_question


def retrieve(question, limit=3, threshold=0.3):
    if not is_valid_question(question):
        raise ValueError("Ongeldige vraag")
    vector = create_embedding(question)
    points = search_points(vector, limit, threshold)
    return [{
        "id": point["id"],
        "score": point["score"],
        "source": point["payload"]["source"],
        "chunk": point["payload"]["chunk"],
        "text": point["payload"]["text"]
    } for point in points]
