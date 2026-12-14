def is_valid_question(question):
    return isinstance(question, str) and bool(question.strip()) and len(question) <= 1000
