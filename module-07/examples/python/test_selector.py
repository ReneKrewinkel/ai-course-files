import json, unittest
from pathlib import Path
from selector import resolve_skills, select_skills
root=Path(__file__).resolve().parents[2]
c=json.loads((root/'reference/skills.json').read_text())
m=json.loads((root/'reference/skill-matrix.json').read_text())
sizes={s['id']:350 for s in c}
row=next(x for x in m if x['issueId']=='ISS-022')
class Tests(unittest.TestCase):
    def run_selection(self,r=row,l='javascript',b=16000,f=6000,s=sizes):
        return select_skills(c,r,l,b,f,s)
    def test_dependency_first(self): self.assertEqual(resolve_skills(c,['S14']),['S03','S04','S13','S14'])
    def test_deduplicate(self): self.assertEqual(resolve_skills(c,['S04','S04']),['S04'])
    def test_unknown(self):
        with self.assertRaisesRegex(ValueError,'UNKNOWN_SKILL'): resolve_skills(c,['X'])
    def test_cycle(self):
        with self.assertRaisesRegex(ValueError,'DEPENDENCY_CYCLE'): resolve_skills([dict(id='A',dependencies=['B']),dict(id='B',dependencies=['A'])],['A'])
    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,'DUPLICATE_SKILL'): resolve_skills([c[0],c[0]],[])
    def test_js(self):
        result=self.run_selection()['ordered']; self.assertIn('S05',result); self.assertNotIn('S06',result)
    def test_python(self): self.assertIn('S06',self.run_selection(l='python')['ordered'])
    def test_both(self): self.assertTrue({'S05','S06'}<=set(self.run_selection(l='both')['ordered']))
    def test_unresolved(self): self.assertIn('LANGUAGE_UNRESOLVED',self.run_selection(l='none')['reasons'])
    def test_invalid_language(self):
        with self.assertRaisesRegex(ValueError,'INVALID_LANGUAGE'): self.run_selection(l='rust')
    def test_unknown_issue(self):
        with self.assertRaisesRegex(ValueError,'UNKNOWN_ISSUE'): self.run_selection(r=None)
    def test_design(self): self.assertEqual(self.run_selection(r=m[0],l='none')['status'],'REVIEW_REQUIRED')
    def test_design_language(self):
        with self.assertRaisesRegex(ValueError,'DESIGN_LANGUAGE'): self.run_selection(r=m[0])
    def test_budget(self): self.assertIn('CONTEXT_BUDGET',self.run_selection(b=1)['reasons'])
    def test_exact_budget(self): self.assertNotIn('CONTEXT_BUDGET',self.run_selection(b=self.run_selection()['total'])['reasons'])
    def test_missing_estimate(self):
        with self.assertRaisesRegex(ValueError,'INVALID_BUDGET'): self.run_selection(s={})
    def test_negative_budget(self):
        with self.assertRaisesRegex(ValueError,'INVALID_BUDGET'): self.run_selection(b=-1)
    def test_open_questions(self): self.assertIn('OPEN_QUESTIONS',self.run_selection(r=m[1],l='none')['reasons'])
    def test_dependencies(self): self.assertIn('PREREQUISITES_UNVERIFIED',self.run_selection()['reasons'])
    def test_all_rows(self):
        for r in m: self.assertTrue(self.run_selection(r=r,l='none' if r['languageChoice']=='NOT_APPLICABLE' else 'javascript')['ordered'])
if __name__=='__main__': unittest.main()
