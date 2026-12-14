import {readFileSync} from 'node:fs';
import {checkSkill,reviewEvidence,previewSearch,chunkText} from './lab.mjs';
import {selectSkills} from './selector.mjs';
const load=p=>JSON.parse(readFileSync(new URL('../../'+p,import.meta.url),'utf8'));
const fixtures='examples/fixtures/';
const catalog=load('baseline/module-07/reference/skills.json');
const matrix=load('baseline/module-07/reference/skill-matrix.json');
const c=load('skills/chunking-embeddings/assets/contract.json');
console.log(JSON.stringify({mode:'SYNTHETIC_EXERCISE',selection:selectSkills(catalog,matrix.find(m=>m.issueId==='ISS-022'),'javascript',16000,6000,Object.fromEntries(catalog.map(s=>[s.id,350]))),chunks:chunkText('ABCDEFGHIJ',4,1),evidencePreview:reviewEvidence(c,load(fixtures+'synthetic-report.json'),load(fixtures+'exercise-scope.json')),toolPreview:previewSearch(load(fixtures+'search-request.json'),load(fixtures+'search-policy.json'),load('baseline/module-06/reference/mcp-tools.json'))},null,2));
