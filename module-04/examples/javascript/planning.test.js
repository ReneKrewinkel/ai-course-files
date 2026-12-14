import test from "node:test";
import assert from "node:assert/strict";
import { loadPlan } from "./load-plan.js";
import { topologicalWaves, readyCandidates } from "./planning.js";
import { validatePlan } from "./plan-validator.js";
const simple=[{id:"A",dependencies:[]},{id:"B",dependencies:["A"]},{id:"C",dependencies:["A"]},{id:"D",dependencies:["B","C"]}];
test("P01-topological waves",()=>assert.deepEqual(topologicalWaves(simple),[["A"],["B","C"],["D"]]));
test("P02-unknown dependency",()=>assert.throws(()=>topologicalWaves([{id:"A",dependencies:["B"]}]),/UNKNOWN_DEPENDENCY/));
test("P03-cycle",()=>assert.throws(()=>topologicalWaves([{id:"A",dependencies:["B"]},{id:"B",dependencies:["A"]}]),/DEPENDENCY_CYCLE/));
test("P04-self cycle",()=>assert.throws(()=>topologicalWaves([{id:"A",dependencies:["A"]}]),/DEPENDENCY_CYCLE/));
test("P05-duplicate",()=>assert.throws(()=>topologicalWaves([{id:"A",dependencies:[]},{id:"A",dependencies:[]}]),/DUPLICATE_ISSUE/));
test("P06-no approval",()=>assert.deepEqual(readyCandidates(simple),[]));
test("P07-approved root",()=>assert.deepEqual(readyCandidates(simple,["A","B","C"]),["A"]));
test("P08-dependencies complete",()=>assert.deepEqual(readyCandidates(simple,["A","B","C","D"],["A"]),["B","C"]));
test("P09-fake completion refused",()=>assert.throws(()=>readyCandidates(simple,["A","B"],["B"]),/UNVERIFIED_COMPLETION/));
test("P10-unknown issue refused",()=>assert.throws(()=>readyCandidates(simple,["unknown"]),/UNKNOWN_ISSUE/));
test("V01-baseline structural check",()=>assert.deepEqual(validatePlan(loadPlan()),[]));
const cases=[
 ["V02-duplicate issue",p=>p.issues.push(structuredClone(p.issues[0])),"DUPLICATE_ID:issues:"],
 ["V03-unknown requirement",p=>p.issues[0].requirements.push("FR-999"),"UNKNOWN_REF:"],
 ["V04-unknown component",p=>p.issues[0].components.push("CMP-999"),"UNKNOWN_REF:"],
 ["V05-unknown dependency",p=>p.issues[0].dependencies.push("ISS-999"),"UNKNOWN_DEPENDENCY:"],
 ["V06-cycle",p=>p.issues[0].dependencies.push("ISS-002"),"DEPENDENCY_CYCLE"],
 ["V07-incomplete criteria",p=>p.issues[0].acceptance=[],"INCOMPLETE_ISSUE:"],
 ["V08-test link mismatch",p=>p.issues[0].productTests=[],"TEST_LINK_MISMATCH:"],
 ["V09-verification gap",p=>p.issues=p.issues.filter(i=>i.kind!=="verification"),"VERIFICATION_GAP:"],
 ["V10-implementation gap",p=>p.issues=p.issues.filter(i=>i.kind!=="implementation"),"IMPLEMENTATION_GAP:"],
 ["V11-function gap",p=>p.issues.forEach(i=>i.functions=i.functions.filter(f=>f!=="FN-CHK-01")),"FUNCTION_GAP:"],
 ["V12-cross-ASD model",p=>p.functions.find(f=>f.id==="FN-QST-05").calls.push("FN-DOC-10"),"CROSS_ENTITY_MODEL:"],
 ["V13-invalid lane",p=>p.functions[0].lane="If/Else","INVALID_LANE:"],
 ["V14-fake DONE",p=>p.issues[0].status="DONE","DONE_WITHOUT_EVIDENCE:"],
 ["V15-story link mismatch",p=>p.stories[0].issues=[],"STORY_LINK_MISMATCH:"],
 ["V16-unknown function",p=>p.issues[0].functions.push("FN-XYZ-00"),"UNKNOWN_REF:"],
 ["V17-duplicate references",p=>p.issues[0].requirements.push(p.issues[0].requirements[0]),"DUPLICATE_REF:"],
 ["V18-component mismatch",p=>p.issues.find(i=>i.id==="ISS-022").components=["CMP-001"],"COMPONENT_MISMATCH:"],
 ["V19-baseline test mismatch",p=>p.tests[0].requirement="FR-999","BASELINE_TEST_MISMATCH:"]
];
for (const [name,mutate,prefix] of cases) test(name,()=>{
    const p=loadPlan(); mutate(p); assert.ok(validatePlan(p).some(e=>e.startsWith(prefix)),prefix);
});
test("V20-invalid structure",()=>assert.deepEqual(validatePlan({}),["INVALID_PLAN_STRUCTURE"]));
