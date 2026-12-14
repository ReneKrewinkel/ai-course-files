export const validateResponse = (result, sources) => {
    if (!result || typeof result !== "object" || Array.isArray(result)) return false;
    const keys = ["status", "answer", "sources"];
    if (Object.keys(result).length !== keys.length || !keys.every(key => Object.hasOwn(result, key))) return false;
    if (typeof result.answer !== "string" || !result.answer.trim()) return false;
    if (!Array.isArray(result.sources)) return false;
    if (!result.sources.every(id => typeof id === "string" && sources.some(source => source.reference === id))) return false;
    if (result.status === "answered") return result.sources.length > 0;
    if (result.status === "insufficient_context") return result.sources.length === 0;
    return false;
};
