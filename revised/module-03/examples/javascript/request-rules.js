export const validQuestion = data => data !== null && typeof data === "object" &&
    !Array.isArray(data) && Object.keys(data).length === 1 &&
    typeof data.question === "string" && data.question.trim().length > 0 &&
    Array.from(data.question).length <= 1000;
