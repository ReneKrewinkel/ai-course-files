import re


def missing_sections(document, required):
    headings = set()
    fence = None
    for line in document.splitlines():
        mark = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if mark and fence is None:
            fence = mark[1]
            continue
        if mark and fence and mark[1][0] == fence[0] and len(mark[1]) >= len(fence) and not mark[2].strip():
            fence = None
            continue
        if fence:
            continue
        h = re.match(r"^##\s+(.+?)\s*$", line)
        if h:
            headings.add(h[1])
    return [s for s in required if s not in headings]


def traceability(requirements, tests):
    ids = {r["id"] for r in requirements}
    covered = {t["requirement"] for t in tests if t["requirement"] in ids}
    return dict(missing=sorted(ids - covered),
                orphan=[t["id"] for t in tests if t["requirement"] not in ids],
                duplicateRequirements=len(requirements)-len(ids),
                duplicateTests=len(tests)-len({t["id"] for t in tests}),
                coverage=100*len(covered)/len(ids) if ids else 0)
