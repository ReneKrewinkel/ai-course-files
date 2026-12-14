import { readFileSync } from 'node:fs';
import { createHash, timingSafeEqual } from 'node:crypto';
import { dispatch } from '../../baseline/module-05/examples/javascript/core.js';
import { chunkText } from '../../baseline/module-02/examples/javascript/chunker.js';

const read = p => JSON.parse(readFileSync(new URL(p, import.meta.url), 'utf8'));
export const documents = read('../fixtures/documents.json');
export const backlog = read('../fixtures/backlog.json');
export class LabError extends Error {
    constructor(code, status=400) { super(code); this.status=status; }
}
const fail = (code='INVALID_INPUT', status=400) => { throw new LabError(code,status); };
const obj = v => v !== null && typeof v === 'object' && !Array.isArray(v);
const text = (v,max) => typeof v === 'string' && v.trim().length>0 && [...v].length<=max;
const int = (v,min,max) => Number.isInteger(v) && v>=min && v<=max;
const check = (v, required, optional=[]) => {
    if (!obj(v) || required.some(k=>!Object.hasOwn(v,k)) || Object.keys(v).some(k=>![...required,...optional].includes(k))) fail();
};
const sha = s => createHash('sha256').update(s,'utf8').digest('hex');
const getDoc = id => {const d=documents.find(d=>d.id===id); if (!d) fail('DOCUMENT_NOT_FOUND',404); return d;};
const getIssue = id => {const i=backlog.find(i=>i.id===id); if (!i) fail('ISSUE_NOT_FOUND',404); return i;};
const stop = new Set('de het een van in ik is wat hoeveel welke wie waar hoe voor op met zijn wordt en krijg krijgt heeft hebben over aan bij naar per mag er te dit dat mijn'.split(' '));
const terms = s => new Set((s.toLowerCase().match(/[\p{L}\p{N}]+/gu)??[]).filter(w=>!stop.has(w)));
export const normalize = body => {
    check(body,['question'],['limit']);
    const limit=body.limit??3;
    if (!text(body.question,1000) || !int(limit,1,6) || (Object.hasOwn(body,'limit')&&body.limit===null)) fail();
    return {question:body.question.trim(),limit};
};
export const analyzeIssue = body => {
    check(body,['issueId']);
    const issue=getIssue(body.issueId);
    return {issueId:issue.id,title:issue.title,requirements:issue.requirements,dependencies:issue.dependencies,
        openQuestions:issue.openQuestions,acceptance:issue.acceptance,deliverable:issue.deliverable,
        productTests:issue.productTests,baselineStatus:issue.status,ready:false,
        blockers:['BASELINE_NOT_APPROVED',...issue.dependencies.map(d=>'DEPENDENCY:'+d),...issue.openQuestions.map(q=>'OPEN_QUESTION:'+q)],mode:'fixture'};
};
const safeEqual=(a,b)=>{if(typeof a!=='string'||typeof b!=='string')return false;const x=Buffer.from(a),y=Buffer.from(b);return x.length===y.length&&timingSafeEqual(x,y);};
export const createLab = ({reviewToken='',clock=()=>Date.now()/1000}={}) => {
    const index=new Map(documents.map(d=>[d.id,{revision:1,text:d.text,chunks:chunkText(d.text,500,100)}]));
    const receipts=new Map();
    const proposals=new Map();
    let nextProposal=1;
    const proposalView=p=>({...p,mode:'fixture'});
    const getProposal=(id,digest)=>{
        const p=proposals.get(id);
        if(!p) fail('PROPOSAL_NOT_FOUND',404);
        if(!safeEqual(digest,p.digest)) fail('DIGEST_MISMATCH',409);
        if(p.state==='pending'&&clock()>=p.expiresAt) p.state='expired';
        return p;
    };
    return async (route,body,headers={})=>{
        switch(route){
        case '/normalize': return normalize(body);
        case '/index': {
            check(body,['documentId','revision','text','requestId']);
            const d=getDoc(body.documentId);
            if(!int(body.revision,1,100)||!text(body.text,3000)||typeof body.requestId!=='string'||!/^[A-Za-z0-9_-]{1,80}$/.test(body.requestId)) fail();
            const digest=sha(JSON.stringify([d.id,body.revision,body.text]));
            const old=receipts.get(body.requestId);
            if(old){if(old.digest!==digest)fail('IDEMPOTENCY_CONFLICT',409);return {...old.result,replayed:true};}
            if(receipts.size>=500) fail('LAB_CAPACITY',409);
            const current=index.get(d.id);
            if(body.revision<current.revision)fail('STALE_REVISION',409);
            if(body.revision===current.revision&&body.text!==current.text)fail('REVISION_CONFLICT',409);
            const chunks=chunkText(body.text,500,100);
            index.set(d.id,{revision:body.revision,text:body.text,chunks});
            const result={documentId:d.id,source:d.source,revision:body.revision,chunks:chunks.length,status:'indexed',requestId:body.requestId,replayed:false,mode:'fixture'};
            receipts.set(body.requestId,{digest,result});return result;
        }
        case '/rag': {
            const {question,limit}=normalize(body);
            const q=terms(question);
            const hits=[];
            for(const d of documents){const active=index.get(d.id);active.chunks.forEach((s,i)=>{
                const w=terms(s);const score=[...q].filter(t=>w.has(t)).length;
                if(score)hits.push({documentId:d.id,source:d.source,revision:active.revision,chunk:i+1,text:s,score});
            });}
            hits.sort((a,b)=>b.score-a.score||a.documentId.localeCompare(b.documentId)||a.chunk-b.chunk);
            const sources=hits.slice(0,limit).map((h,i)=>({...h,reference:`S${i+1}`}));
            const result=sources.length?{status:'answered',answer:sources[0].text,sources:['S1']}:{status:'insufficient_context',answer:'Onvoldoende informatie.',sources:[]};
            return {result,sources,tokens:null,mode:'fixture-extractive'};
        }
        case '/mcp-preview': {
            check(body,['name','arguments']);
            try{return {result:await dispatch(body.name,body.arguments),mode:'direct-core-not-mcp'};}
            catch{fail('INVALID_TOOL_ARGUMENTS');}
            break;
        }
        case '/issue': return analyzeIssue(body);
        case '/propose': {
            const issue=analyzeIssue(body);
            if(proposals.size>=200)fail('LAB_CAPACITY',409);
            const digest=sha(issue.issueId+'\n'+issue.title+'\n'+issue.deliverable+'\n'+JSON.stringify(issue.acceptance));
            const p={proposalId:'P-'+String(nextProposal++).padStart(4,'0'),digest,issueId:issue.issueId,scope:'REVIEW_DEMO_PLAN_ONLY',state:'pending',expiresAt:Math.floor(clock())+600};
            proposals.set(p.proposalId,p);return proposalView(p);
        }
        case '/approval': {
            check(body,['proposalId','digest','decision']);
            if(!reviewToken||!safeEqual(headers['x-review-token'],reviewToken))fail('REVIEW_FORBIDDEN',403);
            if(!['approve','reject'].includes(body.decision))fail();
            const p=getProposal(body.proposalId,body.digest);
            const target=body.decision==='approve'?'approved':'rejected';
            if(p.state==='pending')p.state=target;
            else if(p.state!==target)fail('DECISION_NOT_ALLOWED',409);
            return proposalView(p);
        }
        case '/approval-status': {
            check(body,['proposalId','digest']);return proposalView(getProposal(body.proposalId,body.digest));
        }
        case '/docs': {
            const i=analyzeIssue(body);
            const markdown=`# ${i.issueId} — ${i.title}\n\nStatus: PROPOSED — concept, niet geïmplementeerd.\n\n## Requirements\n${i.requirements.map(x=>'- '+x).join('\n')}\n\n## Acceptatiecriteria\n${i.acceptance.map(x=>'- [ ] '+x).join('\n')}\n\n## Geplande tests\n${i.productTests.map(x=>'- '+x+': NOT EXECUTED').join('\n')}\n\n## Evidence\nGeen productbewijs beschikbaar.\n`;
            return {issueId:i.issueId,status:'DRAFT',markdown,mode:'fixture-template'};
        }
        case '/orchestrate': {
            check(body,['issueId','proposalId','digest']);
            const i=analyzeIssue({issueId:body.issueId});
            const p=getProposal(body.proposalId,body.digest);
            if(p.issueId!==i.issueId)fail('PROPOSAL_SCOPE_MISMATCH',409);
            return {issueId:i.issueId,status:p.state==='approved'?'DEMO_PLAN_ONLY':'BLOCKED',reviewState:p.state,
                blockers:i.blockers,plan:p.state==='approved'?['Review requirements','Load approved skills in module 07–10','Plan validation','Request implementation approval']:[],productReady:false,evidence:[],mode:'fixture'};
        }
        case '/fail': {
            check(body,['status']);if(![429,503].includes(body.status))fail();fail('SIMULATED_UPSTREAM',body.status);break;
        }
        default: fail('ROUTE_NOT_FOUND',404);
        }
    };
};
