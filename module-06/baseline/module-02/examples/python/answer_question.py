from question_validator import is_valid_question
from context_builder import build_context
from response_validator import validate_response


def answer_question(question, retrieve, generate_answer):
    if not is_valid_question(question):
        raise ValueError("Ongeldige vraag")
    sources = build_context(retrieve(question))
    if not sources:
        return {"result": {"status": "insufficient_context", "answer": "Onvoldoende informatie.", "sources": []},
                "sources": sources, "tokens": None}
    generation = generate_answer(question, sources)
    result = generation["result"]
    if not validate_response(result, sources):
        raise ValueError("Ongeldig antwoord")
    return {"result": result, "sources": sources, "tokens": generation["tokens"]}
