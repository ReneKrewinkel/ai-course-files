import sys
from load_plan import load_plan
from plan_validator import validate_plan


def main():
    try:
        plan = load_plan()
        findings = validate_plan(plan)
        if findings:
            print("\n".join(findings), file=sys.stderr)
            return 1
        print(f"PLAN STRUCTURE OK: {len(plan['requirements'])} requirements, {len(plan['issues'])} issues, {len(plan['functions'])} functions")
        print("Coverage is planned; no product test or human approval is implied.")
        return 0
    except (OSError, ValueError, TypeError) as error:
        print(f"Plan could not be loaded: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
