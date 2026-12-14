def chunk_text(text, size=500, overlap=100):
    if not isinstance(text, str):
        raise TypeError("Tekst vereist")
    if (type(size) is not int or type(overlap) is not int
            or size <= 0 or overlap < 0 or overlap >= size):
        raise ValueError("Ongeldige chunkconfiguratie")
    if not text.strip():
        return []
    chunks = []
    for start in range(0, len(text), size - overlap):
        end = min(start + size, len(text))
        chunk = text[start:end]
        if chunk.strip():
            chunks.append(chunk)
        if end == len(text):
            break
    return chunks
