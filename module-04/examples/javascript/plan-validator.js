import { topologicalWaves } from "./planning.js";

// A structural design check. It cannot prove the design is safe or approved.
export const validatePlan = plan => {
    const errors = [];
    const fields = ["issues","functions","stories","entities","requirements","tests","components"];
    if (!plan || fields.some(k => !Array.isArray(plan[k]))) return ["INVALID_PLAN_STRUCTURE"];
    const index = (items, label) => {
        const map = new Map();
        for (const item of items) {
            if (!item || typeof item.id !== "string" || !item.id.trim()) {
                errors.push(`INVALID_ID:${label}`); continue;
            }
            if (map.has(item.id)) errors.push(`DUPLICATE_ID:${label}:${item.id}`);
            map.set(item.id, item);
        }
        return map;
    };
    const maps = Object.fromEntries(fields.map(k => [k,index(plan[k],k)]));
    const list = (item, key) => {
        const value = item[key];
        if (!Array.isArray(value) || value.some(x => typeof x !== "string")) {
            errors.push(`INVALID_LIST:${item.id}:${key}`); return [];
        }
        if (new Set(value).size !== value.length) errors.push(`DUPLICATE_REF:${item.id}:${key}`);
        return value;
    };
    const ref = (id, map, item, key) => {
        if (!map.has(id)) errors.push(`UNKNOWN_REF:${item.id}:${key}:${id}`);
    };
    const sameSet = (a,b) => a.length === b.length && a.every(x => b.includes(x));
    const issueLists = new Map();
    const lanes = ["View","Controller","Business Logic","Model"];
    for (const f of maps.functions.values()) {
        ref(f.entity,maps.entities,f,"entity"); ref(f.component,maps.components,f,"component");
        if (!lanes.includes(f.lane)) errors.push(`INVALID_LANE:${f.id}`);
        if (![f.input,f.output,f.constraints,f.name].every(v => typeof v === "string" && v.trim())) errors.push(`MISSING_FUNCTION_CONTRACT:${f.id}`);
        for (const target of list(f,"calls")) {
            ref(target,maps.functions,f,"calls");
            const called = maps.functions.get(target);
            if (called && called.entity !== f.entity && called.lane === "Model") errors.push(`CROSS_ENTITY_MODEL:${f.id}:${target}`);
        }
    }
    for (const i of maps.issues.values()) {
        const values = {};
        for (const key of ["requirements","components","functions","stories","dependencies","productTests","acceptance","openQuestions","evidence"]) values[key] = list(i,key);
        issueLists.set(i.id,values);
        if (!["design","implementation","verification"].includes(i.kind)) errors.push(`INVALID_KIND:${i.id}`);
        if (![i.title,i.deliverable,i.checks,i.outOfScope].every(v => typeof v === "string" && v.trim()) ||
            values.acceptance.length < 2 || values.acceptance.some(v => !v.trim())) errors.push(`INCOMPLETE_ISSUE:${i.id}`);
        if (!values.requirements.length || !values.components.length) errors.push(`UNLINKED_ISSUE:${i.id}`);
        for (const [k,target] of [["requirements","requirements"],["components","components"],["functions","functions"],["stories","stories"],["dependencies","issues"],["productTests","tests"]]) {
            values[k].forEach(id => ref(id,maps[target],i,k));
        }
        for (const fid of values.functions) {
            const f = maps.functions.get(fid);
            if (f && !values.components.includes(f.component)) errors.push(`COMPONENT_MISMATCH:${i.id}:${fid}`);
        }
        const expected = [...new Set(values.requirements.map(r => maps.requirements.get(r)?.test).filter(Boolean))];
        if (!sameSet(values.productTests,expected)) errors.push(`TEST_LINK_MISMATCH:${i.id}`);
        if (!["PROPOSED","READY","IN_PROGRESS","BLOCKED","REVIEW","DONE"].includes(i.status)) errors.push(`INVALID_STATUS:${i.id}`);
        if (i.status === "DONE" && (i.approval !== "APPROVED" || !values.evidence.some(e => e.trim()))) errors.push(`DONE_WITHOUT_EVIDENCE:${i.id}`);
    }
    try {
        topologicalWaves([...maps.issues.values()].map(i=>({id:i.id,dependencies:issueLists.get(i.id).dependencies})));
    } catch (error) { errors.push(error.message); }
    const linked = (r,kind) => [...maps.issues.values()].filter(i=>i.kind===kind && issueLists.get(i.id).requirements.includes(r.id));
    for (const r of maps.requirements.values()) {
        ref(r.component,maps.components,r,"component"); ref(r.test,maps.tests,r,"test");
        if (maps.tests.get(r.test)?.requirement !== r.id) errors.push(`BASELINE_TEST_MISMATCH:${r.id}`);
        if (!linked(r,"implementation").some(i=>issueLists.get(i.id).components.includes(r.component))) errors.push(`IMPLEMENTATION_GAP:${r.id}`);
        if (!linked(r,"verification").length) errors.push(`VERIFICATION_GAP:${r.id}`);
    }
    for (const f of maps.functions.values()) {
        if (![...maps.issues.values()].some(i=>i.kind==="implementation" && issueLists.get(i.id).functions.includes(f.id))) errors.push(`FUNCTION_GAP:${f.id}`);
    }
    for (const s of maps.stories.values()) {
        const reqs=list(s,"requirements"), actual=list(s,"issues");
        reqs.forEach(id=>ref(id,maps.requirements,s,"requirements"));
        actual.forEach(id=>ref(id,maps.issues,s,"issues"));
        const related=[...maps.issues.values()].filter(i=>issueLists.get(i.id).stories.includes(s.id));
        if (!sameSet(actual,related.map(i=>i.id))) errors.push(`STORY_LINK_MISMATCH:${s.id}`);
        const covered=new Set(related.flatMap(i=>issueLists.get(i.id).requirements));
        for (const r of reqs) if (!covered.has(r)) errors.push(`STORY_REQUIREMENT_GAP:${s.id}:${r}`);
    }
    return errors.sort();
};
