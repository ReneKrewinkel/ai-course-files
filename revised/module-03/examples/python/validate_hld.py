import json
import sys
from pathlib import Path
from design_checks import missing_sections
root = Path(__file__).resolve().parents[2]
required = json.loads((root / "examples/hld-checklist.json").read_text())["requiredSections"]
document = Path(sys.argv[1]) if len(sys.argv)>1 else root / "reference/HLD.md"
missing = missing_sections(document.read_text(encoding="utf-8"), required)
print("Missing: " + ", ".join(missing) if missing else "All required headings present.")
sys.exit(1 if missing else 0)
