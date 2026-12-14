import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()
response = client.responses.create(model=os.environ['OPENAI_MODEL'], instructions='Je bent een programmeerdocent. Leg uit in eenvoudig Nederlands, maximaal 100 woorden.', input='Wat is een variabele?')
print(response.output_text)
