import os
import re
from pathlib import Path
from dotenv import load_dotenv

BASE = Path(__file__).resolve().parent
load_dotenv(BASE / ".env")


def required(name):
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"Missing configuration: {name}")
    return value


def dimensions():
    raw = required("EMBEDDING_DIMENSIONS")
    if not re.fullmatch(r"[0-9]+", raw) or int(raw) < 1 or int(raw) > 2**53 - 1:
        raise ValueError("Invalid embedding dimensions")
    return int(raw)
