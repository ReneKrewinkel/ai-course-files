import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { validateQuestion, chunkText, canActivateGeneration } from "./design-functions.js";
const read = name => JSON.parse(readFileSync(new URL(`../fixtures/${name}`, import.meta.url), "utf8"));
const cases = read("design-cases.json");
for (const c of cases.question) test(c.id, () => assert.deepEqual(validateQuestion(c.body),c.expected));
for (const c of cases.chunk) test(c.id, () => {
    if (c.error) assert.throws(()=>chunkText(c.text,c.size,c.overlap),{message:c.error});
    else assert.deepEqual(chunkText(c.text,c.size,c.overlap),c.expected);
});
for (const c of cases.activation) test(c.id, () => {
    const a=read("activation.json");
    for (const [k,v] of Object.entries(c.patch)) Object.assign(a[k],v);
    const before=JSON.stringify(a);
    assert.equal(canActivateGeneration(a.document,a.job,a.generation,a.worker),c.expected);
    assert.equal(JSON.stringify(a),before); // Pure function: no writes.
});
