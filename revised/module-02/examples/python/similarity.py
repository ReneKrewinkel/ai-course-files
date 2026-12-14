import math


def cosine_similarity(a, b):
    if not isinstance(a, list) or not isinstance(b, list) or not a or len(a) != len(b):
        raise ValueError("Ongeldige dimensies")
    if not all(type(v) in (float, int) and math.isfinite(v) for v in a + b):
        raise ValueError("Ongeldige vectorwaarde")
    dot = sum(x * y for x, y in zip(a, b))
    denominator = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    if not denominator:
        raise ValueError("Nulvector")
    return max(-1, min(1, dot / denominator))
