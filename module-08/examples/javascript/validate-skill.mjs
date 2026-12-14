import {readFileSync} from 'node:fs';
import {resolve,basename,join} from 'node:path';
import {checkSkill} from './lab.mjs';
if(process.argv.length!==3){console.error('Usage: node examples/javascript/validate-skill.mjs <local-skill-directory>');process.exitCode=2;}
else try {
    const dir=resolve(process.argv[2]);
    const schema=JSON.parse(readFileSync(new URL('../../reference/skill-contract.schema.json',import.meta.url),'utf8'));
    const raw=readFileSync(join(dir,'SKILL.md'),'utf8');
    const contract=JSON.parse(readFileSync(join(dir,'assets/contract.json'),'utf8'));
    const errors=checkSkill(raw,contract,basename(dir),schema);
    console.log(JSON.stringify({status:errors.length?'BLOCKED':'STRUCTURE_VALID',scope:'single-skill metadata, contract, rules and gates only',errors},null,2));
    process.exitCode=errors.length?1:0;
} catch(e){console.error('READ_OR_PARSE:',e.message);process.exitCode=1;}
