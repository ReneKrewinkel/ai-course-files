import { allowedClass } from "./permissions.js";
export const selectScope = (documents, verifiedRole) => {
    return documents.filter(d =>
        d.deleted === false && d.externalApproved === true &&
        allowedClass(verifiedRole, d.accessClass) &&
        typeof d.activeGenerationId === "string" && d.activeGenerationId.length > 0 &&
        Number.isInteger(d.activeVersion) && d.activeVersion > 0
    ).map(d => ({ documentId: d.id, version: d.activeVersion,
                 generationId: d.activeGenerationId }));
};
export const allowedHit = (hit, scope) => scope.some(s =>
    s.documentId === hit.documentId && s.version === hit.version &&
    s.generationId === hit.generationId);
