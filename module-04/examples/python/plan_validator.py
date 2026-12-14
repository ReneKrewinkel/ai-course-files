"""Structural checks, not proof of architecture quality or human approval."""
from planning import topological_waves


def validate_plan(plan):
    errors = []
    fields = ("issues", "functions", "stories", "entities", "requirements", "tests", "components")
    if not isinstance(plan, dict) or any(not isinstance(plan.get(k), list) for k in fields):
        return ["INVALID_PLAN_STRUCTURE"]

    def index(items, label):
        result = {}
        for item in items:
            if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"].strip():
                errors.append(f"INVALID_ID:{label}")
                continue
            item_id = item["id"]
            if item_id in result:
                errors.append(f"DUPLICATE_ID:{label}:{item_id}")
            result[item_id] = item
        return result

    maps = {k: index(plan[k], k) for k in fields}

    def values(item, key):
        value = item.get(key)
        if not isinstance(value, list) or any(not isinstance(x, str) for x in value):
            errors.append(f"INVALID_LIST:{item['id']}:{key}")
            return []
        if len(set(value)) != len(value):
            errors.append(f"DUPLICATE_REF:{item['id']}:{key}")
        return value

    def ref(item_id, target, item, key):
        if not isinstance(item_id, str) or item_id not in target:
            errors.append(f"UNKNOWN_REF:{item['id']}:{key}:{item_id}")

    def nonblank(value):
        return isinstance(value, str) and bool(value.strip())

    def same_set(a, b):
        return len(a) == len(b) and set(a) == set(b)

    lanes = ("View", "Controller", "Business Logic", "Model")
    issue_lists = {}
    for f in maps["functions"].values():
        ref(f.get("entity"), maps["entities"], f, "entity")
        ref(f.get("component"), maps["components"], f, "component")
        if f.get("lane") not in lanes:
            errors.append(f"INVALID_LANE:{f['id']}")
        if not all(nonblank(f.get(k)) for k in ("input", "output", "constraints", "name")):
            errors.append(f"MISSING_FUNCTION_CONTRACT:{f['id']}")
        for target in values(f, "calls"):
            ref(target, maps["functions"], f, "calls")
            called = maps["functions"].get(target)
            if called and called.get("entity") != f.get("entity") and called.get("lane") == "Model":
                errors.append(f"CROSS_ENTITY_MODEL:{f['id']}:{target}")

    for i in maps["issues"].values():
        v = {k: values(i, k) for k in ("requirements", "components", "functions", "stories", "dependencies", "productTests", "acceptance", "openQuestions", "evidence")}
        issue_lists[i["id"]] = v
        if i.get("kind") not in ("design", "implementation", "verification"):
            errors.append(f"INVALID_KIND:{i['id']}")
        if (not all(nonblank(i.get(k)) for k in ("title", "deliverable", "checks", "outOfScope"))
                or len(v["acceptance"]) < 2 or not all(nonblank(x) for x in v["acceptance"])):
            errors.append(f"INCOMPLETE_ISSUE:{i['id']}")
        if not v["requirements"] or not v["components"]:
            errors.append(f"UNLINKED_ISSUE:{i['id']}")
        for key, target in (("requirements", "requirements"), ("components", "components"), ("functions", "functions"), ("stories", "stories"), ("dependencies", "issues"), ("productTests", "tests")):
            for item_id in v[key]:
                ref(item_id, maps[target], i, key)
        for fid in v["functions"]:
            f = maps["functions"].get(fid)
            if f and f.get("component") not in v["components"]:
                errors.append(f"COMPONENT_MISMATCH:{i['id']}:{fid}")
        expected = sorted({maps["requirements"][rid].get("test") for rid in v["requirements"] if rid in maps["requirements"] and isinstance(maps["requirements"][rid].get("test"), str)})
        if not same_set(v["productTests"], expected):
            errors.append(f"TEST_LINK_MISMATCH:{i['id']}")
        if i.get("status") not in ("PROPOSED", "READY", "IN_PROGRESS", "BLOCKED", "REVIEW", "DONE"):
            errors.append(f"INVALID_STATUS:{i['id']}")
        if i.get("status") == "DONE" and (i.get("approval") != "APPROVED" or not any(nonblank(e) for e in v["evidence"])):
            errors.append(f"DONE_WITHOUT_EVIDENCE:{i['id']}")

    try:
        topological_waves([{"id": i["id"], "dependencies": issue_lists[i["id"]]["dependencies"]} for i in maps["issues"].values()])
    except ValueError as error:
        errors.append(str(error))

    def linked(r, kind):
        return [i for i in maps["issues"].values() if i.get("kind") == kind and r["id"] in issue_lists[i["id"]]["requirements"]]

    for r in maps["requirements"].values():
        ref(r.get("component"), maps["components"], r, "component")
        ref(r.get("test"), maps["tests"], r, "test")
        test_id = r.get("test")
        tc = maps["tests"].get(test_id, {}) if isinstance(test_id, str) else {}
        if tc.get("requirement") != r["id"]:
            errors.append(f"BASELINE_TEST_MISMATCH:{r['id']}")
        if not any(r.get("component") in issue_lists[i["id"]]["components"] for i in linked(r, "implementation")):
            errors.append(f"IMPLEMENTATION_GAP:{r['id']}")
        if not linked(r, "verification"):
            errors.append(f"VERIFICATION_GAP:{r['id']}")
    for f in maps["functions"].values():
        if not any(i.get("kind") == "implementation" and f["id"] in issue_lists[i["id"]]["functions"] for i in maps["issues"].values()):
            errors.append(f"FUNCTION_GAP:{f['id']}")
    for s in maps["stories"].values():
        reqs, actual = values(s, "requirements"), values(s, "issues")
        for item_id in reqs:
            ref(item_id, maps["requirements"], s, "requirements")
        for item_id in actual:
            ref(item_id, maps["issues"], s, "issues")
        related = [i for i in maps["issues"].values() if s["id"] in issue_lists[i["id"]]["stories"]]
        if not same_set(actual, [i["id"] for i in related]):
            errors.append(f"STORY_LINK_MISMATCH:{s['id']}")
        covered = {rid for i in related for rid in issue_lists[i["id"]]["requirements"]}
        for rid in reqs:
            if rid not in covered:
                errors.append(f"STORY_REQUIREMENT_GAP:{s['id']}:{rid}")
    return sorted(errors)
