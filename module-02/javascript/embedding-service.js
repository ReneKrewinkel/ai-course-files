import 'dotenv/config';
import OpenAI from 'openai';
const client = new OpenAI();
export const createEmbedding = async text => {
    if (typeof text !== 'string' || !text.trim()) throw new Error('Tekst ontbreekt.');
    const dimensions = Number(process.env.EMBEDDING_DIMENSIONS);
    const response = await client.embeddings.create({model:process.env.EMBEDDING_MODEL,input:text,dimensions});
    const vector = response.data[0].embedding;
    if (vector.length !== dimensions) throw new Error('Ongeldige dimensies.');
    return vector;
};
