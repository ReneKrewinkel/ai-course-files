import {createEmbedding} from './embedding-service.js';
import {searchPoints} from './qdrant-service.js';
export const retrieve = async (question,limit=3,threshold=0.3) => {const vector=await createEmbedding(question);return (await searchPoints(vector,limit,threshold)).map(p=>({id:p.id,score:p.score,source:p.payload.source,chunk:p.payload.chunk,text:p.payload.text}));};
