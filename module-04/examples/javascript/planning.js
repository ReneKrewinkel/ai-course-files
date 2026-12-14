// Dependency scheduling for design data. No network or GitHub side effects.
export const topologicalWaves = issues => {
    const byId = new Map(issues.map(issue => [issue.id, issue]));
    if (byId.size !== issues.length) throw new Error("DUPLICATE_ISSUE");
    for (const issue of issues) {
        for (const dependency of issue.dependencies) {
            if (!byId.has(dependency)) throw new Error(`UNKNOWN_DEPENDENCY:${dependency}`);
        }
    }
    const done = new Set();
    const waves = [];
    while (done.size < issues.length) {
        const wave = issues.filter(issue => !done.has(issue.id) &&
            issue.dependencies.every(dependency => done.has(dependency)))
            .map(issue => issue.id).sort();
        if (wave.length === 0) throw new Error("DEPENDENCY_CYCLE");
        waves.push(wave);
        wave.forEach(id => done.add(id));
    }
    return waves;
};

// approved/completed are trusted simulation inputs, not inferred from model output.
export const readyCandidates = (issues, approved=[], completed=[]) => {
    topologicalWaves(issues);
    const byId = new Map(issues.map(issue => [issue.id, issue]));
    const approvedIds = new Set(approved);
    const doneIds = new Set(completed);
    for (const id of [...approvedIds, ...doneIds]) {
        if (!byId.has(id)) throw new Error(`UNKNOWN_ISSUE:${id}`);
    }
    for (const id of doneIds) {
        if (!approvedIds.has(id) || !byId.get(id).dependencies.every(d => doneIds.has(d))) {
            throw new Error(`UNVERIFIED_COMPLETION:${id}`);
        }
    }
    return issues.filter(issue => approvedIds.has(issue.id) && !doneIds.has(issue.id) &&
        issue.dependencies.every(dependency => doneIds.has(dependency)))
        .map(issue => issue.id).sort();
};
