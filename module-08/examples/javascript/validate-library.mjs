import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {resolve,dirname,relative} from 'node:path';
import {checkSkill,checkGraph} from './lab.mjs';
const root=fileURLToPath(new URL('../../',import.meta.url));
const read=p=>readFileSync(resolve(root,p),'utf8');
const load=p=>JSON.parse(read(p));
const catalog=load('reference/skill-library.json'),schema=load('reference/skill-contract.schema.json');
const baseline=load('baseline/module-07/reference/skills.json');
const baselineMatrix=load('baseline/module-07/reference/skill-matrix.json');
const issues=load('baseline/module-04/reference/backlog.json');
const requirements=load('baseline/module-03/reference/requirements.json');
const hash=s=>createHash('sha256').update(s).digest('hex');
const errors=checkGraph(catalog),results=[];
const ids=new Set(catalog.map(c=>c.id)), issueIds=new Set(issues.map(x=>x.id)), reqIds=new Set(requirements.map(x=>x.id));
if(catalog.length!==baseline.length||baseline.some(s=>!ids.has(s.id)))errors.push('BASELINE_IDS');
for(const rec of catalog) {
    const p='skills/'+rec.name+'/SKILL.md', c='skills/'+rec.name+'/assets/contract.json';
    const invalid=!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(rec.name)||p!==rec.path||c!==rec.contract;
    if(invalid){errors.push(rec.id+':PATH');continue;}
    try {
      const raw=read(p),ctRaw=read(c),contract=JSON.parse(ctRaw),base=baseline.find(s=>s.id===rec.id);
      const errs=checkSkill(raw,contract,rec.name,schema);
      if(!base||JSON.stringify(base.dependencies)!==JSON.stringify(contract.dependencies)||JSON.stringify(rec.dependencies)!==JSON.stringify(contract.dependencies)||rec.id!==contract.id||rec.status!==contract.status||rec.scope!==contract.scope||rec.version!==contract.version)errs.push('BASELINE_CONTRACT');
      if(hash(raw)!==rec.skillSha256||hash(ctRaw)!==rec.contractSha256)errs.push('REVISION_DIGEST');
      if(contract.traceability.directIssueIds.some(i=>!issueIds.has(i))||contract.traceability.requirementIds.some(i=>!reqIds.has(i)))errs.push('TRACEABILITY');
      const actual=baselineMatrix.filter(m=>m.skills.includes(rec.id)).map(m=>m.issueId);
      if(JSON.stringify(actual)!==JSON.stringify(contract.traceability.directIssueIds))errs.push('ISSUE_MAPPING');
      for(const match of raw.matchAll(/\[[^\]\n]+\]\(([^)\s]+)\)/g)) {
        const target=resolve(dirname(resolve(root,p)),match[1]);
        if(relative(dirname(resolve(root,p)),target).startsWith('..')){errs.push('RESOURCE_OUTSIDE_SKILL');continue;}
        try{readFileSync(target);}catch{errs.push('RESOURCE_MISSING:'+match[1]);}
      }
      results.push({id:rec.id,errors:errs.sort()});
    }catch(e){results.push({id:rec.id,errors:['READ_OR_PARSE:'+e.name]});}
}
for(const row of baselineMatrix)for(const id of row.skills)if(!ids.has(id))errors.push(row.issueId+':UNKNOWN_SKILL');
const ok=!errors.length&&results.length===catalog.length&&results.every(r=>!r.errors.length);
console.log(JSON.stringify({status:ok?'STRUCTURE_VALID':'BLOCKED',skills:results.length,issues:baselineMatrix.length,errors,results},null,2));
process.exitCode=ok?0:1;
