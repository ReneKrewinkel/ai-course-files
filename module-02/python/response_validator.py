def validate_response(r,sources):
    if not isinstance(r,dict) or set(r)!={'status','answer','sources'} or not isinstance(r['answer'],str) or not r['answer'].strip() or not isinstance(r['sources'],list):
        return False
    if not all(isinstance(id,str) and any(s['reference']==id for s in sources) for id in r['sources']):
        return False
    return (r['status']=='answered' and bool(r['sources'])) or (r['status']=='insufficient_context' and not r['sources'])
