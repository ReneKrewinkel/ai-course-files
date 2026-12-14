import { readFileSync } from "node:fs";
import { percentile } from "./performance.js";
const values = JSON.parse(readFileSync(new URL("../fixtures/latency-ms.json", import.meta.url), "utf8"));
console.log(`Synthetic p95: ${percentile(values)} ms`);
const start = performance.now();
const result = Array.from({length: 10000}, (_, i) => i).reduce((a,b) => a+b, 0);
console.log(`Local calculation: ${result}; ${(performance.now()-start).toFixed(3)} ms`);
