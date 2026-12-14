import json
import unittest
from pathlib import Path
from design_functions import validate_question, chunk_text, can_activate_generation


def read(name):
    return json.loads((Path(__file__).resolve().parents[1] / "fixtures" / name).read_text(encoding="utf-8"))


class DesignFunctionsTest(unittest.TestCase):
    pass


def question_case(case):
    def run(self):
        self.assertEqual(validate_question(case["body"]), case["expected"])
    return run


def chunk_case(case):
    def run(self):
        args = (case["text"], case["size"], case["overlap"])
        if case["error"]:
            with self.assertRaisesRegex((TypeError, ValueError), case["error"]):
                chunk_text(*args)
        else:
            self.assertEqual(chunk_text(*args), case["expected"])
    return run


def activation_case(case):
    def run(self):
        a = read("activation.json")
        for k, v in case["patch"].items():
            a[k].update(v)
        before = json.dumps(a)
        self.assertEqual(can_activate_generation(a["document"], a["job"], a["generation"], a["worker"]), case["expected"])
        self.assertEqual(json.dumps(a), before)
    return run


# Generate one independent test per shared fixture, keeping both languages in sync.
for group, factory in (("question", question_case), ("chunk", chunk_case), ("activation", activation_case)):
    for case in read("design-cases.json")[group]:
        setattr(DesignFunctionsTest, "test_" + case["id"].replace("-", "_"), factory(case))
