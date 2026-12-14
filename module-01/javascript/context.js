import 'dotenv/config';
import OpenAI from 'openai';
const client = new OpenAI();
const context = 'Iedere voltijdmedewerker krijgt 28 vakantiedagen per jaar.';
const question = 'Hoeveel vakantiedagen heb ik nog over?';
const response = await client.responses.create({model: process.env.OPENAI_MODEL, instructions: 'Gebruik de context. Meld ontbrekende informatie.', input: JSON.stringify({context, question})});
console.log(response.output_text);
