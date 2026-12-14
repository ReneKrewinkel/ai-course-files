import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from jsonschema import Draft7Validator

load_dotenv()
root = Path(__file__).resolve().parents[2]
try:
    if not os.getenv("OPENAI_API_KEY") or not os.getenv("OPENAI_MODEL"):
        raise ValueError("Missing configuration")
    path = Path(sys.argv[1]) if len(sys.argv)>1 else root / "reference/HLD.md"
    schema = json.loads((root / "examples/review-schema.json").read_text())
    response = OpenAI(timeout=60.0, max_retries=0).responses.create(
        model=os.getenv("OPENAI_MODEL"),
        instructions=(root / "examples/review-instructions.md").read_text(encoding="utf-8"),
        input=json.dumps({"document":path.read_text(encoding="utf-8")}, ensure_ascii=False),
        text={"format":{"type":"json_schema","name":"hld_review","strict":True,"schema":schema}})
    if response.status != "completed" or not response.output_text:
        raise ValueError("Invalid response")
    result = json.loads(response.output_text)
    Draft7Validator(schema).validate(result)
    with Path("HLD-REVIEW.json").open("x", encoding="utf-8") as f:
        json.dump(result,f,ensure_ascii=False,indent=2)
    print("Review proposal saved. Human approval required.")
except Exception:
    print("Review not saved. Check configuration, API, input and existing output file.")
    sys.exit(1)
