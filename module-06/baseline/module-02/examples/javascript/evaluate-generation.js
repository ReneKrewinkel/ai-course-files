import { readFileSync } from "node:fs";
import { retrieve } from "./retrieval-service.js";
import { generateAnswer } from "./generation-service.js";
import { answerQuestion } from "./answer-question.js";
const cases = JSON.parse(readFileSync(new URL("../evaluation.json", import.meta.url), "utf8"));
try {
    for (const item of cases) {
        const output = await answerQuestion(item.question, retrieve, generateAnswer);
        const sourceNames = output.result.sources.map(id => output.sources.find(source => source.reference === id).source);
        console.log(JSON.stringify({ id: item.id, expectedStatus: item.expectedStatus,
            expectedAnswer: item.expectedAnswer ?? null, actual: output.result,
            citedDocuments: sourceNames, retrievedContext: output.sources, tokens: output.tokens }));
    }
} catch {
    console.error("Evaluatie onvolledig; controleer de diensten.");
    process.exitCode = 1;
}
