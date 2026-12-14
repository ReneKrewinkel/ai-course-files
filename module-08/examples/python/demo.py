from pathlib import Path
import json
from lab import review_evidence,preview_search,chunk_text
from selector import select_skills
root=Path(__file__).resolve().parents[2]
def load(p): return json.loads((root/p).read_text(encoding='utf-8'))
f='examples/fixtures/'
catalog=load('baseline/module-07/reference/skills.json');matrix=load('baseline/module-07/reference/skill-matrix.json')
contract=load('skills/chunking-embeddings/assets/contract.json')
print(json.dumps({'mode':'SYNTHETIC_EXERCISE','selection':select_skills(catalog,next(m for m in matrix if m['issueId']=='ISS-022'),'python',16000,6000,{s['id']:350 for s in catalog}),'chunks':chunk_text('ABCDEFGHIJ',4,1),'evidencePreview':review_evidence(contract,load(f+'synthetic-report.json'),load(f+'exercise-scope.json')),'toolPreview':preview_search(load(f+'search-request.json'),load(f+'search-policy.json'),load('baseline/module-06/reference/mcp-tools.json'))},indent=2,ensure_ascii=False))
