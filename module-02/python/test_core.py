from chunker import chunk_text
from response_validator import validate_response
from context_builder import build_context
assert chunk_text('ABCDEFGHIJ',4,1)==['ABCD','DEFG','GHIJ']
assert chunk_text('',4,1)==[]
assert chunk_text('😀AB',2,0)==['😀A','B']
try:
    chunk_text('abc',4,4)
except ValueError:
    pass
else:
    raise AssertionError('Verwachte fout ontbreekt')
sources=build_context([dict(source='a.md',chunk=1,text='1500 euro')])
assert validate_response(dict(status='answered',answer='1500 euro',sources=['S1']),sources)
assert not validate_response(dict(status='answered',answer='1500 euro',sources=['S9']),sources)
assert validate_response(dict(status='insufficient_context',answer='Onbekend',sources=[]),sources)
assert not validate_response(dict(status='answered',answer='x',sources=[]),sources)
print('Tests geslaagd')
