import { randomUUID } from "node:crypto";
import { fileURLToPath } from "node:url";
import { required } from "./config.js";
import { readDocuments } from "./document-reader.js";
import { chunkText } from "./chunker.js";
import { createEmbedding } from "./embedding-service.js";
import { createCollection, upsertPoints, deleteDocumentPoints } from "./qdrant-service.js";

const main = async () => {
    const documents = readDocuments(fileURLToPath(new URL("../documents", import.meta.url)));
    if (!documents.length) throw new Error("Geen documenten");
    await createCollection();
    let total = 0;
    for (const doc of documents) {
        const chunks = chunkText(doc.text, 500, 100);
        const points = [];
        for (let i = 0; i < chunks.length; i++) {
            const vector = await createEmbedding(chunks[i]);
            points.push({
                id: randomUUID(),
                vector,
                payload: {
                    source: doc.source,
                    chunk: i + 1,
                    text: chunks[i],
                    embeddingModel: required("EMBEDDING_MODEL")
                }
            });
        }
        // Eerst alle embeddings maken; pas daarna de vorige points verwijderen.
        await deleteDocumentPoints(doc.source);
        if (points.length) await upsertPoints(points);
        total += points.length;
        console.log(doc.source, points.length, "chunks");
    }
    console.log("Documenten:", documents.length, "Chunks:", total);
};

main().catch(() => {
    console.error("Indexering mislukt. Controleer configuratie en beschikbaarheid.");
    process.exitCode = 1;
});
