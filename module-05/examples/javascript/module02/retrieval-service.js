import { createEmbedding } from "./embedding-service.js";
import { searchPoints } from "./qdrant-service.js";
import { isValidQuestion } from "./question-validator.js";

export const retrieve = async (question, limit = 3, threshold = 0.3) => {
    if (!isValidQuestion(question)) throw new Error("Ongeldige vraag");
    const vector = await createEmbedding(question);
    const points = await searchPoints(vector, limit, threshold);
    return points.map(point => ({
        id: point.id,
        score: point.score,
        source: point.payload.source,
        chunk: point.payload.chunk,
        text: point.payload.text
    }));
};
