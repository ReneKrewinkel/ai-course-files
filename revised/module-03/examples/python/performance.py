import math


def valid_number(value):
    return type(value) in (int, float) and math.isfinite(value)


def percentile(values, p=95):
    if (not isinstance(values, list) or not values
            or not all(valid_number(v) and v >= 0 for v in values)
            or not valid_number(p) or not 0 < p <= 100):
        raise ValueError("Invalid measurement data")
    ordered = sorted(values)
    rank = math.ceil(p / 100 * len(ordered))
    return ordered[rank - 1]
