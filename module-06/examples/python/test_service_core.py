import unittest
from service_core import Lab, LabError, DOCUMENTS, BACKLOG

TOKEN='test-only-review-token'
REVISION={'documentId':'02','revision':2,'text':DOCUMENTS[1]['text'].replace('28 vakantiedagen','30 vakantiedagen'),'requestId':'test-rev2'}

class LabTests(unittest.TestCase):
    def setUp(self):
        self.now=1000
        self.lab=Lab(TOKEN,clock=lambda:self.now)
    def call(self,path,body,headers=None):
        return self.lab.handle(path,body,headers)
    def bad(self,path,body,code,status=400,headers=None):
        with self.assertRaises(LabError) as ctx:
            self.call(path,body,headers)
        self.assertEqual(str(ctx.exception),code)
        self.assertEqual(ctx.exception.status,status)
    def proposal(self):
        return self.call('/propose',{'issueId':'ISS-001'})
    def review(self,p,decision='approve',token=TOKEN):
        return self.call('/approval',{'proposalId':p['proposalId'],'digest':p['digest'],'decision':decision},{'x-review-token':token})
    def orch(self,p,issue_id=None):
        return {'issueId':issue_id or p['issueId'],'proposalId':p['proposalId'],'digest':p['digest']}
    def test_normalize(self):
        self.assertEqual(self.call('/normalize',{'question':'  RAG  '}),{'question':'RAG','limit':3})
    def test_known_source(self):
        r=self.call('/rag',{'question':'vakantiedagen'});self.assertEqual(r['result']['status'],'answered');self.assertEqual(r['sources'][0]['documentId'],'02');self.assertEqual(r['result']['sources'],['S1']);self.assertIn('28 vakantiedagen',r['result']['answer'])
    def test_unknown_source(self):
        r=self.call('/rag',{'question':'qxznonexistent'});self.assertEqual(r['result']['status'],'insufficient_context');self.assertEqual(r['result']['sources'],[])
    def test_stopwords(self):
        self.assertEqual(self.call('/rag',{'question':'wat is het'})['result']['status'],'insufficient_context')
    def test_revision(self):
        i=self.call('/index',REVISION);self.assertEqual(i['revision'],2);self.assertFalse(i['replayed']);r=self.call('/rag',{'question':'vakantiedagen'});self.assertIn('30 vakantiedagen',r['result']['answer']);self.assertEqual(r['sources'][0]['revision'],2)
    def test_replay(self):
        self.call('/index',REVISION);self.assertTrue(self.call('/index',REVISION)['replayed'])
    def test_idempotency_conflict(self):
        self.call('/index',REVISION);self.bad('/index',{**REVISION,'text':'andere tekst'},'IDEMPOTENCY_CONFLICT',409)
    def test_stale(self):
        self.call('/index',REVISION);self.bad('/index',{**REVISION,'revision':1,'requestId':'old'},'STALE_REVISION',409)
    def test_revision_conflict(self):
        self.call('/index',REVISION);self.bad('/index',{**REVISION,'text':'nieuw','requestId':'other'},'REVISION_CONFLICT',409)
    def test_unknown_document(self):
        self.bad('/index',{**REVISION,'documentId':'99'},'DOCUMENT_NOT_FOUND',404)
    def test_mcp_preview(self):
        r=self.call('/mcp-preview',{'name':'get_document','arguments':{'documentId':'02'}});self.assertEqual(r['mode'],'direct-core-not-mcp');self.assertEqual(r['result']['documentId'],'02')
    def test_mcp_unknown(self):
        self.bad('/mcp-preview',{'name':'delete_document','arguments':{'documentId':'02'}},'INVALID_TOOL_ARGUMENTS')
    def test_mcp_extra(self):
        self.bad('/mcp-preview',{'name':'get_document','arguments':{'documentId':'02','admin':True}},'INVALID_TOOL_ARGUMENTS')
    def test_issue(self):
        r=self.call('/issue',{'issueId':'ISS-002'});self.assertFalse(r['ready']);self.assertEqual(r['baselineStatus'],BACKLOG[1]['status']);self.assertIn('DEPENDENCY:ISS-001',r['blockers'])
    def test_unknown_issue(self):
        self.bad('/issue',{'issueId':'ISS-999'},'ISSUE_NOT_FOUND',404)
    def test_issue_injection(self):
        self.bad('/issue',{'issueId':'ISS-001','ready':True},'INVALID_INPUT')
    def test_proposal(self):
        p=self.proposal();self.assertEqual(p['state'],'pending');self.assertEqual(p['expiresAt'],1600);self.assertRegex(p['digest'],r'^[0-9a-f]{64}$')
    def test_wrong_token(self):
        p=self.proposal();self.bad('/approval',{'proposalId':p['proposalId'],'digest':p['digest'],'decision':'approve'},'REVIEW_FORBIDDEN',403,{'x-review-token':'wrong'})
    def test_wrong_digest(self):
        p=self.proposal();self.bad('/approval',{'proposalId':p['proposalId'],'digest':'wrong','decision':'approve'},'DIGEST_MISMATCH',409,{'x-review-token':TOKEN})
    def test_pending(self):
        self.assertEqual(self.call('/orchestrate',self.orch(self.proposal()))['status'],'BLOCKED')
    def test_approved(self):
        p=self.proposal();self.review(p);o=self.call('/orchestrate',self.orch(p));self.assertEqual(o['status'],'DEMO_PLAN_ONLY');self.assertFalse(o['productReady']);self.assertEqual(o['evidence'],[])
    def test_rejected(self):
        p=self.proposal();self.review(p,'reject');self.assertEqual(self.call('/orchestrate',self.orch(p))['status'],'BLOCKED')
    def test_expired(self):
        p=self.proposal();self.now+=600;self.bad('/approval',{'proposalId':p['proposalId'],'digest':p['digest'],'decision':'approve'},'DECISION_NOT_ALLOWED',409,{'x-review-token':TOKEN});self.assertEqual(self.call('/approval-status',{'proposalId':p['proposalId'],'digest':p['digest']})['state'],'expired')
    def test_review_replay(self):
        p=self.proposal();self.assertEqual(self.review(p),self.review(p))
    def test_review_reverse(self):
        p=self.proposal();self.review(p);self.bad('/approval',{'proposalId':p['proposalId'],'digest':p['digest'],'decision':'reject'},'DECISION_NOT_ALLOWED',409,{'x-review-token':TOKEN})
    def test_scope(self):
        p=self.proposal();self.review(p);self.bad('/orchestrate',self.orch(p,'ISS-002'),'PROPOSAL_SCOPE_MISMATCH',409)
    def test_docs(self):
        r=self.call('/docs',{'issueId':'ISS-002'});self.assertEqual(r['status'],'DRAFT');self.assertIn('NOT EXECUTED',r['markdown']);self.assertIn('PROPOSED',r['markdown'])
    def test_503(self):
        self.bad('/fail',{'status':503},'SIMULATED_UPSTREAM',503)
    def test_429(self):
        self.bad('/fail',{'status':429},'SIMULATED_UPSTREAM',429)
    def test_invalid_upstream(self):
        self.bad('/fail',{'status':200},'INVALID_INPUT')
    def test_unknown_route(self):
        self.bad('/execute',{},'ROUTE_NOT_FOUND',404)

# Iedere negatieve fixture is een afzonderlijke unittest, net als in JavaScript.
BAD_NORMALIZE=[{'question':''},{'question':'  '},{'question':5},{'question':'a'*1001},{'question':'a','limit':0},{'question':'a','limit':7},{'question':'a','limit':1.5},{'question':'a','limit':None},{'question':'a','admin':True},[]]
BAD_INDEX=[{**REVISION,'revision':0},{**REVISION,'revision':True},{**REVISION,'requestId':'bad id'},{**REVISION,'text':' '},{**REVISION,'text':'a'*3001},{**REVISION,'extra':True}]
for path,cases in [('/normalize',BAD_NORMALIZE),('/index',BAD_INDEX)]:
    for i,body in enumerate(cases):
        def make_case(route,data):
            def run(self): self.bad(route,data,'INVALID_INPUT')
            return run
        setattr(LabTests,f'test_{path[1:]}_invalid_{i:02d}',make_case(path,body))

if __name__=='__main__':
    unittest.main(verbosity=2)
