import {retrieve} from './retrieval-service.js';
console.log(await retrieve(process.argv.slice(2).join(' ')));
