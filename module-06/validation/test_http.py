"""Start beide lokale HTTP-servers en toets de openbare interface zonder Docker."""
import json, os, socket, subprocess, sys, time, unittest
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.error import HTTPError
ROOT=Path(__file__).resolve().parents[1]
TOKEN='test-only-review-token'
DOCS=json.loads((ROOT/'examples/fixtures/documents.json').read_text(encoding='utf-8'))

class Client:
    def __init__(self,language):
        self.language=language
        with socket.socket() as s:
            s.bind(('127.0.0.1',0));self.port=s.getsockname()[1]
        folder=ROOT/'examples'/language
        args=['node','server.mjs'] if language=='javascript' else [sys.executable,'-B','server.py']
        self.process=subprocess.Popen(args,cwd=folder,env={**os.environ,'HOST':'127.0.0.1','PORT':str(self.port),'LAB_REVIEW_TOKEN':TOKEN},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        for _ in range(60):
            try:
                if self.request('/health',method='GET')[0]==200:return
            except OSError:pass
            time.sleep(.05)
        self.close();raise RuntimeError('Server startup failed: '+language)
    def close(self):
        self.process.terminate()
        try:self.process.wait(timeout=3)
        except subprocess.TimeoutExpired:self.process.kill();self.process.wait()
    def request(self,path,body=None,token=None,method='POST',raw=None,content_type='application/json'):
        data=raw if raw is not None else (json.dumps(body,ensure_ascii=False).encode() if method=='POST' else None)
        headers={'Content-Type':content_type}
        if token is not None:headers['X-Review-Token']=token
        req=Request(f'http://127.0.0.1:{self.port}{path}',data=data,headers=headers,method=method)
        try:
            with urlopen(req,timeout=4) as r:return r.status,json.load(r)
        except HTTPError as e:return e.code,json.load(e)

class TestHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clients=[Client('javascript'),Client('python')]
    @classmethod
    def tearDownClass(cls):
        for c in cls.clients:c.close()
    def test_complete_sequence(self):
        comparisons=[]
        for c in self.clients:
            print('===',c.language,'===')
            results=[]
            def call(path,body=None,status=200,expected=None,**kwargs):
                actual,r=c.request(path,body,**kwargs);self.assertEqual(actual,status,(path,r));
                if expected:
                    for k,v in expected.items():self.assertEqual(r.get(k),v,(path,r))
                print(f'{len(results)+1:02d} {path}: HTTP {actual} PASS')
                # Volledige pariteit, behalve werkelijke kloktijd voor voorstellen.
                results.append((actual,{k:v for k,v in r.items() if k!='expiresAt'}));return r
            call('/health',method='GET',expected={'mode':'fixture'})
            call('/normalize',{'question':'  RAG  '},expected={'question':'RAG','limit':3})
            call('/normalize',{'question':'a','limit':7},400)
            call('/normalize',raw=b'{',status=400)
            call('/normalize',{'question':'RAG'},415,content_type='text/plain')
            r=call('/rag',{'question':'vakantiedagen'});self.assertIn('28 vakantiedagen',r['result']['answer'])
            r=call('/rag',{'question':'qxznonexistent'});self.assertEqual(r['result']['status'],'insufficient_context')
            version={'documentId':'02','revision':2,'text':DOCS[1]['text'].replace('28 vakantiedagen','30 vakantiedagen'),'requestId':'http-test-v2'}
            call('/index',version,expected={'replayed':False})
            call('/index',version,expected={'replayed':True})
            call('/index',{**version,'text':'conflict'},409)
            call('/index',{**version,'revision':1,'requestId':'stale'},409)
            r=call('/rag',{'question':'vakantiedagen'});self.assertIn('30 vakantiedagen',r['result']['answer']);self.assertEqual(r['sources'][0]['revision'],2)
            r=call('/mcp-preview',{'name':'get_document','arguments':{'documentId':'02'}},expected={'mode':'direct-core-not-mcp'});self.assertIn('28 vakantiedagen',r['result']['text'])
            call('/mcp-preview',{'name':'delete_document','arguments':{}},400)
            call('/issue',{'issueId':'ISS-002'},expected={'ready':False,'baselineStatus':'PROPOSED'})
            call('/issue',{'issueId':'ISS-999'},404)
            p=call('/propose',{'issueId':'ISS-001'},expected={'state':'pending'})
            approval={'proposalId':p['proposalId'],'digest':p['digest'],'decision':'approve'}
            orchestration={'issueId':'ISS-001','proposalId':p['proposalId'],'digest':p['digest']}
            call('/orchestrate',orchestration,expected={'status':'BLOCKED','productReady':False})
            call('/approval',approval,403)
            call('/approval',{**approval,'digest':'invalid'},409,token=TOKEN)
            call('/approval',approval,token=TOKEN,expected={'state':'approved'})
            call('/approval',approval,token=TOKEN,expected={'state':'approved'})
            call('/approval',{**approval,'decision':'reject'},409,token=TOKEN)
            call('/orchestrate',orchestration,expected={'status':'DEMO_PLAN_ONLY','productReady':False})
            call('/orchestrate',{**orchestration,'issueId':'ISS-002'},409)
            r=call('/docs',{'issueId':'ISS-002'},expected={'status':'DRAFT'});self.assertIn('NOT EXECUTED',r['markdown'])
            call('/fail',{'status':503},503)
            call('/fail',{'status':429},429)
            call('/arbitrary-command',{},404)
            comparisons.append(results)
        self.assertEqual(comparisons[0],comparisons[1])
        print('HTTP scenario checks: 29 per language; full output parity (excluding expiresAt): PASS')

if __name__=='__main__':unittest.main(verbosity=2)
