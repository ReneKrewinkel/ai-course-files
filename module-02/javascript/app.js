import {createInterface} from 'node:readline/promises';
import {retrieve} from './retrieval-service.js';
import {buildContext} from './context-builder.js';
import {generateAnswer} from './generation-service.js';
import {validateResponse} from './response-validator.js';
const terminal=createInterface({input:process.stdin,output:process.stdout});
console.log('KNOWLEDGE ASSISTANT v0.2 — typ exit om af te sluiten');
try {
    while(true) {
        const question=(await terminal.question('> ')).trim();
        if(question.toLowerCase()==='exit') break;
        if(!question) {console.log('Voer een vraag in.');continue;}
        try {
            const sources=buildContext(await retrieve(question));
            if(!sources.length) {console.log('Onvoldoende informatie.');continue;}
            const result=await generateAnswer(question,sources);
            if(!validateResponse(result,sources)) throw new Error('Ongeldig antwoord');
            console.log(result.answer);
            for(const id of new Set(result.sources)) {const s=sources.find(x=>x.reference===id);console.log('-',s.source,`(chunk ${s.chunk})`);}
        } catch {console.error('Vraag kon niet worden verwerkt.');}
    }
} finally {terminal.close();}
