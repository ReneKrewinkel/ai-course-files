import 'dotenv/config';
import OpenAI from 'openai';
import Ajv from 'ajv';
import {readFileSync,writeFileSync} from 'node:fs';
const read=name=>readFileSync(new URL('../'+name,import.meta.url),'utf8');
try{
    if(!process.env.OPENAI_API_KEY||!process.env.OPENAI_MODEL) throw Error('Configuratie ontbreekt');
    const document=process.argv[2]?readFileSync(process.argv[2],'utf8'):read('reference/HLD.md');
    const schema=JSON.parse(read('review-schema.json'));
    const client=new OpenAI();
    const response=await client.responses.create({model:process.env.OPENAI_MODEL,instructions:read('review-instructions.md'),input:JSON.stringify({document}),text:{format:{type:'json_schema',name:'hld_review',strict:true,schema}}});
    if(response.status!=='completed'||!response.output_text) throw Error('Geen bruikbaar antwoord');
    const result=JSON.parse(response.output_text);
    if(!new Ajv().compile(schema)(result)) throw Error('Ongeldige review');
    writeFileSync('HLD-REVIEW.json',JSON.stringify(result,null,2));
    console.log(result.summary);for(const f of result.findings) console.log(f.severity,f.section,f.description,f.recommendation);
}catch(error){console.error('Review niet uitgevoerd of ongeldig. Controleer configuratie en API.');process.exitCode=1;}
