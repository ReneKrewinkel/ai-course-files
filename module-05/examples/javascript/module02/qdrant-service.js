import { required, dimensions } from "./config.js";

const collectionPath = () => `/collections/${encodeURIComponent(required("QDRANT_COLLECTION"))}`;

const request = async (method, path, body) => {
    const base = required("QDRANT_URL").replace(/\/$/, "");
    const response = await fetch(base + path, {
        method,
        headers: { "Content-Type": "application/json" },
        body: body === undefined ? undefined : JSON.stringify(body),
        signal: AbortSignal.timeout(30000)
    });
    if (!response.ok) throw new Error(`Qdrant HTTP ${response.status}`);
    const data = await response.json();
    if (data.status !== "ok") throw new Error("Qdrant operation failed");
    return data.result;
};

export const createCollection = async () => {
    const data = await request("GET", "/collections");
    const size = dimensions();
    const name = required("QDRANT_COLLECTION");
    const path = collectionPath();
    if (!data.collections.some(collection => collection.name === name)) {
        await request("PUT", path, { vectors: { size, distance: "Cosine" } });
    } else {
        const info = await request("GET", path);
        const vectors = info.config.params.vectors;
        if (vectors.size !== size || vectors.distance !== "Cosine") {
            throw new Error("Collectionconfiguratie wijkt af");
        }
    }
};

export const upsertPoints = (points) => request(
    "PUT", collectionPath() + "/points?wait=true", { points }
);

export const deleteDocumentPoints = (source) => request(
    "POST", collectionPath() + "/points/delete?wait=true", {
        filter: { must: [{ key: "source", match: { value: source } }] }
    }
);

export const searchPoints = async (vector, limit = 3, threshold = 0.3) => {
    if (!Number.isInteger(limit) || limit < 1 || limit > 20 ||
        !Number.isFinite(threshold) || threshold < -1 || threshold > 1) {
        throw new Error("Ongeldige zoekparameters");
    }
    const result = await request("POST", collectionPath() + "/points/query", {
        query: vector,
        limit,
        score_threshold: threshold,
        with_payload: true,
        with_vector: false,
        filter: {
            must: [{ key: "embeddingModel", match: { value: required("EMBEDDING_MODEL") } }]
        }
    });
    return result.points;
};
