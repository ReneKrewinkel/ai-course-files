def build_context(results):
    return [dict(reference=f'S{i+1}',source=r['source'],chunk=r['chunk'],text=r['text']) for i,r in enumerate(results)]
