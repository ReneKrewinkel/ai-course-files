import 'dotenv/config';
import OpenAI from 'openai';
const client = new OpenAI();
import {readFileSync} from 'node:fs';
export const generateAnswer = async (question,documents) => {
    const instructions=readFileSync('instructions.md','utf8');
    const schema=JSON.parse(readFileSync('schema.json','utf8'));
    const response=await client.responses.create({model:process.env.OPENAI_MODEL,instructions,input:JSON.stringify({question,documents}),text:{format:{type:'json_schema',name:'rag_answer',strict:true,schema}}});
    if(response.status!=='completed' || !response.output_text) throw new Error('Geen bruikbaar antwoord');
    return JSON.parse(response.output_text);
};
