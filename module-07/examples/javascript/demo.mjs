import {readFileSync} from 'node:fs';
import {selectSkills} from './selector.mjs';
const read = p => JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const catalog = read('../../reference/skills.json');
const matrix = read('../../reference/skill-matrix.json');
const sizes = Object.fromEntries(catalog.map(s=>[s.id,350]));
const row = matrix.find(m=>m.issueId===(process.argv[2]||'ISS-022'));
try { console.log(JSON.stringify(selectSkills(catalog,row,process.argv[3]||'javascript',16000,6000,sizes),null,2)); }
catch(e) { console.error(e.message); process.exitCode=1; }
