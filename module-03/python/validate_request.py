import json
from pathlib import Path
from jsonschema import validate, ValidationError
schema=json.loads((Path(__file__).resolve().parent.parent/'reference/contracts/question-request.schema.json').read_text(encoding='utf-8'))
def validate_request(data):
    try:
        validate(instance=data,schema=schema)
        return bool(data['question'].strip())
    except ValidationError:
        return False
if __name__=='__main__':
    for data in [{'question':'Wat is een API?'},{'question':42},{'question':'   '},{'message':'AI?'},{'question':'AI?','role':'admin'}]:
        print(validate_request(data))
