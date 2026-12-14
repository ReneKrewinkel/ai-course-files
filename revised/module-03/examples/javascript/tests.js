import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { percentile } from "./performance.js";
import { canTransition } from "./document-state.js";
import { hasPermission, allowedClass } from "./permissions.js";
import { selectScope, allowedHit } from "./active-scope.js";
import { validQuestion } from "./request-rules.js";
import { missingSections, traceability } from "./design-checks.js";
const docs = JSON.parse(readFileSync(new URL("../fixtures/documents.json", import.meta.url), "utf8"));
const scope = selectScope(docs, "employee");
const checks = [
 ["p95",()=>assert.equal(percentile([3,1,2],95),3)],
 ["p50",()=>assert.equal(percentile([4,1,3,2],50),2)],
 ["empty measurements",()=>assert.throws(()=>percentile([]))],
 ["negative measurement",()=>assert.throws(()=>percentile([-1]))],
 ["bad percentile",()=>assert.throws(()=>percentile([1],0))],
 ["valid transition",()=>assert.equal(canTransition("uploaded","indexing"),true)],
 ["skip indexing",()=>assert.equal(canTransition("uploaded","indexed"),false)],
 ["terminal state",()=>assert.equal(canTransition("deleted","indexing"),false)],
 ["unknown state",()=>assert.equal(canTransition("toString","indexed"),false)],
 ["retry delete",()=>assert.equal(canTransition("delete_failed","deleting"),true)],
 ["employee question",()=>assert.equal(hasPermission("employee","questions:create"),true)],
 ["employee delete denied",()=>assert.equal(hasPermission("employee","documents:delete"),false)],
 ["admin delete",()=>assert.equal(hasPermission("admin","documents:delete"),true)],
 ["unknown role",()=>assert.equal(hasPermission("toString","questions:create"),false)],
 ["unknown class",()=>assert.equal(allowedClass("admin","unknown"),false)],
 ["employee scope",()=>assert.deepEqual(scope.map(s=>s.documentId),["d1"])],
 ["admin scope",()=>assert.deepEqual(selectScope(docs,"admin").map(s=>s.documentId),["d1","d2"])],
 ["current hit",()=>assert.equal(allowedHit({documentId:"d1",version:2,generationId:"g2"},scope),true)],
 ["old hit",()=>assert.equal(allowedHit({documentId:"d1",version:1,generationId:"g1"},scope),false)],
 ["staged generation",()=>assert.equal(allowedHit({documentId:"d1",version:2,generationId:"g9"},scope),false)],
 ["valid question",()=>assert.equal(validQuestion({question:"AI?"}),true)],
 ["blank question",()=>assert.equal(validQuestion({question:"  "}),false)],
 ["wrong type",()=>assert.equal(validQuestion({question:1}),false)],
 ["extra property",()=>assert.equal(validQuestion({question:"AI?",role:"admin"}),false)],
 ["unicode limit",()=>assert.equal(validQuestion({question:"😀".repeat(1001)}),false)],
 ["heading present",()=>assert.deepEqual(missingSections("## Scope",["Scope"]),[])],
 ["heading in fence",()=>assert.deepEqual(missingSections("```md\n## Scope\n```",["Scope"]),["Scope"])],
 ["traceability missing",()=>assert.equal(traceability([{id:"R1"},{id:"R2"}],[{id:"T1",requirement:"R1"}]).coverage,50)],
 ["orphan test",()=>assert.deepEqual(traceability([{id:"R1"}],[{id:"T1",requirement:"R9"}]).orphan,["T1"])],
 ["duplicate requirement",()=>assert.equal(traceability([{id:"R1"},{id:"R1"}],[]).duplicateRequirements,1)]
];
for (const [name, run] of checks) test(name,run);
