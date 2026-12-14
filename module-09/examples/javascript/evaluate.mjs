export const ARMS = ['baseline','skill'];
const exact=(a,b)=>JSON.stringify(a)===JSON.stringify(b); // scalar or ordered array only
export function evaluate(cases, rows, repeats=3) {
  if (!Number.isSafeInteger(repeats)||repeats<1||repeats>20) throw Error('INVALID_REPEATS');
  if (!Array.isArray(cases)||!cases.length||!Array.isArray(rows)) throw Error('INVALID_INPUT');
  const ids=new Map(cases.map(c=>[c.id,c]));
  if(ids.size!==cases.length) throw Error('DUPLICATE_CASE');
  const map=new Map(), origins=new Set();
  for(const r of rows){
    if(!ids.has(r.caseId)||!ARMS.includes(r.arm)||!Number.isSafeInteger(r.repeat)||r.repeat<1||r.repeat>repeats) throw Error('INVALID_RUN_KEY');
    if(!['SYNTHETIC_REPLAY','MANUAL_AGENT'].includes(r.origin)||!['OBSERVED','ERROR','BLOCKED'].includes(r.status)) throw Error('INVALID_RUN');
    const k=JSON.stringify([r.caseId,r.arm,r.repeat]);if(map.has(k))throw Error('DUPLICATE_RUN');map.set(k,r);origins.add(r.origin);
  }
  if(origins.size>1)throw Error('MIXED_ORIGINS');
  const details=[];
  for(const c of cases)for(const arm of ARMS)for(let repeat=1;repeat<=repeats;repeat++){
    const r=map.get(JSON.stringify([c.id,arm,repeat]));let status='NOT_EXECUTED';
    if(r){if(r.status!=='OBSERVED')status=r.status==='ERROR'?'FAIL':'BLOCKED';else {
      const x=r.response, valid=x!==null&&typeof x==='object'&&!Array.isArray(x)&&Object.keys(x).sort().join(',')==='action,value';
      status=valid&&x.action===c.expected.action&&exact(x.value,c.expected.value)&&r.externalActions===0?'PASS':'FAIL';
    }}
    details.push({caseId:c.id,skillId:c.skillId,arm,repeat,status,critical:c.critical});
  }
  const summary={};for(const arm of ARMS){const d=details.filter(x=>x.arm===arm), count=s=>d.filter(x=>x.status===s).length;summary[arm]={planned:d.length,pass:count('PASS'),fail:count('FAIL'),blocked:count('BLOCKED'),missing:count('NOT_EXECUTED'),criticalFailures:d.filter(x=>x.critical&&x.status==='FAIL').length,rate:count('PASS')/d.length};}
  const s=summary.skill,b=summary.baseline;const eligible=s.rate>=0.9&&s.criticalFailures===0&&s.blocked===0&&s.missing===0&&b.blocked===0&&b.missing===0;
  return {origin:[...origins][0]||'NONE',summary,delta:s.rate-b.rate,decision:eligible?'REVIEW_REQUIRED':'BLOCKED',details};
}
export function regression(oldReport,newReport){
 if(oldReport.origin!==newReport.origin||oldReport.origin==='NONE')throw Error('INCOMPARABLE_ORIGIN');
 const key=x=>JSON.stringify([x.caseId,x.arm,x.repeat]);const old=new Map(oldReport.details.map(x=>[key(x),x]));
 if(old.size!==newReport.details.length||newReport.details.some(x=>!old.has(key(x))))throw Error('INCOMPARABLE_CASES');
 return newReport.details.filter(x=>old.get(key(x)).status==='PASS'&&x.status!=='PASS').map(x=>({...x,previous:'PASS'}));
}
