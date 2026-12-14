import json
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]


def _read(name):
    return json.loads((_ROOT / name).read_text(encoding="utf-8"))


def load_plan():
    return {
        "issues": _read("reference/backlog.json"),
        "functions": _read("reference/functions.json"),
        "stories": _read("reference/stories.json"),
        "entities": _read("reference/entities.json"),
        "requirements": _read("baseline/reference/requirements.json"),
        "tests": _read("baseline/reference/test-cases.json"),
        "components": _read("reference/components.json")
    }
