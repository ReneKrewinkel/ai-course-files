import os
import json
import sys
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from validator import is_valid_result

load_dotenv()

def main():
    if not os.getenv('OPENAI_API_KEY') or not os.getenv('OPENAI_MODEL'):
        raise ValueError('Configuratie ontbreekt.')
    question = input('Stel een technische vraag: ').strip()
    if not question:
        raise ValueError('Lege vraag.')
    instructions = Path('instructions.md').read_text(encoding='utf-8')
    context = Path('context.md').read_text(encoding='utf-8')
    schema = json.loads(Path('schema.json').read_text(encoding='utf-8'))
    client = OpenAI()
    response = client.responses.create(model=os.environ['OPENAI_MODEL'], instructions=instructions, input=json.dumps({'question':question,'context':context}), text={'format':{'type':'json_schema','name':'knowledge_answer','strict':True,'schema':schema}})
    if response.status != 'completed' or not response.output_text:
        raise ValueError('Geen bruikbaar antwoord.')
    result = json.loads(response.output_text)
    if not is_valid_result(result):
        raise ValueError('Ongeldig antwoord.')
    print(result['title'], '\n'+result['explanation'], '\nVoorbeeld:',result['example'],'\nNiveau:',result['level'],'\nTokens:',response.usage.total_tokens if response.usage else 'onbekend')

if __name__ == '__main__':
    try:
        main()
    except Exception:
        print('Verwerking mislukt. Controleer invoer, configuratie en verbinding.',file=sys.stderr)
        sys.exit(1)
