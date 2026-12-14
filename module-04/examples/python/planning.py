"""Dependency scheduling for design data. No network or GitHub side effects."""


def topological_waves(issues):
    by_id = {issue["id"]: issue for issue in issues}
    if len(by_id) != len(issues):
        raise ValueError("DUPLICATE_ISSUE")
    for issue in issues:
        for dependency in issue["dependencies"]:
            if dependency not in by_id:
                raise ValueError(f"UNKNOWN_DEPENDENCY:{dependency}")
    done = set()
    waves = []
    while len(done) < len(issues):
        wave = sorted(issue["id"] for issue in issues
                      if issue["id"] not in done and set(issue["dependencies"]) <= done)
        if not wave:
            raise ValueError("DEPENDENCY_CYCLE")
        waves.append(wave)
        done.update(wave)
    return waves


def ready_candidates(issues, approved=(), completed=()):
    """Explicit, trusted approval/completion inputs for the teaching simulation."""
    topological_waves(issues)
    by_id = {issue["id"]: issue for issue in issues}
    approved_ids = set(approved)
    done_ids = set(completed)
    for issue_id in approved_ids | done_ids:
        if issue_id not in by_id:
            raise ValueError(f"UNKNOWN_ISSUE:{issue_id}")
    for issue_id in done_ids:
        if issue_id not in approved_ids or not set(by_id[issue_id]["dependencies"]) <= done_ids:
            raise ValueError(f"UNVERIFIED_COMPLETION:{issue_id}")
    return sorted(issue["id"] for issue in issues
                  if issue["id"] in approved_ids - done_ids
                  and set(issue["dependencies"]) <= done_ids)
