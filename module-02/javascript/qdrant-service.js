import 'dotenv/config';
const base = process.env.QDRANT_URL;
const path = `/collections/${encodeURIComponent(process.env.QDRANT_COLLECTION)}`;
const request = async (method,url,body) => {
    const response = await fetch(base+url,{method,headers:{'Content-Type':'application/json'},body:body===undefined?undefined:JSON.stringify(body),signal:AbortSignal.timeout(30000)});
    if (!response.ok) throw new Error(`Qdrant HTTP ${response.status}`);
    return (await response.json()).result;
};
export const createCollection = async () => {
    const data = await request('GET','/collections');
    const size = Number(process.env.EMBEDDING_DIMENSIONS);
    if (!data.collections.some(c=>c.name===process.env.QDRANT_COLLECTION)) await request('PUT',path,{vectors:{size,distance:'Cosine'}});
    else {const info = await request('GET',path);const v=info.config.params.vectors;if(v.size!==size || v.distance!=='Cosine') throw new Error('Collectionconfiguratie wijkt af');}
};
export const upsertPoints = points => request('PUT',path+'/points?wait=true',{points});
export const deleteDocumentPoints = source => request('POST',path+'/points/delete?wait=true',{filter:{must:[{key:'source',match:{value:source}}]}});
export const searchPoints = async (vector,limit=3,threshold=0.3) => (await request('POST',path+'/points/query',{query:vector,limit,score_threshold:threshold,with_payload:true,filter:{must:[{key:'embeddingModel',match:{value:process.env.EMBEDDING_MODEL}}]}})).points;
