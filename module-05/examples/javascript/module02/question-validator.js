export const isValidQuestion = (question) => (
    typeof question === "string" && question.trim().length > 0 && Array.from(question).length <= 1000
);
