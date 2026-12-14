import { readFileSync } from "node:fs";
import { missingSections } from "./design-checks.js";
const required = JSON.parse(readFileSync(new URL("../hld-checklist.json", import.meta.url), "utf8")).requiredSections;
const document = readFileSync(process.argv[2] || new URL("../../reference/HLD.md", import.meta.url), "utf8");
const missing = missingSections(document, required);
console.log(missing.length ? `Missing: ${missing.join(", ")}` : "All required headings present.");
if (missing.length) process.exitCode = 1;
