export const missingSections = (document, required) => {
    const headings = new Set();
    let fence = null;
    for (const line of document.split(/\r?\n/)) {
        const mark = line.match(/^\s*(`{3,}|~{3,})(.*)$/);
        if (mark && !fence) { fence = mark[1]; continue; }
        if (mark && fence && mark[1][0] === fence[0] && mark[1].length >= fence.length && !mark[2].trim()) {
            fence = null; continue;
        }
        if (fence) continue;
        const h = line.match(/^##\s+(.+?)\s*$/);
        if (h) headings.add(h[1]);
    }
    return required.filter(s => !headings.has(s));
};
export const traceability = (requirements, tests) => {
    const ids = new Set(requirements.map(r => r.id));
    const covered = new Set(tests.filter(t => ids.has(t.requirement)).map(t => t.requirement));
    return { missing: [...ids].filter(id => !covered.has(id)),
        orphan: tests.filter(t => !ids.has(t.requirement)).map(t => t.id),
        duplicateRequirements: requirements.length - ids.size,
        duplicateTests: tests.length - new Set(tests.map(t => t.id)).size,
        coverage: ids.size ? 100 * covered.size / ids.size : 0 };
};
