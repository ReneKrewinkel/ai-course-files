import json
import re
import sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
checklist=json.loads((root/'hld-checklist.json').read_text())
doc=Path(sys.argv[1]) if len(sys.argv)>1 else root/'reference/HLD.md'
headings=set()
inside=False
for line in doc.read_text(encoding='utf-8').splitlines():
    if re.match(r'^\s*```',line):
        inside=not inside
        continue
    if inside: continue
    match=re.match(r'^##\s+(.+?)\s*$',line)
    if match: headings.add(match.group(1))
missing=[s for s in checklist['requiredSections'] if s not in headings]
if missing:
    print('HLD onvolledig:',missing)
    sys.exit(1)
print('Alle verplichte HLD-secties zijn aanwezig.')
