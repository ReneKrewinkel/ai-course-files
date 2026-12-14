import json, sys
from pathlib import Path
from selector import select_skills
root = Path(__file__).resolve().parents[2]
def read(p):
    return json.loads((root / p).read_text(encoding='utf-8'))
catalog = read('reference/skills.json')
matrix = read('reference/skill-matrix.json')
sizes = {s['id']: 350 for s in catalog}
issue = sys.argv[1] if len(sys.argv)>1 else 'ISS-022'
language = sys.argv[2] if len(sys.argv)>2 else 'javascript'
row = next((m for m in matrix if m['issueId']==issue), None)
try:
    print(json.dumps(select_skills(catalog,row,language,16000,6000,sizes),indent=2))
except ValueError as e:
    print(str(e),file=sys.stderr)
    sys.exit(1)
