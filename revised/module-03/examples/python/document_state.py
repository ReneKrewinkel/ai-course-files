import json
from pathlib import Path
transitions = json.loads((Path(__file__).resolve().parent.parent / "fixtures/transitions.json").read_text())


def can_transition(current, next_status):
    return isinstance(current, str) and next_status in transitions.get(current, [])
