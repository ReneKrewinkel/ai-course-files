import hashlib
import hmac
import json
import re
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0,str(BASE / '../../baseline/module-05/examples/python'))
from core import dispatch
sys.path.insert(0,str(BASE / '../../baseline/module-02/examples/python'))
from chunker import chunk_text
DOCUMENTS = json.loads((BASE/'../fixtures/documents.json').read_text(encoding='utf-8'))
BACKLOG = json.loads((BASE/'../fixtures/backlog.json').read_text(encoding='utf-8'))

class LabError(Exception):
    def __init__(self,code,status=400):
        super().__init__(code)
        self.status=status


def fail(code='INVALID_INPUT',status=400):
    raise LabError(code,status)


def check(value,required,optional=()):
    if not isinstance(value,dict) or set(required)-value.keys() or value.keys()-set(required)-set(optional):
        fail()


def text(value,max_length):
    return isinstance(value,str) and bool(value.strip()) and len(value)<=max_length


def integer(value,minimum,maximum):
    return type(value) is int and minimum<=value<=maximum


def canonical(value):
    return json.dumps(value,ensure_ascii=False,separators=(',',':'))


def sha(value):
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def safe_equal(a,b):
    return isinstance(a,str) and isinstance(b,str) and hmac.compare_digest(a.encode(),b.encode())


def get_doc(document_id):
    for doc in DOCUMENTS:
        if doc['id']==document_id:
            return doc
    fail('DOCUMENT_NOT_FOUND',404)


def get_issue(issue_id):
    for issue in BACKLOG:
        if issue['id']==issue_id:
            return issue
    fail('ISSUE_NOT_FOUND',404)

STOP=set('de het een van in ik is wat hoeveel welke wie waar hoe voor op met zijn wordt en krijg krijgt heeft hebben over aan bij naar per mag er te dit dat mijn'.split())


def terms(value):
    return set(re.findall(r'[^\W_]+',value.lower(),re.UNICODE))-STOP


def normalize(body):
    check(body,['question'],['limit'])
    limit=body.get('limit',3)
    if not text(body['question'],1000) or not integer(limit,1,6):
        fail()
    return {'question':body['question'].strip(),'limit':limit}


def analyze_issue(body):
    check(body,['issueId'])
    issue=get_issue(body['issueId'])
    return {'issueId':issue['id'],'title':issue['title'],'requirements':issue['requirements'],
        'dependencies':issue['dependencies'],'openQuestions':issue['openQuestions'],'acceptance':issue['acceptance'],
        'deliverable':issue['deliverable'],'productTests':issue['productTests'],'baselineStatus':issue['status'],'ready':False,
        'blockers':['BASELINE_NOT_APPROVED']+['DEPENDENCY:'+d for d in issue['dependencies']]+['OPEN_QUESTION:'+q for q in issue['openQuestions']], 'mode':'fixture'}


