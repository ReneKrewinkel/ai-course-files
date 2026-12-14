import json
from pathlib import Path
from jsonschema import Draft7Validator
from request_rules import valid_question
schema = json.loads((Path(__file__).resolve().parents[2] / "reference/contracts/question-request.schema.json").read_text())
validator = Draft7Validator(schema)
for data in [{"question":"Wat is een API?"},{"question":42},{"question":"   "},{"message":"AI?"},{"question":"AI?","role":"admin"}]:
    print(data, validator.is_valid(data) and valid_question(data))
