import { readFileSync } from "node:fs";
const load = path => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
export const documents = load("../fixtures/documents.json");
export const tools = load("../../reference/contracts/tools.json");
const fail = () => { throw new Error("INVALID_ARGUMENTS"); };
const isObject = v => v !== null && typeof v === "object" && !Array.isArray(v);
const known = id => typeof id === "string" && documents.some(d => d.id === id);
const words = s => new Set(s.toLowerCase().match(/[\p{L}\p{N}]+/gu) ?? []);
const textOK = (s,max) => typeof s === "string" && s.trim().length > 0 && [...s].length <= max;
const get = id => { if (!known(id)) fail(); return documents.find(d => d.id === id); };
const listOK = a => Array.isArray(a) && a.length <= 6 && a.every(known) && new Set(a).size === a.length;
export const fixtureSearch = (query, limit) => {
    const terms = words(query);
    return documents.map(d => {
        const tokens = words(d.text);
        const score = [...terms].filter(t => tokens.has(t)).length;
        return { documentId:d.id, source:d.source, text:d.text, score };
    }).filter(d => d.score > 0).sort((a,b) => b.score-a.score || a.documentId.localeCompare(b.documentId)).slice(0,limit);
};
export const dispatch = async (name, args, search = fixtureSearch) => {
    const tool = tools.find(t => t.name === name);
    if (!tool || !isObject(args)) fail();
    const schema = tool.inputSchema;
    if (Object.keys(args).some(k => !Object.hasOwn(schema.properties,k)) || schema.required.some(k => !Object.hasOwn(args,k))) fail();
    switch (name) {
        case "search_knowledge": {
            const limit = args.limit === undefined ? 3 : args.limit;
            if (!textOK(args.query,1000) || !Number.isInteger(limit) || limit < 1 || limit > 6) fail();
            const hits = await search(args.query,limit);
            if (!Array.isArray(hits) || hits.length > limit || hits.some(h => !isObject(h) || !known(h.documentId) || h.source !== get(h.documentId).source || !textOK(h.text,3000) || !get(h.documentId).text.includes(h.text) || !Number.isFinite(h.score))) throw new Error("INVALID_SEARCH_RESULT");
            return { hits: hits.map(({documentId,source,text,score})=>({documentId,source,text,score})), mode: search === fixtureSearch ? "fixture" : "rag-demo" };
        }
        case "get_document": { const {id,source,text} = get(args.documentId); return {documentId:id,source,text}; }
        case "get_document_sources": { const d = get(args.documentId); return {documentId:d.id,sources:[d.source]}; }
        case "get_index_status": return {documentId:args.documentId,status:get(args.documentId).status,mode:"fixture"};
        case "validate_response": {
            if (!textOK(args.answer,3000) || !listOK(args.sources) || !listOK(args.allowedSources)) fail();
            return {valid:args.sources.length>0 && args.sources.every(s=>args.allowedSources.includes(s)), scope:"source-membership-only"};
        }
        case "get_collection_info": return {name:"novatech-fixture",documents:documents.length,mode:"fixture"};
        default: fail();
    }
};
