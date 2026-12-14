import { createEmbedding } from "./embedding-service.js";
import { cosineSimilarity } from "./similarity.js";

const texts = ["JavaScript is een programmeertaal.", "Python wordt gebruikt voor softwareontwikkeling.", "Een banaan is fruit.", "Een programma bestaat uit instructies."];
const query = await createEmbedding("Software programmeren");
const results = [];
for (const text of texts) {
    const vector = await createEmbedding(text);
    results.push({ text, score: cosineSimilarity(query, vector) });
}
results.sort((a, b) => b.score - a.score);
for (const result of results) console.log(result.score.toFixed(4), result.text);
