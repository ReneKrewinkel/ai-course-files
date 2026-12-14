def build_context(results):
    return [{
        "reference": f"S{i + 1}",
        "source": r["source"],
        "chunk": r["chunk"],
        "text": r["text"]
    } for i, r in enumerate(results)]
