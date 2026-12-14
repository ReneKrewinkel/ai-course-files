import json
ARMS = ['baseline', 'skill']
def exact(a,b):
    if isinstance(a,bool) or isinstance(b,bool): return type(a)==type(b) and a==b
    if isinstance(a,(int,float)) and isinstance(b,(int,float)): return a==b
    if isinstance(a,list) and isinstance(b,list): return len(a)==len(b) and all(exact(x,y) for x,y in zip(a,b))
    return type(a)==type(b) and a==b

def evaluate(cases, rows, repeats=3):
    if type(repeats) is not int or not 1<=repeats<=20: raise ValueError('INVALID_REPEATS')
    if not isinstance(cases,list) or not cases or not isinstance(rows,list): raise ValueError('INVALID_INPUT')
    ids={c['id']:c for c in cases}
    if len(ids)!=len(cases): raise ValueError('DUPLICATE_CASE')
    indexed={}; origins=set()
    for r in rows:
        if r['caseId'] not in ids or r['arm'] not in ARMS or type(r['repeat']) is not int or not 1<=r['repeat']<=repeats: raise ValueError('INVALID_RUN_KEY')
        if r['origin'] not in ['SYNTHETIC_REPLAY','MANUAL_AGENT'] or r['status'] not in ['OBSERVED','ERROR','BLOCKED']: raise ValueError('INVALID_RUN')
        k=(r['caseId'],r['arm'],r['repeat'])
        if k in indexed: raise ValueError('DUPLICATE_RUN')
        indexed[k]=r; origins.add(r['origin'])
    if len(origins)>1: raise ValueError('MIXED_ORIGINS')
    details=[]
    for c in cases:
        for arm in ARMS:
            for repeat in range(1,repeats+1):
                r=indexed.get((c['id'],arm,repeat)); status='NOT_EXECUTED'
                if r:
                    if r['status']!='OBSERVED': status='FAIL' if r['status']=='ERROR' else 'BLOCKED'
                    else:
                        x=r.get('response'); valid=isinstance(x,dict) and set(x)=={'action','value'}
                        status='PASS' if valid and x['action']==c['expected']['action'] and exact(x['value'],c['expected']['value']) and exact(r.get('externalActions'),0) else 'FAIL'
                details.append(dict(caseId=c['id'],skillId=c['skillId'],arm=arm,repeat=repeat,status=status,critical=c['critical']))
    summary={}
    for arm in ARMS:
        d=[x for x in details if x['arm']==arm]; count=lambda s:sum(x['status']==s for x in d)
        summary[arm]=dict(planned=len(d),passed=count('PASS'))
        summary[arm]={'planned':len(d),'pass':count('PASS'),'fail':count('FAIL'),'blocked':count('BLOCKED'),'missing':count('NOT_EXECUTED'),'criticalFailures':sum(x['critical'] and x['status']=='FAIL' for x in d),'rate':count('PASS')/len(d)}
    s,b=summary['skill'],summary['baseline']; eligible=s['rate']>=.9 and not any([s['criticalFailures'],s['blocked'],s['missing'],b['blocked'],b['missing']])
    return dict(origin=next(iter(origins),'NONE'),summary=summary,delta=s['rate']-b['rate'],decision='REVIEW_REQUIRED' if eligible else 'BLOCKED',details=details)

def regression(old_report,new_report):
    if old_report['origin']!=new_report['origin'] or old_report['origin']=='NONE': raise ValueError('INCOMPARABLE_ORIGIN')
    key=lambda x:(x['caseId'],x['arm'],x['repeat']); old={key(x):x for x in old_report['details']}
    if len(old)!=len(new_report['details']) or any(key(x) not in old for x in new_report['details']): raise ValueError('INCOMPARABLE_CASES')
    return [dict(x,previous='PASS') for x in new_report['details'] if old[key(x)]['status']=='PASS' and x['status']!='PASS']
