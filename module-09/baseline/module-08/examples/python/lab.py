"""Pure course lab, no I/O except in CLI wrappers. A limited schema/YAML dialect."""
import json
import math
import re

MAX_SAFE = 2**53 - 1

def obj(value): return isinstance(value, dict)
def text(value): return isinstance(value, str) and bool(value.strip())
def same(a,b):
    # The fixture schemas use only primitive const/enum values.
    if isinstance(a,bool) or isinstance(b,bool): return type(a) is type(b) and a==b
    return a==b

def unique(items):
    return len({json.dumps(x,ensure_ascii=False,sort_keys=True) for x in items})==len(items)

def integer(v):
    return (type(v) is int and abs(v)<=MAX_SAFE) or (type(v) is float and math.isfinite(v) and abs(v)<=MAX_SAFE and int(v)==v)

def number(v):
    if type(v) not in (int,float): return False
    try: return math.isfinite(v)
    except OverflowError: return False

def shape_errors(value,schema,path='$'):
    if not obj(schema): return [path+':SCHEMA']
    kind=schema.get('type')
    valid=(kind is None or (kind=='object' and obj(value)) or (kind=='array' and isinstance(value,list))
           or (kind=='string' and isinstance(value,str)) or (kind=='boolean' and type(value) is bool)
           or (kind=='integer' and integer(value)) or (kind=='number' and number(value)))
    if not valid: return [path+':TYPE']
    errors=[]
    if 'const' in schema and not same(value,schema['const']): errors.append(path+':CONST')
    if 'enum' in schema and not any(same(value,x) for x in schema['enum']): errors.append(path+':ENUM')
    if isinstance(value,str):
        if 'minLength' in schema and len(value)<schema['minLength']: errors.append(path+':MIN_LENGTH')
        if 'maxLength' in schema and len(value)>schema['maxLength']: errors.append(path+':MAX_LENGTH')
        if 'pattern' in schema and not re.search(schema['pattern'],value): errors.append(path+':PATTERN')
    if number(value):
        if 'minimum' in schema and value<schema['minimum']: errors.append(path+':MINIMUM')
        if 'maximum' in schema and value>schema['maximum']: errors.append(path+':MAXIMUM')
    if isinstance(value,list):
        if 'minItems' in schema and len(value)<schema['minItems']: errors.append(path+':MIN_ITEMS')
        if schema.get('uniqueItems') and not unique(value): errors.append(path+':UNIQUE_ITEMS')
        if 'items' in schema:
            for i,v in enumerate(value): errors.extend(shape_errors(v,schema['items'],f'{path}[{i}]'))
    if obj(value):
        for k in schema.get('required',[]):
            if k not in value: errors.append(path+'.'+k+':REQUIRED')
        for k,v in value.items():
            if k in schema.get('properties',{}): errors.extend(shape_errors(v,schema['properties'][k],path+'.'+k))
            elif schema.get('additionalProperties') is False: errors.append(path+'.'+k+':EXTRA')
    return sorted(errors)


def parse_course_header(raw):
    if not isinstance(raw,str): raise ValueError('HEADER_FORMAT')
    lines=raw.replace('\r\n','\n').split('\n')
    if len(lines)<8 or lines[0]!='---' or '---' not in lines[1:] or lines.index('---',1)!=7 or lines[3]!='metadata:':
        raise ValueError('HEADER_FORMAT')
    prefixes=['name: ','description: ','  course-id: ','  version: ','  status: ']
    values=[lines[i] for i in [1,2,4,5,6]]
    if not all(v.startswith(p) for v,p in zip(values,prefixes)): raise ValueError('HEADER_FORMAT')
    try:
        name,desc,id_,version,status=[v[len(p):] if i==0 else json.loads(v[len(p):]) for i,(v,p) in enumerate(zip(values,prefixes))]
        if not all(isinstance(v,str) for v in [name,desc,id_,version,status]): raise ValueError()
    except (ValueError,TypeError) as exc: raise ValueError('HEADER_FORMAT') from exc
    return {'name':name,'description':desc,'metadata':{'course-id':id_,'version':version,'status':status},'body':'\n'.join(lines[8:])}

SECTIONS=['Role and objective','Activation and scope','Inputs','Outputs','Rules','Procedure','Tool policy','Stop conditions','Quality gates','Completion evidence','Example and resources']

