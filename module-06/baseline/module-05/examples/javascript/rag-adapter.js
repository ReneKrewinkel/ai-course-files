import { documents } from "./core.js";
import { required } from "./module02/config.js";
import { retrieve } from "./module02/retrieval-service.js";
export const ragSearch = async (query,limit) => {
    if (required("QDRANT_COLLECTION") !== "mcp_public_demo" || !["http://127.0.0.1:6333","http://localhost:6333"].includes(required("QDRANT_URL"))) throw new Error("INVALID_DEMO_CONFIGURATION");
    const hits = await retrieve(query,limit,0.3);
    return hits.flatMap(h => {
        const d=documents.find(d=>d.source===h.source && typeof h.text==="string" && d.text.includes(h.text));
        return d ? [{documentId:d.id,source:d.source,text:h.text,score:h.score}] : [];
    });
};
