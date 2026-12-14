import json
from pathlib import Path
import unittest
from lab import check_skill,check_graph,review_evidence,preview_search,chunk_text,check_embedding
root=Path(__file__).resolve().parents[2]
def read(p):return (root/p).read_text(encoding='utf-8')
def load(p):return json.loads(read(p))
schema=load('reference/skill-contract.schema.json');tools=load('baseline/module-06/reference/mcp-tools.json')
def chunk(*args):
    try:return chunk_text(*args)
    except ValueError as exc:return {'error':str(exc)}
handlers={'skill':lambda *a:check_skill(*a,schema),'graph':check_graph,'evidence':review_evidence,'tool':lambda *a:preview_search(*a,tools),'chunk':chunk,'embedding':check_embedding}
class LabTests(unittest.TestCase): pass

def make_case(c):
    def run(self):
        actual=handlers[c['op']](*c['args'])
        if c['contains']:
            for x in c['expected']:self.assertIn(x,actual)
        else:self.assertEqual(actual,c['expected'])
    return run
for i,c in enumerate(load('examples/fixtures/cases.json')):
    setattr(LabTests,f'test_{i:03d}_{c["op"]}',make_case(c))
def make_skill(rec):
    def run(self): self.assertEqual(check_skill(read(rec['path']),load(rec['contract']),rec['name'],schema),[])
    return run
for rec in load('reference/skill-library.json'):setattr(LabTests,'test_library_'+rec['id'],make_skill(rec))
if __name__=='__main__':unittest.main(verbosity=2)
