import math
from openai import OpenAI
from .config import required, dimensions


def create_embedding(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Tekst ontbreekt")
    size = dimensions()
    with OpenAI(api_key=required("OPENAI_API_KEY"), timeout=30.0, max_retries=0) as client:
        response = client.embeddings.create(
            model=required("EMBEDDING_MODEL"),
            input=text,
            dimensions=size
        )
    vector = response.data[0].embedding
    if len(vector) != size or not all(math.isfinite(v) for v in vector):
        raise ValueError("Ongeldige embedding")
    return vector
