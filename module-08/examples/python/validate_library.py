from pathlib import Path
import hashlib
import json
import re
import sys
from lab import check_skill,check_graph

root=Path(__file__).resolve().parents[2]
def read(p): return (root/p).read_text(encoding='utf-8')
def load(p): return json.loads(read(p))
def sha(p): return hashlib.sha256((root/p).read_bytes()).hexdigest()

def main():
    catalog=load('reference/skill-library.json');schema=load('reference/skill-contract.schema.json')
    baseline=load('baseline/module-07/reference/skills.json');matrix=load('baseline/module-07/reference/skill-matrix.json')
    issues={i['id'] for i in load('baseline/module-04/reference/backlog.json')};reqs={i['id'] for i in load('baseline/module-03/reference/requirements.json')}
    ids={c['id'] for c in catalog};errors=check_graph(catalog);results=[]
    if len(catalog)!=len(baseline) or any(s['id'] not in ids for s in baseline):errors.append('BASELINE_IDS')
    for rec in catalog:
        p=f"skills/{rec['name']}/SKILL.md";c=f"skills/{rec['name']}/assets/contract.json"
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',rec['name']) or p!=rec['path'] or c!=rec['contract']:
            errors.append(rec['id']+':PATH');continue
        try:
            raw=read(p);contract=load(c);base=next((s for s in baseline if s['id']==rec['id']),None)
            errs=check_skill(raw,contract,rec['name'],schema)
            if not base or base['dependencies']!=contract['dependencies'] or any(rec[k]!=contract[k] for k in ('id','dependencies','status','scope','version')):errs.append('BASELINE_CONTRACT')
            if sha(p)!=rec['skillSha256'] or sha(c)!=rec['contractSha256']:errs.append('REVISION_DIGEST')
            if any(i not in issues for i in contract['traceability']['directIssueIds']) or any(i not in reqs for i in contract['traceability']['requirementIds']):errs.append('TRACEABILITY')
            actual=[m['issueId'] for m in matrix if rec['id'] in m['skills']]
            if actual!=contract['traceability']['directIssueIds']:errs.append('ISSUE_MAPPING')
            basepath=(root/p).parent.resolve()
            for link in re.findall(r'\[[^\]\n]+\]\(([^)\s]+)\)',raw):
                target=(basepath/link).resolve()
                if not target.is_relative_to(basepath):errs.append('RESOURCE_OUTSIDE_SKILL');continue
                if not target.is_file():errs.append('RESOURCE_MISSING:'+link)
            results.append({'id':rec['id'],'errors':sorted(errs)})
        except (OSError,ValueError,KeyError,TypeError) as exc:results.append({'id':rec['id'],'errors':['READ_OR_PARSE:'+type(exc).__name__]})
    for row in matrix:
        for id_ in row['skills']:
            if id_ not in ids:errors.append(row['issueId']+':UNKNOWN_SKILL')
    ok=not errors and len(results)==len(catalog) and all(not x['errors'] for x in results)
    print(json.dumps({'status':'STRUCTURE_VALID' if ok else 'BLOCKED','skills':len(results),'issues':len(matrix),'errors':errors,'results':results},indent=2,ensure_ascii=False))
    return 0 if ok else 1
if __name__=='__main__':sys.exit(main())
