import json,sys
from pathlib import Path
from evaluate import evaluate
base=Path(__file__).resolve().parent
cases=json.loads((base/'../../reference/cases.json').read_text())
rows=json.loads(Path(sys.argv[1]).read_text() if len(sys.argv)>1 else (base/'../fixtures/replay.json').read_text())
print(json.dumps(evaluate(cases,rows),indent=2,ensure_ascii=False))
