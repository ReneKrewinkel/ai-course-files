import unittest
from load_plan import load_plan
from planning import topological_waves, ready_candidates
from plan_validator import validate_plan

SIMPLE = [{"id":"A","dependencies":[]},{"id":"B","dependencies":["A"]},
          {"id":"C","dependencies":["A"]},{"id":"D","dependencies":["B","C"]}]


class PlanningTest(unittest.TestCase):
    def test_P01_waves(self):
        self.assertEqual(topological_waves(SIMPLE), [["A"],["B","C"],["D"]])

    def test_P02_unknown_dependency(self):
        with self.assertRaisesRegex(ValueError, "UNKNOWN_DEPENDENCY"):
            topological_waves([{"id":"A","dependencies":["B"]}])

    def test_P03_cycle(self):
        with self.assertRaisesRegex(ValueError, "DEPENDENCY_CYCLE"):
            topological_waves([{"id":"A","dependencies":["B"]},{"id":"B","dependencies":["A"]}])

    def test_P04_self_cycle(self):
        with self.assertRaisesRegex(ValueError, "DEPENDENCY_CYCLE"):
            topological_waves([{"id":"A","dependencies":["A"]}])

    def test_P05_duplicate(self):
        with self.assertRaisesRegex(ValueError, "DUPLICATE_ISSUE"):
            topological_waves([{"id":"A","dependencies":[]},{"id":"A","dependencies":[]}])

    def test_P06_no_approval(self):
        self.assertEqual(ready_candidates(SIMPLE), [])

    def test_P07_approved_root(self):
        self.assertEqual(ready_candidates(SIMPLE, ["A","B","C"]), ["A"])

    def test_P08_dependencies_complete(self):
        self.assertEqual(ready_candidates(SIMPLE, ["A","B","C","D"], ["A"]), ["B","C"])

    def test_P09_fake_completion(self):
        with self.assertRaisesRegex(ValueError, "UNVERIFIED_COMPLETION"):
            ready_candidates(SIMPLE, ["A","B"], ["B"])

    def test_P10_unknown_issue(self):
        with self.assertRaisesRegex(ValueError, "UNKNOWN_ISSUE"):
            ready_candidates(SIMPLE, ["unknown"])

    def test_V01_baseline(self):
        self.assertEqual(validate_plan(load_plan()), [])

    def check_mutation(self, mutator, prefix):
        p = load_plan()
        mutator(p)
        self.assertTrue(any(e.startswith(prefix) for e in validate_plan(p)), prefix)

    def test_V02_duplicate(self):
        self.check_mutation(lambda p: p["issues"].append(p["issues"][0]), "DUPLICATE_ID:issues:")

    def test_V03_unknown_requirement(self):
        self.check_mutation(lambda p: p["issues"][0]["requirements"].append("FR-999"), "UNKNOWN_REF:")

    def test_V04_unknown_component(self):
        self.check_mutation(lambda p: p["issues"][0]["components"].append("CMP-999"), "UNKNOWN_REF:")

    def test_V05_unknown_dependency(self):
        self.check_mutation(lambda p: p["issues"][0]["dependencies"].append("ISS-999"), "UNKNOWN_DEPENDENCY:")

    def test_V06_cycle(self):
        self.check_mutation(lambda p: p["issues"][0]["dependencies"].append("ISS-002"), "DEPENDENCY_CYCLE")

    def test_V07_criteria(self):
        self.check_mutation(lambda p: p["issues"][0].update(acceptance=[]), "INCOMPLETE_ISSUE:")

    def test_V08_test_links(self):
        self.check_mutation(lambda p: p["issues"][0].update(productTests=[]), "TEST_LINK_MISMATCH:")

    def test_V09_verification_gap(self):
        self.check_mutation(lambda p: p.update(issues=[i for i in p["issues"] if i["kind"] != "verification"]), "VERIFICATION_GAP:")

    def test_V10_implementation_gap(self):
        self.check_mutation(lambda p: p.update(issues=[i for i in p["issues"] if i["kind"] != "implementation"]), "IMPLEMENTATION_GAP:")

    def test_V11_function_gap(self):
        def mutate(p):
            for i in p["issues"]:
                i["functions"] = [f for f in i["functions"] if f != "FN-CHK-01"]
        self.check_mutation(mutate, "FUNCTION_GAP:")

    def test_V12_cross_model(self):
        self.check_mutation(lambda p: next(f for f in p["functions"] if f["id"] == "FN-QST-05")["calls"].append("FN-DOC-10"), "CROSS_ENTITY_MODEL:")

    def test_V13_lane(self):
        self.check_mutation(lambda p: p["functions"][0].update(lane="If/Else"), "INVALID_LANE:")

    def test_V14_fake_done(self):
        self.check_mutation(lambda p: p["issues"][0].update(status="DONE"), "DONE_WITHOUT_EVIDENCE:")

    def test_V15_story_links(self):
        self.check_mutation(lambda p: p["stories"][0].update(issues=[]), "STORY_LINK_MISMATCH:")

    def test_V16_unknown_function(self):
        self.check_mutation(lambda p: p["issues"][0]["functions"].append("FN-XYZ-00"), "UNKNOWN_REF:")

    def test_V17_duplicate_refs(self):
        self.check_mutation(lambda p: p["issues"][0]["requirements"].append(p["issues"][0]["requirements"][0]), "DUPLICATE_REF:")

    def test_V18_component_mismatch(self):
        self.check_mutation(lambda p: next(i for i in p["issues"] if i["id"] == "ISS-022").update(components=["CMP-001"]), "COMPONENT_MISMATCH:")

    def test_V19_baseline_test_mismatch(self):
        self.check_mutation(lambda p: p["tests"][0].update(requirement="FR-999"), "BASELINE_TEST_MISMATCH:")

    def test_V20_invalid_structure(self):
        self.assertEqual(validate_plan({}), ["INVALID_PLAN_STRUCTURE"])
