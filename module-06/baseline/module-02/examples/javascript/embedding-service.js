import OpenAI from "openai";
import { required, dimensions } from "./config.js";

export const createEmbedding = async (text) => {
    if (typeof text !== "string" || !text.trim()) {
        throw new Error("Tekst ontbreekt");
    }
    const size = dimensions();
    const client = new OpenAI({ apiKey: required("OPENAI_API_KEY"), timeout: 30000, maxRetries: 0 });
    const response = await client.embeddings.create({
        model: required("EMBEDDING_MODEL"),
        input: text,
        dimensions: size
    });
    const vector = response.data[0]?.embedding;
    if (!Array.isArray(vector) || vector.length !== size || !vector.every(Number.isFinite)) {
        throw new Error("Ongeldige embedding");
    }
    return vector;
};
