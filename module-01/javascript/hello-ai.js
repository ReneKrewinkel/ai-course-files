import 'dotenv/config';
import OpenAI from 'openai';
const client = new OpenAI();
const response = await client.responses.create({model: process.env.OPENAI_MODEL, input: 'Wat is JavaScript?'});
console.log(response.output_text);
console.log('Tokens:', response.usage?.total_tokens ?? 'onbekend');
