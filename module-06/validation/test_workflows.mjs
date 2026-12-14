// Offline testharnas: gewone JavaScript van Code nodes, geen n8n-runtime.
import {readFileSync,readdirSync} from 'node:fs';
import {test} from 'node:test';
import assert from 'node:assert/strict';
const base=new URL('../workflows/',import.meta.url);
const load=f=>JSON.parse(readFileSync(new URL(f,base),'utf8'));
const files=readdirSync(base).filter(x=>x.endsWith('.json')).sort();
const allowed=new Set(['manualTrigger','code','if','merge','splitInBatches','httpRequest','webhook','errorTrigger','executeWorkflowTrigger','executeWorkflow'].map(x=>'n8n-nodes-base.'+x));
const execute=(f,node,items=[])=>{
    const n=load(f).nodes.find(n=>n.name===node);
    // Alleen vertrouwde broncode uit dit lokale cursusartefact.
    return new Function('$input','$json',n.parameters.jsCode)({all:()=>items,first:()=>items[0]},items[0]?.json);
};
for(const f of files){
    test(`${f} JSON, node identifiers, edges, trigger, reachable, code syntax, fixed URLs`,()=>{
        const w=load(f);assert.equal(w.active,false);assert.equal(w.pinData&&Object.keys(w.pinData).length,0);
        assert.equal(new Set(w.nodes.map(n=>n.id)).size,w.nodes.length);
        const names=new Set(w.nodes.map(n=>n.name));assert.equal(names.size,w.nodes.length);
        for(const n of w.nodes){
            assert.ok(allowed.has(n.type));assert.ok(Array.isArray(n.position)&&n.position.length===2);assert.ok(n.typeVersion>0);
            if(n.type.endsWith('.code'))new Function('$input','$json',n.parameters.jsCode);
            if(n.type.endsWith('.httpRequest')){
                assert.match(n.parameters.url,/^http:\/\/(?:python-lab:8080|javascript-lab:8080|live-python:8090)\/|^https:\/\/api\.github\.com\//);
                assert.ok(n.parameters.options.timeout>0);
                assert.ok(!n.credentials);
                if(n.parameters.method==='POST')assert.equal(n.parameters.jsonBody,'={{ JSON.stringify($json) }}');
            }
        }
        const nodesByName=new Map(w.nodes.map(n=>[n.name,n]));const reached=new Set(),stack=[],visiting=new Set();let cyclic=false;
        const roots=w.nodes.filter(n=>/\.(manualTrigger|webhook|errorTrigger|executeWorkflowTrigger)$/.test(n.type));assert.equal(roots.length,1);
        const dfs=name=>{if(visiting.has(name)){cyclic=true;return;}if(reached.has(name))return;visiting.add(name);reached.add(name);for(const group of w.connections[name]?.main??[])for(const e of group){assert.ok(names.has(e.node));assert.equal(e.type,'main');assert.ok(Number.isInteger(e.index));dfs(e.node);}visiting.delete(name);};
        for(const [name,group] of Object.entries(w.connections)){assert.ok(names.has(name));for(const edges of group.main)for(const e of edges)assert.ok(names.has(e.node));}
        dfs(roots[0].name);assert.equal(reached.size,w.nodes.length);assert.equal(cyclic,f==='wf-01b.json');
    });
}
const item=json=>({json});
test('WF-00 sample three items',()=>assert.equal(execute('wf-00.json','Demo input').length,3));
test('WF-00 normalize valid',()=>assert.deepEqual(execute('wf-00.json','Normaliseer items',[item({question:'  RAG  '})]),[item({question:'RAG',limit:3,valid:true})]));
test('WF-00 reject empty',()=>assert.equal(execute('wf-00.json','Normaliseer items',[item({question:'  '})])[0].json.valid,false));
test('WF-00 reject invalid limit',()=>assert.equal(execute('wf-00.json','Normaliseer items',[item({question:'RAG',limit:7})])[0].json.valid,false));
test('WF-01 accepted branch',()=>assert.equal(execute('wf-01.json','Accepted',[item({valid:true})])[0].json.route,'ACCEPTED'));
test('WF-01 rejected branch',()=>assert.equal(execute('wf-01.json','Rejected',[item({valid:false})])[0].json.route,'REJECTED'));
test('WF-01B loop status summary',()=>assert.equal(execute('wf-01b.json','Loop result',[item({result:{status:'answered'},mode:'fixture'})])[0].json.status,'answered'));
const valid={result:{status:'answered',answer:'Voorbeeld.',sources:['S1']},sources:[{reference:'S1',source:'02-holidays.md'}],tokens:null,mode:'fixture'};
const rag=body=>execute('wf-03.json','Valideer RAG output',[item(body)])[0].json;
test('WF-03 source membership and factualReview flag',()=>{const r=rag(valid);assert.equal(r.structureValidated,true);assert.equal(r.factualReview,'REQUIRED');});
test('WF-03 rejects unknown source',()=>assert.throws(()=>rag({...valid,result:{...valid.result,sources:['S9']}}),/INVALID_SOURCE_REFERENCE/));
test('WF-03 rejects missing source',()=>assert.throws(()=>rag({...valid,result:{...valid.result,sources:[]}}),/MISSING_SOURCE/));
test('WF-03 rejects duplicate source',()=>assert.throws(()=>rag({...valid,result:{...valid.result,sources:['S1','S1']}}),/INVALID_SOURCE_REFERENCE/));
test('WF-03 accepts insufficient context',()=>assert.equal(rag({result:{status:'insufficient_context',answer:'Onvoldoende informatie.',sources:[]},sources:[],tokens:null}).status,'insufficient_context'));
test('WF-03 rejects source with insufficient context',()=>assert.throws(()=>rag({...valid,result:{...valid.result,status:'insufficient_context'}}),/UNEXPECTED_SOURCE/));
test('WF-08 blocked branch',()=>assert.equal(execute('wf-08.json','Blocked',[item({status:'BLOCKED'})])[0].json.nextAction,'STOP'));
test('WF-08 approved remains preview',()=>assert.equal(execute('wf-08.json','Preview only',[item({productReady:false})])[0].json.nextAction,'HUMAN_REVIEW_ONLY'));
test('WF-09 webhook maps body',()=>assert.deepEqual(execute('wf-09.json','Map body',[item({body:{question:'RAG'}})]),[item({question:'RAG'})]));
test('WF-09 rejects unexpected key',()=>assert.throws(()=>execute('wf-09.json','Map body',[item({body:{question:'RAG',admin:true}})]),/INVALID_BODY/));
test('WF-10 error record avoids original message',()=>{const r=execute('wf-10.json','Maak incident record',[item({execution:{id:123,error:{message:'do-not-copy'}},workflow:{id:'WF'}})])[0].json;assert.equal(r.status,'FAILED');assert.ok(!JSON.stringify(r).includes('do-not-copy'));});
test('WF-13 filters pull requests',()=>{const r=execute('wf-13.json','Filter pull requests',[item({number:1,title:'issue',state:'open'}),item({number:2,title:'PR',pull_request:{}})]);assert.equal(r.length,1);assert.equal(r[0].json.number,1);});
