import 'dotenv/config';
import OpenAI from 'openai';
import {readFileSync} from 'node:fs';
import {createInterface} from 'node:readline/promises';
import {isValidResult} from './validator.js';
const terminal = createInterface({input:process.stdin,output:process.stdout});
try {
    if (!process.env.OPENAI_API_KEY || !process.env.OPENAI_MODEL) throw new Error('Configuratie ontbreekt.');
    const question = (await terminal.question('Stel een technische vraag: ')).trim();
    if (!question) throw new Error('Lege vraag.');
    const instructions = readFileSync('instructions.md','utf8');
    const context = readFileSync('context.md','utf8');
    const schema = JSON.parse(readFileSync('schema.json','utf8'));
    const client = new OpenAI();
    const response = await client.responses.create({model:process.env.OPENAI_MODEL,instructions,input:JSON.stringify({question,context}),text:{format:{type:'json_schema',name:'knowledge_answer',strict:true,schema}}});
    if (response.status !== 'completed' || !response.output_text) throw new Error('Geen bruikbaar antwoord.');
    const result = JSON.parse(response.output_text);
    if (!isValidResult(result)) throw new Error('Ongeldig antwoord.');
    console.log(result.title, '\n'+result.explanation, '\nVoorbeeld:',result.example,'\nNiveau:',result.level,'\nTokens:',response.usage?.total_tokens ?? 'onbekend');
} catch (error) {console.error('Verwerking mislukt. Controleer invoer, configuratie en verbinding.');process.exitCode=1;}
finally {terminal.close();}
