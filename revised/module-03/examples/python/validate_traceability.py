import json
import sys
from pathlib import Path
from design_checks import traceability
root = Path(__file__).resolve().parents[2]
baseline = "--baseline" in sys.argv
read = lambda p: json.loads((root / p).read_text())
requirements = read("reference/requirements.json" if baseline else "examples/fixtures/trace-requirements.json")
tests = read("reference/test-cases.json" if baseline else "examples/fixtures/trace-tests.json")
report = traceability(requirements, tests)
print(json.dumps(report, indent=2))
sys.exit(1 if not requirements or any(report[k] for k in ("missing", "orphan", "duplicateRequirements", "duplicateTests")) else 0)
