import json
from test_lab import handlers,load
print(json.dumps([{'name':c['name'],'result':handlers[c['op']](*c['args'])} for c in load('examples/fixtures/cases.json')],ensure_ascii=False))
