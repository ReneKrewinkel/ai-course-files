import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dispatch, documents, tools } from "./core.js";
const cases=JSON.parse(readFileSync(new URL("../fixtures/test-cases.json",import.meta.url),"utf8"));
for (const c of cases) test(c.id+" "+c.tool,async()=>{
    if (c.error) await assert.rejects(()=>dispatch(c.tool,c.args),{message:c.error});
    else assert.deepEqual(await dispatch(c.tool,c.args),c.expected);
});
test("A01 no write tools",()=>assert.equal(tools.length,6));
test("A02 unknown hit rejected",async()=>assert.rejects(()=>dispatch("search_knowledge",{query:"x"},()=>[{documentId:"99",source:"secret",text:"x",score:1}]),{message:"INVALID_SEARCH_RESULT"}));
test("A03 altered content rejected",async()=>assert.rejects(()=>dispatch("search_knowledge",{query:"x"},()=>[{documentId:"02",source:"02-holidays.md",text:"secret",score:1}]),{message:"INVALID_SEARCH_RESULT"}));
test("A04 result limit enforced",async()=>assert.rejects(()=>dispatch("search_knowledge",{query:"x",limit:1},()=>[{},{}]),{message:"INVALID_SEARCH_RESULT"}));
test("A05 provider failure not empty hits",async()=>assert.rejects(()=>dispatch("search_knowledge",{query:"x"},()=>{throw new Error("NETWORK");}),{message:"NETWORK"}));
test("A06 exact public substring accepted",async()=>{const result=await dispatch("search_knowledge",{query:"x"},()=>[{documentId:"02",source:documents[1].source,text:"28 vakantiedagen",score:0.9}]);assert.equal(result.mode,"rag-demo");assert.equal(result.hits.length,1);});
