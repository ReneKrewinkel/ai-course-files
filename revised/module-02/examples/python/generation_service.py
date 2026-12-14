import json
from openai import OpenAI
from config import BASE, required


def generate_answer(question, documents):
    instructions = (BASE / "instructions.md").read_text(encoding="utf-8")
    schema = json.loads((BASE / "schema.json").read_text(encoding="utf-8"))
    with OpenAI(api_key=required("OPENAI_API_KEY"), timeout=30.0, max_retries=0) as client:
        response = client.responses.create(
            model=required("OPENAI_MODEL"),
            instructions=instructions,
            input=json.dumps({"question": question, "documents": documents}, ensure_ascii=False),
            max_output_tokens=800,
            text={"format": {"type": "json_schema", "name": "rag_answer", "strict": True, "schema": schema}}
        )
    if response.status != "completed" or not response.output_text:
        raise ValueError("Geen bruikbaar antwoord")
    return {
        "result": json.loads(response.output_text),
        "tokens": response.usage.total_tokens if response.usage else None
    }
