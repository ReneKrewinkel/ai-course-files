import Ajv from 'ajv';
import {readFileSync} from 'node:fs';
const schema=JSON.parse(readFileSync(new URL('../reference/contracts/question-request.schema.json',import.meta.url),'utf8'));
const validate=new Ajv().compile(schema);
export const validateRequest=data=>validate(data)&&data.question.trim().length>0;
for(const data of [{question:'Wat is een API?'},{question:42},{question:'   '},{message:'AI?'},{question:'AI?',role:'admin'}]) console.log(validateRequest(data));
