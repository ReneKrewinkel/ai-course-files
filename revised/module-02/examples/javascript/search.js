import { retrieve } from "./retrieval-service.js";

try {
    const question = process.argv.slice(2).join(" ");
    const results = await retrieve(question);
    for (const r of results) {
        console.log(r.source, "chunk", r.chunk, "score", r.score.toFixed(4));
        console.log(r.text, "\n");
    }
    console.log("Resultaten:", results.length);
} catch {
    console.error("Zoeken mislukt.");
    process.exitCode = 1;
}