def check_skill(raw,contract,expected_name,schema):
    errors=shape_errors(contract,schema)
    if errors: return errors
    try: h=parse_course_header(raw)
    except ValueError: return ['HEADER_FORMAT']
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',h['name']) or len(h['name'])>64 or h['name']!=expected_name or h['name']!=contract['name']: errors.append('NAME')
    if not text(h['description']) or len(h['description'])>1024: errors.append('DESCRIPTION')
    if h['metadata']!={'course-id':contract['id'],'version':contract['version'],'status':contract['status']}: errors.append('METADATA')
    if contract['traceability']['candidateId']!=contract['id']: errors.append('CANDIDATE_ID')
    if contract['id'] in contract['dependencies']: errors.append('SELF_DEPENDENCY')
    lines=h['body'].split('\n')
    for section in SECTIONS:
        if lines.count('## '+section)!=1: errors.append('SECTION:'+section)
    if len(lines)>500: errors.append('BODY_LENGTH')
    if not unique([r['id'] for r in contract['rules']]): errors.append('DUPLICATE_RULE')
    if not unique([g['id'] for g in contract['qualityGates']]): errors.append('DUPLICATE_GATE')
    for rule in contract['rules']:
        if not re.fullmatch(contract['id']+r'-R[0-9]{2}',rule['id']): errors.append('RULE_ID:'+rule['id'])
        if f'- `{rule["id"]}` **{rule["level"]}**: {rule["text"]}' not in lines: errors.append('RULE_MISMATCH:'+rule['id'])
    for gate in contract['qualityGates']:
        if not re.fullmatch(contract['id']+r'-G[0-9]{2}',gate['id']): errors.append('GATE_ID:'+gate['id'])
        if f'- `{gate["id"]}` — {gate["name"]}: {gate["criterion"]} Evidence: {gate["evidence"]}' not in lines: errors.append('GATE_MISMATCH:'+gate['id'])
    for level in ['MUST','MUST NOT','SHOULD','MAY']:
        if not any(r['level']==level for r in contract['rules']): errors.append('LEVEL:'+level)
    return sorted(set(errors))


def check_graph(catalog):
    by_id={s['id']:s for s in catalog}
    if len(by_id)!=len(catalog): return ['DUPLICATE_SKILL']
    active,done,errors=set(),set(),set()
    def visit(id_):
        if id_ in active: errors.add('CYCLE:'+id_);return
        if id_ in done: return
        if id_ not in by_id: errors.add('UNKNOWN_DEPENDENCY:'+id_);return
        active.add(id_)
        for d in by_id[id_]['dependencies']: visit(d)
        active.remove(id_);done.add(id_)
    for s in catalog: visit(s['id'])
    return sorted(errors)


def review_evidence(contract,report,scope):
    """Check a trusted exercise scope, not the authenticity of approval or evidence."""
    def fail(reason): return {'status':'BLOCKED','reasons':[reason]}
    ids=[g['id'] for g in contract['qualityGates']]
    if not obj(scope) or scope.get('skillId')!=contract['id'] or not text(scope.get('revision')) or not isinstance(scope.get('requiredGates'),list) or not obj(scope.get('excludedGates')): return fail('SCOPE_INVALID')
    excluded=list(scope['excludedGates']);partition=scope['requiredGates']+excluded
    if not scope['requiredGates'] or not unique(partition) or len(partition)!=len(ids) or any(id_ not in ids for id_ in partition) or any(not text(scope['excludedGates'][id_]) for id_ in excluded): return fail('SCOPE_PARTITION')
    if not obj(report) or report.get('skillId')!=contract['id'] or report.get('revision')!=scope['revision'] or not isinstance(report.get('results'),list): return fail('REPORT_INVALID')
    errors,seen=[],set()
    for item in report['results']:
        if not obj(item) or item.get('gateId') not in ids or item['gateId'] in seen:
            errors.append('UNEXPECTED_OR_DUPLICATE_GATE');continue
        id_=item['gateId'];seen.add(id_)
        if item.get('revision')!=scope['revision']: errors.append(id_+':REVISION')
        if id_ in scope['requiredGates']:
            if item.get('status')!='PASS': errors.append(id_+':NOT_PASS')
            if not all(text(item.get(k)) for k in ('method','observed','artifact')): errors.append(id_+':EVIDENCE_MISSING')
        elif item.get('status')!='NOT_APPLICABLE' or item.get('observed')!=scope['excludedGates'][id_]: errors.append(id_+':EXCLUSION_MISMATCH')
    for id_ in ids:
        if id_ not in seen: errors.append(id_+':MISSING')
    return {'status':'BLOCKED' if errors else 'READY_FOR_HUMAN_REVIEW','reasons':sorted(set(errors))}


def preview_search(request,policy,tools):
    def reject(reason): return {'status':'DENIED','reasons':[reason]}
    if not obj(request) or request.get('server')!='knowledge-fixture' or request.get('tool')!='search_knowledge': return reject('UNKNOWN_TOOL_OR_SERVER')
    if not obj(policy) or policy.get('server')!='knowledge-fixture' or policy.get('mode')!='fixture-read-only' or not isinstance(policy.get('allowedTools'),list) or request['tool'] not in policy['allowedTools']: return reject('PERMISSION')
    spec=next((t for t in tools if t['name']==request['tool']),None)
    if spec is None: return reject('SCHEMA_UNAVAILABLE')
    errors=shape_errors(request.get('arguments'),spec['inputSchema'])
    if errors: return {'status':'DENIED','reasons':errors}
    if not text(request['arguments']['query']): return reject('BLANK_QUERY')
    return {'status':'PREVIEW_ONLY','reasons':[]}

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
