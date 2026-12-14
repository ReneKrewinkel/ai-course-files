import unittest
from pathlib import Path
from chunker import chunk_text
from similarity import cosine_similarity
from document_reader import read_documents
from question_validator import is_valid_question
from context_builder import build_context
from response_validator import validate_response
from answer_question import answer_question

retrieved = [{"source": "06-training.md", "chunk": 1, "text": "1500 euro"}]
sources = build_context(retrieved)
valid = {"status": "answered", "answer": "1500 euro", "sources": ["S1"]}


def fake_retrieve(question):
    return retrieved


def fake_generate(question, context):
    return {"result": valid, "tokens": 100}


class CoreTests(unittest.TestCase):
    def test_overlap(self):
        self.assertEqual(chunk_text("ABCDEFGHIJ", 4, 1), ["ABCD", "DEFG", "GHIJ"])

    def test_empty_text(self):
        self.assertEqual(chunk_text("   "), [])

    def test_unicode(self):
        self.assertEqual(chunk_text("😀AB", 2, 0), ["😀A", "B"])

    def test_invalid_overlap(self):
        with self.assertRaises(ValueError):
            chunk_text("abc", 4, 4)

    def test_short_document(self):
        self.assertEqual(chunk_text("ABC", 5, 1), ["ABC"])

    def test_whitespace_chunks(self):
        self.assertEqual(chunk_text("A     B", 2, 0), ["A ", "B"])

    def test_cosine_equal(self):
        self.assertAlmostEqual(cosine_similarity([3,4], [6,8]), 1)

    def test_cosine_perpendicular(self):
        self.assertEqual(cosine_similarity([1,0], [0,1]), 0)

    def test_cosine_opposite(self):
        self.assertEqual(cosine_similarity([1,0], [-1,0]), -1)

    def test_zero_vector(self):
        with self.assertRaises(ValueError):
            cosine_similarity([0,0], [1,0])

    def test_dimensions(self):
        with self.assertRaises(ValueError):
            cosine_similarity([1], [1,0])

    def test_documents(self):
        docs = read_documents(Path(__file__).resolve().parent / "../documents")
        for prefix in ["01-", "02-", "03-", "04-", "05-", "06-"]:
            self.assertTrue(any(doc["source"].startswith(prefix) and doc["text"].strip() for doc in docs))

    def test_valid_question(self):
        self.assertTrue(is_valid_question("Wat is RAG?"))

    def test_invalid_question(self):
        self.assertFalse(is_valid_question(" "))
        self.assertFalse(is_valid_question("a" * 1001))
        self.assertFalse(is_valid_question(42))

    def test_context_reference(self):
        self.assertEqual(sources[0]["reference"], "S1")

    def test_valid_response(self):
        self.assertTrue(validate_response(valid, sources))

    def test_unknown_reference(self):
        self.assertFalse(validate_response({**valid, "sources": ["S9"]}, sources))

    def test_missing_reference(self):
        self.assertFalse(validate_response({**valid, "sources": []}, sources))

    def test_extra_field(self):
        self.assertFalse(validate_response({**valid, "action": "delete"}, sources))

    def test_insufficient_context(self):
        self.assertTrue(validate_response({"status": "insufficient_context", "answer": "Onbekend", "sources": []}, sources))

    def test_insufficient_with_source(self):
        self.assertFalse(validate_response({**valid, "status": "insufficient_context"}, sources))

    def test_offline_chain(self):
        output = answer_question("Budget?", fake_retrieve, fake_generate)
        self.assertEqual(output["result"], valid)
        self.assertEqual(output["sources"][0]["source"], "06-training.md")

    def test_skip_generation(self):
        def forbidden(*args):
            self.fail("Generatie aangeroepen")
        output = answer_question("Onbekend?", lambda q: [], forbidden)
        self.assertEqual(output["result"]["status"], "insufficient_context")

    def test_invalid_answer(self):
        with self.assertRaises(ValueError):
            answer_question("Budget?", fake_retrieve,
                            lambda q, c: {"result": {**valid, "sources": ["S9"]}, "tokens": 100})

    def test_stop_before_retrieval(self):
        def forbidden(*args):
            self.fail("Retrieval aangeroepen")
        with self.assertRaises(ValueError):
            answer_question(" ", forbidden, fake_generate)


if __name__ == "__main__":
    unittest.main(verbosity=2)
