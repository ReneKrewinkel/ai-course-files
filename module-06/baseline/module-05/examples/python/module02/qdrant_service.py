import math
import requests
from urllib.parse import quote
from .config import required, dimensions


def collection_path():
    return "/collections/" + quote(required("QDRANT_COLLECTION"), safe="")


def request(method, path, body=None):
    base = required("QDRANT_URL").rstrip("/")
    response = requests.request(method, base + path, json=body, timeout=30)
    response.raise_for_status()
    data = response.json()
    if data["status"] != "ok":
        raise ValueError("Qdrant operation failed")
    return data["result"]


def create_collection():
    data = request("GET", "/collections")
    size = dimensions()
    name = required("QDRANT_COLLECTION")
    path = collection_path()
    if not any(collection["name"] == name for collection in data["collections"]):
        request("PUT", path, {"vectors": {"size": size, "distance": "Cosine"}})
    else:
        vectors = request("GET", path)["config"]["params"]["vectors"]
        if vectors["size"] != size or vectors["distance"] != "Cosine":
            raise ValueError("Collectionconfiguratie wijkt af")


def upsert_points(points):
    return request("PUT", collection_path() + "/points?wait=true", {"points": points})


def delete_document_points(source):
    return request("POST", collection_path() + "/points/delete?wait=true", {
        "filter": {"must": [{"key": "source", "match": {"value": source}}]}
    })


def search_points(vector, limit=3, threshold=0.3):
    if (type(limit) is not int or not 1 <= limit <= 20 or
            type(threshold) not in (int, float) or not math.isfinite(threshold)
            or not -1 <= threshold <= 1):
        raise ValueError("Ongeldige zoekparameters")
    result = request("POST", collection_path() + "/points/query", {
        "query": vector,
        "limit": limit,
        "score_threshold": threshold,
        "with_payload": True,
        "with_vector": False,
        "filter": {"must": [{"key": "embeddingModel", "match": {"value": required("EMBEDDING_MODEL")}}]}
    })
    return result["points"]
