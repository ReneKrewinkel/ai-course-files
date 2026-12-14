export const cosineSimilarity = (a, b) => {
    if (!Array.isArray(a) || !Array.isArray(b) || !a.length || a.length !== b.length) {
        throw new Error("Ongeldige dimensies");
    }
    if (![...a, ...b].every(Number.isFinite)) {
        throw new Error("Ongeldige vectorwaarde");
    }
    let dot = 0;
    let aa = 0;
    let bb = 0;
    for (let i = 0; i < a.length; i++) {
        dot += a[i] * b[i];
        aa += a[i] ** 2;
        bb += b[i] ** 2;
    }
    if (!aa || !bb) throw new Error("Nulvector");
    return Math.max(-1, Math.min(1, dot / (Math.sqrt(aa) * Math.sqrt(bb))));
};
