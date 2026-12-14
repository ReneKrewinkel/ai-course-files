import OpenAI from "openai";
import { readFileSync } from "node:fs";
import { required } from "./config.js";

export const generateAnswer = async (question, documents) => {
    const instructions = readFileSync(new URL("./instructions.md", import.meta.url), "utf8");
    const schema = JSON.parse(readFileSync(new URL("./schema.json", import.meta.url), "utf8"));
    const client = new OpenAI({ apiKey: required("OPENAI_API_KEY"), timeout: 30000, maxRetries: 0 });
    const response = await client.responses.create({
        model: required("OPENAI_MODEL"),
        instructions,
        input: JSON.stringify({ question, documents }),
        max_output_tokens: 800,
        text: {
            format: { type: "json_schema", name: "rag_answer", strict: true, schema }
        }
    });
    if (response.status !== "completed" || !response.output_text) {
        throw new Error("Geen bruikbaar antwoord");
    }
    return { result: JSON.parse(response.output_text), tokens: response.usage?.total_tokens ?? null };
};
