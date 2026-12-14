export const chunkText = (text, size = 500, overlap = 100) => {
    if (typeof text !== "string") throw new TypeError("Tekst vereist");
    if (!Number.isInteger(size) || !Number.isInteger(overlap) ||
        size <= 0 || overlap < 0 || overlap >= size) {
        throw new Error("Ongeldige chunkconfiguratie");
    }
    if (!text.trim()) return [];
    const chars = Array.from(text);
    const chunks = [];
    for (let start = 0; start < chars.length; start += size - overlap) {
        const end = Math.min(start + size, chars.length);
        const chunk = chars.slice(start, end).join("");
        if (chunk.trim()) chunks.push(chunk);
        if (end === chars.length) break;
    }
    return chunks;
};
