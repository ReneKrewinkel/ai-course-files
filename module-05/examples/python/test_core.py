import json
import unittest
from pathlib import Path
from core import dispatch, DOCUMENTS, TOOLS

CASES=json.loads((Path(__file__).resolve().parent / "../fixtures/test-cases.json").read_text(encoding="utf-8"))

class ToolTests(unittest.TestCase):
    def test_A01_no_write_tools(self):
        self.assertEqual(len(TOOLS),6)

    def test_A02_unknown_hit(self):
        with self.assertRaisesRegex(ValueError,"INVALID_SEARCH_RESULT"):
            dispatch("search_knowledge",{"query":"x"},lambda q,l:[{"documentId":"99","source":"secret","text":"x","score":1}])

    def test_A03_altered_content(self):
        with self.assertRaisesRegex(ValueError,"INVALID_SEARCH_RESULT"):
            dispatch("search_knowledge",{"query":"x"},lambda q,l:[{"documentId":"02","source":"02-holidays.md","text":"secret","score":1}])

    def test_A04_limit(self):
        with self.assertRaisesRegex(ValueError,"INVALID_SEARCH_RESULT"):
            dispatch("search_knowledge",{"query":"x","limit":1},lambda q,l:[{},{}])

    def test_A05_failure(self):
        def fail(q,l):
            raise RuntimeError("NETWORK")
        with self.assertRaisesRegex(RuntimeError,"NETWORK"):
            dispatch("search_knowledge",{"query":"x"},fail)

    def test_A06_public_substring(self):
        result=dispatch("search_knowledge",{"query":"x"},lambda q,l:[{"documentId":"02","source":DOCUMENTS[1]["source"],"text":"28 vakantiedagen","score":0.9}])
        self.assertEqual(result["mode"],"rag-demo")
        self.assertEqual(len(result["hits"]),1)


def build_test(c):
    def run(self):
        if "error" in c:
            with self.assertRaisesRegex(ValueError,c["error"]):
                dispatch(c["tool"],c["args"])
        else:
            self.assertEqual(dispatch(c["tool"],c["args"]),c["expected"])
    return run

for c in CASES:
    setattr(ToolTests,"test_"+c["id"],build_test(c))

if __name__ == "__main__":
    unittest.main()
