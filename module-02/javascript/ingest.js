import 'dotenv/config';
import {randomUUID} from 'node:crypto';
import {readDocuments} from './document-reader.js';
import {chunkText} from './chunker.js';
import {createEmbedding} from './embedding-service.js';
import {createCollection,upsertPoints,deleteDocumentPoints} from './qdrant-service.js';
try {
    await createCollection();
    for (const doc of readDocuments('../documents')) {
        const chunks = chunkText(doc.text);
        const points = [];
        for (let i=0;i<chunks.length;i++) {
            points.push({id:randomUUID(),vector:await createEmbedding(chunks[i]),payload:{source:doc.source,chunk:i+1,text:chunks[i],embeddingModel:process.env.EMBEDDING_MODEL}});
        }
        await deleteDocumentPoints(doc.source);
        if (points.length) await upsertPoints(points);
        console.log(doc.source,points.length,'chunks');
    }
} catch(error) {console.error('Indexering mislukt:',error.message);process.exitCode=1;}
