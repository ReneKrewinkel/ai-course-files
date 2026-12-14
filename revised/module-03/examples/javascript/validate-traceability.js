import { readFileSync } from "node:fs";
import { traceability } from "./design-checks.js";
const baseline = process.argv.includes("--baseline");
const read = p => JSON.parse(readFileSync(new URL(p, import.meta.url), "utf8"));
const requirements = read(baseline ? "../../reference/requirements.json" : "../fixtures/trace-requirements.json");
const tests = read(baseline ? "../../reference/test-cases.json" : "../fixtures/trace-tests.json");
const report = traceability(requirements, tests);
console.log(JSON.stringify(report, null, 2));
if (!requirements.length || report.missing.length || report.orphan.length || report.duplicateRequirements || report.duplicateTests) process.exitCode = 1;
