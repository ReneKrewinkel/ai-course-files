import json,sys
from pathlib import Path
from retrieval_service import retrieve
cases=[c for c in json.loads(Path('../evaluation.json').read_text()) if c['expectedSource']]
k=int(sys.argv[1]) if len(sys.argv)>1 else 3
threshold=float(sys.argv[2]) if len(sys.argv)>2 else 0.3
hits=0
for c in cases:
    found=any(r['source']==c['expectedSource'] for r in retrieve(c['question'],k,threshold))
    hits+=int(found)
    print(c['id'],'PASS' if found else 'FAIL')
print('Hit Rate:',hits/len(cases)*100,'%')
