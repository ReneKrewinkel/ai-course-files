from retrieval_service import retrieve
from context_builder import build_context
from generation_service import generate_answer
from response_validator import validate_response

def main():
    print('KNOWLEDGE ASSISTANT v0.2 — typ exit om af te sluiten')
    while True:
        try:
            question=input('> ').strip()
        except (EOFError,KeyboardInterrupt):
            break
        if question.lower()=='exit':
            break
        if not question:
            print('Voer een vraag in.')
            continue
        try:
            sources=build_context(retrieve(question))
            if not sources:
                print('Onvoldoende informatie.')
                continue
            result=generate_answer(question,sources)
            if not validate_response(result,sources):
                raise ValueError('Ongeldig antwoord')
            print(result['answer'])
            for id in dict.fromkeys(result['sources']):
                s=next(x for x in sources if x['reference']==id)
                print('-',s['source'],f"(chunk {s['chunk']})")
        except Exception:
            print('Vraag kon niet worden verwerkt.')

if __name__=='__main__':
    main()
