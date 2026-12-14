import json
import unittest
from pathlib import Path
from performance import percentile
from document_state import can_transition
from permissions import has_permission, allowed_class
from active_scope import select_scope, allowed_hit
from request_rules import valid_question
from design_checks import missing_sections, traceability

docs = json.loads((Path(__file__).resolve().parent.parent / "fixtures/documents.json").read_text())
scope = select_scope(docs,"employee")

class DesignTests(unittest.TestCase):
    def test_p95(self): self.assertEqual(percentile([3,1,2],95),3)
    def test_p50(self): self.assertEqual(percentile([4,1,3,2],50),2)
    def test_empty(self): self.assertRaises(ValueError,percentile,[])
    def test_negative(self): self.assertRaises(ValueError,percentile,[-1])
    def test_percentile_range(self): self.assertRaises(ValueError,percentile,[1],0)
    def test_transition(self): self.assertTrue(can_transition("uploaded","indexing"))
    def test_skip(self): self.assertFalse(can_transition("uploaded","indexed"))
    def test_terminal(self): self.assertFalse(can_transition("deleted","indexing"))
    def test_unknown_state(self): self.assertFalse(can_transition("toString","indexed"))
    def test_delete_retry(self): self.assertTrue(can_transition("delete_failed","deleting"))
    def test_question_permission(self): self.assertTrue(has_permission("employee","questions:create"))
    def test_employee_delete(self): self.assertFalse(has_permission("employee","documents:delete"))
    def test_admin_delete(self): self.assertTrue(has_permission("admin","documents:delete"))
    def test_unknown_role(self): self.assertFalse(has_permission("toString","questions:create"))
    def test_unknown_class(self): self.assertFalse(allowed_class("admin","unknown"))
    def test_employee_scope(self): self.assertEqual([s["documentId"] for s in scope],["d1"])
    def test_admin_scope(self): self.assertEqual([s["documentId"] for s in select_scope(docs,"admin")],["d1","d2"])
    def test_current_hit(self): self.assertTrue(allowed_hit(dict(documentId="d1",version=2,generationId="g2"),scope))
    def test_old_hit(self): self.assertFalse(allowed_hit(dict(documentId="d1",version=1,generationId="g1"),scope))
    def test_staged_hit(self): self.assertFalse(allowed_hit(dict(documentId="d1",version=2,generationId="g9"),scope))
    def test_question(self): self.assertTrue(valid_question(dict(question="AI?")))
    def test_blank(self): self.assertFalse(valid_question(dict(question="  ")))
    def test_wrong_type(self): self.assertFalse(valid_question(dict(question=1)))
    def test_extra(self): self.assertFalse(valid_question(dict(question="AI?",role="admin")))
    def test_unicode(self): self.assertFalse(valid_question(dict(question="😀"*1001)))
    def test_heading(self): self.assertEqual(missing_sections("## Scope",["Scope"]),[])
    def test_fence(self): self.assertEqual(missing_sections("```md\n## Scope\n```",["Scope"]),["Scope"])
    def test_coverage(self): self.assertEqual(traceability([dict(id="R1"),dict(id="R2")],[dict(id="T1",requirement="R1")])["coverage"],50)
    def test_orphan(self): self.assertEqual(traceability([dict(id="R1")],[dict(id="T1",requirement="R9")])["orphan"],["T1"])
    def test_duplicate(self): self.assertEqual(traceability([dict(id="R1"),dict(id="R1")],[]).get("duplicateRequirements"),1)

if __name__ == "__main__": unittest.main()
