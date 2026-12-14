import 'dotenv/config';
import OpenAI from 'openai';
const client = new OpenAI();
const response = await client.responses.create({model: process.env.OPENAI_MODEL, instructions: 'Je bent een programmeerdocent. Leg uit in eenvoudig Nederlands, maximaal 100 woorden.', input: 'Wat is een variabele?'});
console.log(response.output_text);
