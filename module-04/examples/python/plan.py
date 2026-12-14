import sys
from load_plan import load_plan
from planning import topological_waves, ready_candidates
from plan_validator import validate_plan

plan = load_plan()
findings = validate_plan(plan)
if findings:
    print("\n".join(findings), file=sys.stderr)
    sys.exit(1)
for index, wave in enumerate(topological_waves(plan["issues"]), 1):
    print(f"Wave {index}: {', '.join(wave)}")
print("Ready in original proposal:", ready_candidates(plan["issues"]))
print("Simulation if ISS-001 is authorized to review:", ready_candidates(plan["issues"], ["ISS-001"]))
