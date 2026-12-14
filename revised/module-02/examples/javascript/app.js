import { createInterface } from "node:readline/promises";
import { retrieve } from "./retrieval-service.js";
import { generateAnswer } from "./generation-service.js";
import { answerQuestion } from "./answer-question.js";
import { isValidQuestion } from "./question-validator.js";

const terminal = createInterface({ input: process.stdin, output: process.stdout });
console.log("KNOWLEDGE ASSISTANT v0.2 — typ exit om af te sluiten");

try {
    while (true) {
        const question = (await terminal.question("> ")).trim();
        if (question.toLowerCase() === "exit") break;
        if (!isValidQuestion(question)) {
            console.log("Voer een geldige vraag in (maximaal 1000 tekens).");
            continue;
        }
        try {
            const { result, sources, tokens } = await answerQuestion(question, retrieve, generateAnswer);
            console.log("Status:", result.status);
            console.log(result.answer);
            for (const id of new Set(result.sources)) {
                const source = sources.find(item => item.reference === id);
                console.log("-", source.source, `(chunk ${source.chunk})`);
            }
            if (tokens !== null) console.log("Generation tokens:", tokens);
        } catch {
            console.error("Vraag kon niet worden verwerkt. Controleer invoer en services.");
        }
    }
} catch {
    // Bijvoorbeeld einde van de invoerstroom.
    console.log("Sessie afgesloten.");
} finally {
    terminal.close();
}
