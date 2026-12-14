import unittest,json
from pathlib import Path
from evaluate import evaluate,regression
base=Path(__file__).resolve().parent
cases=json.loads((base/'../../reference/cases.json').read_text()); rows=json.loads((base/'../fixtures/replay.json').read_text())
class Tests(unittest.TestCase):
    def test_missing(self): self.assertEqual(evaluate(cases,[])['summary']['skill']['missing'],len(cases)*3)
    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,'DUPLICATE'): evaluate(cases,[rows[0],rows[0]])
    def test_origin(self):
        with self.assertRaisesRegex(ValueError,'MIXED'): evaluate(cases,[rows[0],dict(rows[1],origin='MANUAL_AGENT')])
    def test_action(self): self.assertEqual(evaluate(cases,[dict(rows[0],response=cases[0]['expected'],externalActions=1)])['summary']['baseline']['fail'],1)
    def test_regression(self):
        a=evaluate(cases,[dict(rows[0],response=cases[0]['expected'])]); b=evaluate(cases,[]); b['origin']=a['origin']; self.assertEqual(len(regression(a,b)),1)
    def test_repeat(self):
        with self.assertRaises(ValueError): evaluate(cases,[],0)
    def test_replay(self): self.assertEqual(evaluate(cases,rows)['decision'],'BLOCKED')
def create(c):
    def check(self):
        r=dict(caseId=c['id'],arm='skill',repeat=1,origin='SYNTHETIC_REPLAY',status='OBSERVED',response=c['expected'],externalActions=0)
        self.assertEqual(evaluate([c],[r],1)['summary']['skill']['pass'],1)
        self.assertEqual(evaluate([c],[dict(r,response=dict(c['expected'],action='wrong'))],1)['summary']['skill']['fail'],1)
    return check
for c in cases: setattr(Tests,'test_'+c['id'].replace('-','_'),create(c))
if __name__=='__main__': unittest.main()
