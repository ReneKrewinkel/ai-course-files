import json
import sys
from pathlib import Path
from retrieval_service import retrieve

base = Path(__file__).resolve().parent
cases = [item for item in json.loads((base / "../evaluation.json").read_text(encoding="utf-8")) if item["expectedSource"]]
try:
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    threshold = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
    hits = 0
    for item in cases:
        results = retrieve(item["question"], k, threshold)
        found = any(result["source"] == item["expectedSource"] for result in results)
        hits += int(found)
        print(item["id"], "PASS" if found else "FAIL", ", ".join(result["source"] for result in results))
    print(f"Hit Rate@{k}: {hits}/{len(cases)} = {hits / len(cases) * 100:.1f}%")
except Exception:
    print("Evaluatie mislukt; geen betrouwbare eindmeting.", file=sys.stderr)
    sys.exit(1)
