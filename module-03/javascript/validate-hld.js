import {readFileSync} from 'node:fs';
const checklist=JSON.parse(readFileSync(new URL('../hld-checklist.json',import.meta.url),'utf8'));
const doc=readFileSync(process.argv[2]||new URL('../reference/HLD.md',import.meta.url),'utf8');
const headings=new Set();let inside=false;
for(const line of doc.split(/\r?\n/)){
    if(/^\s*```/.test(line)){inside=!inside;continue;}
    if(inside) continue;
    const match=line.match(/^##\s+(.+?)\s*$/);
    if(match) headings.add(match[1]);
}
const missing=checklist.requiredSections.filter(s=>!headings.has(s));
if(missing.length){console.error('HLD onvolledig:',missing);process.exitCode=1;}else console.log('Alle verplichte HLD-secties zijn aanwezig.');
