import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()
response = client.responses.create(model=os.environ['OPENAI_MODEL'], input='Wat is JavaScript?')
print(response.output_text)
print('Tokens:', response.usage.total_tokens if response.usage else 'onbekend')
