import {readFileSync} from 'node:fs';
import {checkSkill,checkGraph,reviewEvidence,previewSearch,chunkText,checkEmbedding} from './lab.mjs';
const load=p=>JSON.parse(readFileSync(new URL('../../'+p,import.meta.url),'utf8'));
const schema=load('reference/skill-contract.schema.json'),tools=load('baseline/module-06/reference/mcp-tools.json');
const handlers={skill:(...a)=>checkSkill(...a,schema),graph:checkGraph,evidence:reviewEvidence,tool:(...a)=>previewSearch(...a,tools),chunk:(...a)=>{try{return chunkText(...a)}catch(e){return {error:e.message}}},embedding:checkEmbedding};
console.log(JSON.stringify(load('examples/fixtures/cases.json').map(c=>({name:c.name,result:handlers[c.op](...c.args)}))));
