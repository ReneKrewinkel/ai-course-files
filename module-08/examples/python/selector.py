"""Read-only analysis. No task execution or status changes."""
def resolve_skills(catalog, requested):
    lookup = {s['id']: s for s in catalog}
    if len(lookup) != len(catalog):
        raise ValueError('DUPLICATE_SKILL')
    ordered, active, done = [], set(), set()
    def visit(sid):
        if sid in active:
            raise ValueError('DEPENDENCY_CYCLE')
        if sid in done:
            return
        if sid not in lookup:
            raise ValueError('UNKNOWN_SKILL')
        active.add(sid)
        for dep in lookup[sid]['dependencies']:
            visit(dep)
        active.remove(sid)
        done.add(sid)
        ordered.append(sid)
    for sid in requested:
        visit(sid)
    return ordered


def select_skills(catalog, row, language, budget, fixed, sizes):
    if row is None:
        raise ValueError('UNKNOWN_ISSUE')
    if language not in ('javascript', 'python', 'both', 'none'):
        raise ValueError('INVALID_LANGUAGE')
    if row['languageChoice'] == 'NOT_APPLICABLE' and language != 'none':
        raise ValueError('DESIGN_LANGUAGE')
    reasons = []
    if row['languageChoice'] != 'NOT_APPLICABLE' and language == 'none':
        reasons.append('LANGUAGE_UNRESOLVED')
    requested = list(row['skills'])
    if language in ('javascript', 'both'):
        requested.append('S05')
    if language in ('python', 'both'):
        requested.append('S06')
    ordered = resolve_skills(catalog, requested)
    values = [budget, fixed] + [sizes.get(s) for s in ordered]
    if any(type(v) is not int or not 0 <= v <= 9007199254740991 for v in values):
        raise ValueError('INVALID_BUDGET')
    total = sum(values[1:])
    if total > 9007199254740991:
        raise ValueError('INVALID_BUDGET')
    if total > budget:
        reasons.append('CONTEXT_BUDGET')
    if row['openQuestions']:
        reasons.append('OPEN_QUESTIONS')
    if row['dependencies']:
        reasons.append('PREREQUISITES_UNVERIFIED')
    return dict(issueId=row['issueId'], ordered=ordered, total=total,
                budget=budget, reasons=reasons,
                status='BLOCKED' if reasons else 'REVIEW_REQUIRED')
