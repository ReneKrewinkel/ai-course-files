import { readFileSync } from "node:fs";
import { retrieve } from "./retrieval-service.js";

const cases = JSON.parse(readFileSync(new URL("../evaluation.json", import.meta.url), "utf8"))
    .filter(item => item.expectedSource);
const k = Number(process.argv[2] ?? 3);
const threshold = Number(process.argv[3] ?? 0.3);
try {
    let hits = 0;
    for (const item of cases) {
        const results = await retrieve(item.question, k, threshold);
        const found = results.some(result => result.source === item.expectedSource);
        hits += Number(found);
        console.log(item.id, found ? "PASS" : "FAIL", results.map(result => result.source).join(", "));
    }
    console.log(`Hit Rate@${k}: ${hits}/${cases.length} = ${(hits / cases.length * 100).toFixed(1)}%`);
} catch {
    console.error("Evaluatie mislukt; geen betrouwbare eindmeting.");
    process.exitCode = 1;
}
