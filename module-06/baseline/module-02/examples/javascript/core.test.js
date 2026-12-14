import test from "node:test";
import assert from "node:assert/strict";
import { fileURLToPath } from "node:url";
import { chunkText } from "./chunker.js";
import { cosineSimilarity } from "./similarity.js";
import { readDocuments } from "./document-reader.js";
import { isValidQuestion } from "./question-validator.js";
import { buildContext } from "./context-builder.js";
import { validateResponse } from "./response-validator.js";
import { answerQuestion } from "./answer-question.js";

const retrieved = [{ source: "06-training.md", chunk: 1, text: "1500 euro" }];
const sources = buildContext(retrieved);
const valid = { status: "answered", answer: "1500 euro", sources: ["S1"] };
const fakeRetrieve = async () => retrieved;
const fakeGenerate = async () => ({ result: valid, tokens: 100 });

test("Overlap", () => assert.deepEqual(chunkText("ABCDEFGHIJ", 4, 1), ["ABCD", "DEFG", "GHIJ"]));
test("Lege tekst", () => assert.deepEqual(chunkText("   "), []));
test("Unicode codepoints", () => assert.deepEqual(chunkText("😀AB", 2, 0), ["😀A", "B"]));
test("Ongeldige overlap", () => assert.throws(() => chunkText("abc", 4, 4)));
test("Kort document", () => assert.deepEqual(chunkText("ABC", 5, 1), ["ABC"]));
test("Geen verlies van niet-witruimte", () => assert.deepEqual(chunkText("A     B", 2, 0), ["A ", "B"]));
test("Cosine gelijk", () => assert.ok(Math.abs(cosineSimilarity([3,4], [6,8]) - 1) < 1e-10));
test("Cosine loodrecht", () => assert.equal(cosineSimilarity([1,0], [0,1]), 0));
test("Cosine tegengesteld", () => assert.equal(cosineSimilarity([1,0], [-1,0]), -1));
test("Nulvector", () => assert.throws(() => cosineSimilarity([0,0], [1,0])));
test("Dimensies", () => assert.throws(() => cosineSimilarity([1], [1,0])));
test("Zes meegeleverde documenten", () => {
    const docs = readDocuments(fileURLToPath(new URL("../documents", import.meta.url)));
    // De docent kan documenten toevoegen; controleer de zes oorspronkelijke bronnen.
    for (const prefix of ["01-", "02-", "03-", "04-", "05-", "06-"]) {
        assert.ok(docs.some(doc => doc.source.startsWith(prefix) && doc.text.trim()));
    }
});
test("Geldige vraag", () => assert.equal(isValidQuestion("Wat is RAG?"), true));
test("Lege en te lange vraag", () => {
    assert.equal(isValidQuestion(" "), false);
    assert.equal(isValidQuestion("a".repeat(1001)), false);
    assert.equal(isValidQuestion(42), false);
});
test("Context krijgt bron-ID", () => assert.equal(sources[0].reference, "S1"));
test("Geldig antwoord", () => assert.equal(validateResponse(valid, sources), true));
test("Onbekende bron", () => assert.equal(validateResponse({ ...valid, sources: ["S9"] }, sources), false));
test("Ontbrekende bron", () => assert.equal(validateResponse({ ...valid, sources: [] }, sources), false));
test("Extra veld", () => assert.equal(validateResponse({ ...valid, action: "delete" }, sources), false));
test("Onvoldoende context", () => assert.equal(validateResponse({ status: "insufficient_context", answer: "Onbekend", sources: [] }, sources), true));
test("Onvoldoende context met bron", () => assert.equal(validateResponse({ ...valid, status: "insufficient_context" }, sources), false));
test("Offline keten met bron", async () => {
    const output = await answerQuestion("Budget?", fakeRetrieve, fakeGenerate);
    assert.deepEqual(output.result, valid);
    assert.equal(output.sources[0].source, "06-training.md");
});
test("Geen resultaten betekent geen generatie", async () => {
    const output = await answerQuestion("Onbekend?", async () => [], async () => { throw new Error("Mag niet worden aangeroepen"); });
    assert.equal(output.result.status, "insufficient_context");
});
test("Ongeldig antwoord stopt keten", async () => {
    await assert.rejects(() => answerQuestion("Budget?", fakeRetrieve,
        async () => ({ result: { ...valid, sources: ["S9"] }, tokens: 100 })));
});
test("Ongeldige vraag stopt voor retrieval", async () => {
    await assert.rejects(() => answerQuestion(" ", async () => assert.fail("retrieval aangeroepen"), fakeGenerate));
});
