def valid_question(data):
    return (isinstance(data, dict) and set(data) == {"question"}
            and isinstance(data["question"], str)
            and bool(data["question"].strip()) and len(data["question"]) <= 1000)
