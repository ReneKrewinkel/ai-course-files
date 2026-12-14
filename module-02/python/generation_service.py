import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()
import json
from pathlib import Path

def generate_answer(question,documents):
    instructions=Path('instructions.md').read_text(encoding='utf-8')
    schema=json.loads(Path('schema.json').read_text(encoding='utf-8'))
    response=client.responses.create(model=os.environ['OPENAI_MODEL'],instructions=instructions,input=json.dumps({'question':question,'documents':documents},ensure_ascii=False),text={'format':{'type':'json_schema','name':'rag_answer','strict':True,'schema':schema}})
    if response.status!='completed' or not response.output_text:
        raise ValueError('Geen bruikbaar antwoord')
    return json.loads(response.output_text)
