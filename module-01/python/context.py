import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()
import json
context = 'Iedere voltijdmedewerker krijgt 28 vakantiedagen per jaar.'
question = 'Hoeveel vakantiedagen heb ik nog over?'
response = client.responses.create(model=os.environ['OPENAI_MODEL'], instructions='Gebruik de context. Meld ontbrekende informatie.', input=json.dumps({'context': context, 'question': question}))
print(response.output_text)
