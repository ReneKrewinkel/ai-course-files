export const buildContext = (results) => results.map((r, i) => ({
    reference: `S${i + 1}`,
    source: r.source,
    chunk: r.chunk,
    text: r.text
}));