class Lab:
    def __init__(self,review_token='',clock=time.time):
        self.review_token=review_token
        self.clock=clock
        self.index={d['id']:{'revision':1,'text':d['text'],'chunks':chunk_text(d['text'])} for d in DOCUMENTS}
        self.receipts={}
        self.proposals={}
        self.next_proposal=1

    def get_proposal(self,proposal_id,digest):
        if not isinstance(proposal_id,str) or proposal_id not in self.proposals:
            fail('PROPOSAL_NOT_FOUND',404)
        p=self.proposals[proposal_id]
        if not safe_equal(digest,p['digest']):
            fail('DIGEST_MISMATCH',409)
        if p['state']=='pending' and self.clock()>=p['expiresAt']:
            p['state']='expired'
        return p

    def handle(self,route,body,headers=None):
        headers=headers or {}
        if route=='/normalize':
            return normalize(body)
        if route=='/index':
            check(body,['documentId','revision','text','requestId'])
            d=get_doc(body['documentId'])
            revision=body['revision']; content=body['text']; rid=body['requestId']
            if not integer(revision,1,100) or not text(content,3000) or not isinstance(rid,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',rid):
                fail()
            digest=sha(canonical([d['id'],revision,content]))
            if rid in self.receipts:
                old=self.receipts[rid]
                if old['digest']!=digest:
                    fail('IDEMPOTENCY_CONFLICT',409)
                return {**old['result'],'replayed':True}
            if len(self.receipts)>=500:
                fail('LAB_CAPACITY',409)
            current=self.index[d['id']]
            if revision<current['revision']:
                fail('STALE_REVISION',409)
            if revision==current['revision'] and content!=current['text']:
                fail('REVISION_CONFLICT',409)
            chunks=chunk_text(content)
            self.index[d['id']]={'revision':revision,'text':content,'chunks':chunks}
            result={'documentId':d['id'],'source':d['source'],'revision':revision,'chunks':len(chunks),'status':'indexed','requestId':rid,'replayed':False,'mode':'fixture'}
            self.receipts[rid]={'digest':digest,'result':result}
            return result
        if route=='/rag':
            data=normalize(body); q=terms(data['question']); hits=[]
            for d in DOCUMENTS:
                active=self.index[d['id']]
                for i,chunk in enumerate(active['chunks'],1):
                    score=len(q & terms(chunk))
                    if score:
                        hits.append({'documentId':d['id'],'source':d['source'],'revision':active['revision'],'chunk':i,'text':chunk,'score':score})
            hits.sort(key=lambda h:(-h['score'],h['documentId'],h['chunk']))
            sources=[{**h,'reference':f'S{i}'} for i,h in enumerate(hits[:data['limit']],1)]
            result={'status':'answered','answer':sources[0]['text'],'sources':['S1']} if sources else {'status':'insufficient_context','answer':'Onvoldoende informatie.','sources':[]}
            return {'result':result,'sources':sources,'tokens':None,'mode':'fixture-extractive'}
        if route=='/mcp-preview':
            check(body,['name','arguments'])
            try:
                return {'result':dispatch(body['name'],body['arguments']),'mode':'direct-core-not-mcp'}
            except (ValueError,TypeError,KeyError):
                fail('INVALID_TOOL_ARGUMENTS')
        if route=='/issue':
            return analyze_issue(body)
        if route=='/propose':
            issue=analyze_issue(body)
            if len(self.proposals)>=200:
                fail('LAB_CAPACITY',409)
            digest=sha(issue['issueId']+'\n'+issue['title']+'\n'+issue['deliverable']+'\n'+canonical(issue['acceptance']))
            p={'proposalId':f'P-{self.next_proposal:04d}','digest':digest,'issueId':issue['issueId'],'scope':'REVIEW_DEMO_PLAN_ONLY','state':'pending','expiresAt':int(self.clock())+600}
            self.next_proposal+=1;self.proposals[p['proposalId']]=p
            return {**p,'mode':'fixture'}
        if route=='/approval':
            check(body,['proposalId','digest','decision'])
            if not self.review_token or not safe_equal(headers.get('x-review-token'),self.review_token):
                fail('REVIEW_FORBIDDEN',403)
            if body['decision'] not in ['approve','reject']:
                fail()
            p=self.get_proposal(body['proposalId'],body['digest'])
            target='approved' if body['decision']=='approve' else 'rejected'
            if p['state']=='pending':
                p['state']=target
            elif p['state']!=target:
                fail('DECISION_NOT_ALLOWED',409)
            return {**p,'mode':'fixture'}
        if route=='/approval-status':
            check(body,['proposalId','digest'])
            return {**self.get_proposal(body['proposalId'],body['digest']),'mode':'fixture'}
        if route=='/docs':
            i=analyze_issue(body)
            markdown=(f"# {i['issueId']} — {i['title']}\n\nStatus: PROPOSED — concept, niet geïmplementeerd.\n\n## Requirements\n"
                +'\n'.join('- '+x for x in i['requirements'])+'\n\n## Acceptatiecriteria\n'+'\n'.join('- [ ] '+x for x in i['acceptance'])
                +'\n\n## Geplande tests\n'+'\n'.join('- '+x+': NOT EXECUTED' for x in i['productTests'])+'\n\n## Evidence\nGeen productbewijs beschikbaar.\n')
            return {'issueId':i['issueId'],'status':'DRAFT','markdown':markdown,'mode':'fixture-template'}
        if route=='/orchestrate':
            check(body,['issueId','proposalId','digest'])
            i=analyze_issue({'issueId':body['issueId']});p=self.get_proposal(body['proposalId'],body['digest'])
            if p['issueId']!=i['issueId']:
                fail('PROPOSAL_SCOPE_MISMATCH',409)
            approved=p['state']=='approved'
            return {'issueId':i['issueId'],'status':'DEMO_PLAN_ONLY' if approved else 'BLOCKED','reviewState':p['state'],'blockers':i['blockers'],
                'plan':['Review requirements','Load approved skills in module 07–10','Plan validation','Request implementation approval'] if approved else [],'productReady':False,'evidence':[],'mode':'fixture'}
        if route=='/fail':
            check(body,['status'])
            if body['status'] not in [429,503]:
                fail()
            fail('SIMULATED_UPSTREAM',body['status'])
        fail('ROUTE_NOT_FOUND',404)
