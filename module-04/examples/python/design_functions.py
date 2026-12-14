"""Pure design examples, not the Knowledge Assistant v1.0 implementation."""

# Contract proposal: Unicode White_Space, matching the JavaScript example.
_WHITE_SPACE = frozenset(chr(n) for n in (
    *range(0x0009, 0x000E), 0x0020, 0x0085, 0x00A0, 0x1680,
    *range(0x2000, 0x200B), 0x2028, 0x2029, 0x202F, 0x205F, 0x3000
))
_MAX_SAFE_INTEGER = 2**53 - 1


def _is_text(value):
    return isinstance(value, str) and not any(0xD800 <= ord(c) <= 0xDFFF for c in value)


def _is_blank(value):
    return all(c in _WHITE_SPACE for c in value)


def _is_int(value, minimum=0):
    return type(value) is int and minimum <= value <= _MAX_SAFE_INTEGER


def _is_id(value):
    return isinstance(value, str) and bool(value)


def validate_question(body):
    """FN-QST-03: return a value or error; controller maps to HTTP."""
    if not isinstance(body, dict) or set(body) != {"question"}:
        return {"ok": False, "code": "INVALID_QUESTION"}
    question = body["question"]
    if not _is_text(question) or _is_blank(question) or len(question) > 1000:
        return {"ok": False, "code": "INVALID_QUESTION"}
    return {"ok": True, "question": question}


def chunk_text(text, size=500, overlap=100):
    """FN-CHK-01: preserve nonblank fragments and Unicode codepoints."""
    if not _is_text(text):
        raise TypeError("INVALID_TEXT")
    if not _is_int(size, 1) or not _is_int(overlap) or overlap >= size:
        raise ValueError("INVALID_CHUNK_CONFIG")
    if _is_blank(text):
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        fragment = text[start:end]
        if not _is_blank(fragment):
            chunks.append(fragment)
        if end == len(text):
            return chunks
        start = end - overlap
    return chunks


def can_activate_generation(document, job, generation, worker):
    """FN-GEN-03: eligibility only. It never writes metadata or grants authority."""
    if not all(isinstance(v, dict) for v in (document, job, generation, worker)):
        return False
    ids = [document.get("documentId"), job.get("documentId"), generation.get("documentId"),
           job.get("generationId"), generation.get("generationId"), job.get("claimToken"),
           worker.get("claimToken"), job.get("jobId"), worker.get("jobId"),
           generation.get("profileId"), worker.get("profileId")]
    if not all(_is_id(v) for v in ids):
        return False
    return (
        document.get("tombstone") is False
        and _is_int(document.get("revision"))
        and _is_int(job.get("expectedRevision"))
        and document["revision"] == job["expectedRevision"]
        and document["documentId"] == job["documentId"] == generation["documentId"]
        and job["generationId"] == generation["generationId"]
        and _is_int(job.get("targetVersion"), 1)
        and _is_int(generation.get("version"), 1)
        and job["targetVersion"] == generation["version"]
        and job.get("type") in ("add", "update", "reindex")
        and job.get("status") == "running"
        and job["jobId"] == worker["jobId"]
        and job["claimToken"] == worker["claimToken"]
        and _is_int(worker.get("nowMs")) and _is_int(job.get("leaseExpiresAtMs"))
        and job["leaseExpiresAtMs"] > worker["nowMs"]
        and generation.get("status") == "verified"
        and generation["profileId"] == worker["profileId"]
        and _is_int(generation.get("expectedChunkCount"), 1)
        and _is_int(generation.get("verifiedChunkCount"), 1)
        and generation["expectedChunkCount"] == generation["verifiedChunkCount"]
    )
