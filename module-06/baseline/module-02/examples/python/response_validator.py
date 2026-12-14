def validate_response(result, sources):
    if not isinstance(result, dict) or set(result) != {"status", "answer", "sources"}:
        return False
    if not isinstance(result["answer"], str) or not result["answer"].strip():
        return False
    if not isinstance(result["sources"], list):
        return False
    if not all(isinstance(id, str) and any(source["reference"] == id for source in sources)
               for id in result["sources"]):
        return False
    if result["status"] == "answered":
        return bool(result["sources"])
    if result["status"] == "insufficient_context":
        return not result["sources"]
    return False
