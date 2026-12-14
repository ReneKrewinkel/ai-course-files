import {readFileSync} from 'node:fs';
import {retrieve} from './retrieval-service.js';
const cases=JSON.parse(readFileSync('../evaluation.json','utf8')).filter(c=>c.expectedSource);
let hits=0;
for(const c of cases){const found=(await retrieve(c.question,Number(process.argv[2]??3),Number(process.argv[3]??0.3))).some(r=>r.source===c.expectedSource);hits+=Number(found);console.log(c.id,found?'PASS':'FAIL');}
console.log('Hit Rate:',hits/cases.length*100+'%');
