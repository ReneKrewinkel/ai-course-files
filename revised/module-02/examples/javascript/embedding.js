import {createEmbedding} from './embedding-service.js';
const vector = await createEmbedding('JavaScript is een programmeertaal.');
console.log('Dimensies:',vector.length,vector.slice(0,5));
