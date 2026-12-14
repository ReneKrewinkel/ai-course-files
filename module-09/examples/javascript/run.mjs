import {readFileSync} from 'node:fs'; import {evaluate} from './evaluate.mjs';
const read=p=>JSON.parse(readFileSync(p,'utf8'));
const cases=read(new URL('../../reference/cases.json',import.meta.url));
const rows=read(process.argv[2]||new URL('../fixtures/replay.json',import.meta.url));
console.log(JSON.stringify(evaluate(cases,rows),null,2));
