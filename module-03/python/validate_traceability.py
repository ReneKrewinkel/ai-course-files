import json
import sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
requirements=json.loads((root/'requirements.json').read_text())
tests=json.loads((root/'test-cases.json').read_text())
covered={t['requirement'] for t in tests}
missing=[r for r in requirements if r['id'] not in covered]
print('Requirements:',len(requirements))
print('Met testscenario:',len(requirements)-len(missing))
print(f'Traceability coverage: {(len(requirements)-len(missing))/len(requirements)*100 if requirements else 0:.2f}%')
for r in missing: print('Ontbrekend testscenario:',r['id'])
if missing: sys.exit(1)
