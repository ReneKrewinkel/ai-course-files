// Pure design examples, not the Knowledge Assistant v1.0 implementation.
// Contract proposal: Unicode White_Space; reject isolated surrogate codepoints.
const __isText = value => typeof value === "string" &&
    !Array.from(value).some(c => {
        const n = c.codePointAt(0);
        return n >= 0xD800 && n <= 0xDFFF;
    });
const __isBlank = value => /^\p{White_Space}*$/u.test(value);
const __isObject = value => value !== null && typeof value === "object" && !Array.isArray(value);
const __isPositiveInt = value => Number.isSafeInteger(value) && value > 0;
const __isNonnegativeInt = value => Number.isSafeInteger(value) && value >= 0;
const __isId = value => typeof value === "string" && value.length > 0;

// FN-QST-03. Input: parsed JSON. HTTP mapping belongs to the controller.
export const validateQuestion = body => {
    if (!__isObject(body) || Object.keys(body).length !== 1 ||
        !Object.hasOwn(body, "question")) {
        return {ok:false, code:"INVALID_QUESTION"};
    }
    const question = body.question;
    if (!__isText(question) || __isBlank(question) || Array.from(question).length > 1000) {
        return {ok:false, code:"INVALID_QUESTION"};
    }
    return {ok:true, question};
};

// FN-CHK-01. Retains module 02's choice to omit all-whitespace chunks.
export const chunkText = (text, size=500, overlap=100) => {
    if (!__isText(text)) throw new TypeError("INVALID_TEXT");
    if (!__isPositiveInt(size) || !__isNonnegativeInt(overlap) || overlap >= size) {
        throw new RangeError("INVALID_CHUNK_CONFIG");
    }
    if (__isBlank(text)) return [];
    const points = Array.from(text);
    const chunks = [];
    let start = 0;
    while (start < points.length) {
        const end = Math.min(start + size, points.length);
        const fragment = points.slice(start, end).join("");
        if (!__isBlank(fragment)) chunks.push(fragment);
        if (end === points.length) return chunks;
        start = end - overlap;
    }
    return chunks;
};

// FN-GEN-03: a pure eligibility predicate, NOT the database commit.
// The real commit must re-read and check predicates in the same transaction,
// enforce an authoritative clock/lease, and validate actual generation integrity.
export const canActivateGeneration = (document, job, generation, worker) => {
    if (![document,job,generation,worker].every(__isObject)) return false;
    const ids = [document.documentId, job.documentId, generation.documentId,
        job.generationId, generation.generationId, job.claimToken, worker.claimToken,
        job.jobId, worker.jobId, generation.profileId, worker.profileId];
    if (!ids.every(__isId)) return false;
    return document.tombstone === false &&
        __isNonnegativeInt(document.revision) &&
        __isNonnegativeInt(job.expectedRevision) &&
        document.revision === job.expectedRevision &&
        document.documentId === job.documentId &&
        document.documentId === generation.documentId &&
        job.generationId === generation.generationId &&
        __isPositiveInt(job.targetVersion) &&
        __isPositiveInt(generation.version) && job.targetVersion === generation.version &&
        ["add","update","reindex"].includes(job.type) &&
        job.status === "running" &&
        job.jobId === worker.jobId &&
        job.claimToken === worker.claimToken &&
        __isNonnegativeInt(worker.nowMs) && __isNonnegativeInt(job.leaseExpiresAtMs) &&
        job.leaseExpiresAtMs > worker.nowMs &&
        generation.status === "verified" &&
        generation.profileId === worker.profileId &&
        __isPositiveInt(generation.expectedChunkCount) &&
        __isPositiveInt(generation.verifiedChunkCount) &&
        generation.expectedChunkCount === generation.verifiedChunkCount;
};
