import math
MAX_SAFE=2**53-1

def integer(v): return (type(v) is int and abs(v)<=MAX_SAFE) or (type(v) is float and math.isfinite(v) and abs(v)<=MAX_SAFE and int(v)==v)
def number(v):
    if type(v) not in (int,float): return False
    try: return math.isfinite(v)
    except OverflowError: return False

WHITE_SPACE=frozenset(chr(n) for n in (*range(0x0009,0x000E),0x0020,0x0085,0x00A0,0x1680,*range(0x2000,0x200B),0x2028,0x2029,0x202F,0x205F,0x3000))

def chunk_text(value,size=500,overlap=100):
    if not isinstance(value,str) or any(0xD800<=ord(c)<=0xDFFF for c in value): raise ValueError('INVALID_TEXT')
    if not integer(size) or size<=0 or not integer(overlap) or overlap<0 or overlap>=size: raise ValueError('INVALID_CHUNK_CONFIG')
    size,overlap=int(size),int(overlap)
    def blank(s): return all(c in WHITE_SPACE for c in s)
    if blank(value): return []
    chunks=[];start=0
    while start<len(value):
        end=min(start+size,len(value));chunk=value[start:end]
        if not blank(chunk): chunks.append(chunk)
        if end==len(value): break
        start=end-overlap
    return chunks

def check_embedding(vector,dimension):
    return integer(dimension) and dimension>0 and isinstance(vector,list) and len(vector)==dimension and all(number(v) for v in vector)

if __name__ == '__main__':
    import json, sys
    checks=[chunk_text('ABCDEFGHIJ',4,1)==['ABCD','DEFG','GHIJ'],chunk_text('A😀B',2,0)==['A😀','B'],chunk_text('   ',4,1)==[],check_embedding([0.1,0.2],2),not check_embedding([0.1],2)]
    try:
        chunk_text('abc',2,2);checks.append(False)
    except ValueError as exc:
        checks.append(str(exc)=='INVALID_CHUNK_CONFIG')
    print(json.dumps({'checks':len(checks),'passed':sum(checks),'mode':'LOCAL_EXERCISE'},indent=2))
    sys.exit(0 if all(checks) else 1)
