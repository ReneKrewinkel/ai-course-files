import json
import sys
from pathlib import Path
from retrieval_service import retrieve
from generation_service import generate_answer
from answer_question import answer_question

base = Path(__file__).resolve().parent
cases = json.loads((base / "../evaluation.json").read_text(encoding="utf-8"))
try:
    for item in cases:
        output = answer_question(item["question"], retrieve, generate_answer)
        source_names = [next(s["source"] for s in output["sources"] if s["reference"] == id)
                        for id in output["result"]["sources"]]
        print(json.dumps({"id": item["id"], "expectedStatus": item["expectedStatus"],
                          "expectedAnswer": item.get("expectedAnswer"), "actual": output["result"],
                          "citedDocuments": source_names, "retrievedContext": output["sources"],
                          "tokens": output["tokens"]}, ensure_ascii=False))
except Exception:
    print("Evaluatie onvolledig; controleer de diensten.", file=sys.stderr)
    sys.exit(1)
