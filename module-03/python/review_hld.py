import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from jsonschema import validate
load_dotenv()
root=Path(__file__).resolve().parent.parent
def main():
    if not os.getenv('OPENAI_API_KEY') or not os.getenv('OPENAI_MODEL'): raise ValueError('Configuratie ontbreekt')
    document=Path(sys.argv[1]) if len(sys.argv)>1 else root/'reference/HLD.md'
    schema=json.loads((root/'review-schema.json').read_text())
    response=OpenAI().responses.create(model=os.getenv('OPENAI_MODEL'),instructions=(root/'review-instructions.md').read_text(),input=json.dumps({'document':document.read_text(encoding='utf-8')},ensure_ascii=False),text={'format':{'type':'json_schema','name':'hld_review','strict':True,'schema':schema}})
    if response.status!='completed' or not response.output_text: raise ValueError('Geen bruikbaar antwoord')
    result=json.loads(response.output_text)
    validate(instance=result,schema=schema)
    Path('HLD-REVIEW.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(result['summary'])
    for f in result['findings']: print(f['severity'],f['section'],f['description'],f['recommendation'])
if __name__=='__main__':
    try: main()
    except Exception:
        print('Review niet uitgevoerd of ongeldig. Controleer configuratie en API.')
        sys.exit(1)
