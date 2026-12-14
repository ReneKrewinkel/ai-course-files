from pathlib import Path
import json
import sys
from lab import check_skill
if len(sys.argv)!=2:
    print('Usage: python examples/python/validate_skill.py <local-skill-directory>',file=sys.stderr)
    sys.exit(2)
try:
    d=Path(sys.argv[1]).resolve();root=Path(__file__).resolve().parents[2]
    def load(p):return json.loads(p.read_text(encoding='utf-8'))
    errors=check_skill((d/'SKILL.md').read_text(encoding='utf-8'),load(d/'assets/contract.json'),d.name,load(root/'reference/skill-contract.schema.json'))
    print(json.dumps({'status':'BLOCKED' if errors else 'STRUCTURE_VALID','scope':'single-skill metadata, contract, rules and gates only','errors':errors},indent=2))
    sys.exit(1 if errors else 0)
except (OSError,ValueError,TypeError) as exc:
    print('READ_OR_PARSE:',str(exc),file=sys.stderr);sys.exit(1)
