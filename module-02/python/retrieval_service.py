from embedding_service import create_embedding
from qdrant_service import search_points

def retrieve(question,limit=3,threshold=0.3):
    return [dict(id=p['id'],score=p['score'],source=p['payload']['source'],chunk=p['payload']['chunk'],text=p['payload']['text']) for p in search_points(create_embedding(question),limit,threshold)]
