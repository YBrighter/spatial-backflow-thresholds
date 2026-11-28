"""Local mechanical consumer for this supported 0.1.1 subset; not a scientific or official validator."""
import base64, hashlib, json, pathlib, re
P=pathlib.Path(__file__).resolve().parent

def fail(*x):raise ValueError(x)
def pairs(xs):
    d={}
    for k,v in xs:
        if k in d:fail('duplicate',k)
        d[k]=v
    return d

def integer(s):
    n=int(s)
    if abs(n)>9007199254740991:fail('integer',s)
    return n

def load(p):
    d=json.loads(p.read_bytes().decode('utf-8'),object_pairs_hook=pairs,parse_int=integer,parse_float=fail,parse_constant=fail)
    def check(x):
        if isinstance(x,str):x.encode('utf-8')
        if isinstance(x,list):
            for z in x:check(z)
        if isinstance(x,dict):
            for k,v in x.items():check(k);check(v)
    check(d);return d

def sha(b):return hashlib.sha256(b).hexdigest()
def ni(b):return 'ni:///sha-256;'+base64.urlsafe_b64encode(hashlib.sha256(b).digest()).decode().rstrip('=')
def s(x):assert isinstance(x,str) and x.strip();return x

def run():
    d=load(P/'discovery.json');c=load(P/'catalog.json');L=c['locators'];R={}
    assert d['catalogs'][0]['path']=='catalog.json' and d['catalogs'][0]['sha256']==sha((P/'catalog.json').read_bytes())
    for k,v in L.items():
        p=P/v['path'];assert not p.is_symlink() and p.resolve().is_relative_to(P) and p.is_file();assert ni(p.read_bytes())==k
        assert v['kind'] in ['bytes','record'];assert v['path']=='objects/'+sha(p.read_bytes())
        if v['kind']=='record':R[k]=load(p)
    assert set(x.name for x in (P/'objects').iterdir())=={v['path'].split('/')[-1] for v in L.values()}
    assert len(c['entry'])==len(R)==len({e['id'] for e in c['entry']}); assert all(R[e['id']]['kind']==e['kind'] for e in c['entry']); assert set(load(P/'INDEX.json').values())==set(R)
    for k,r in R.items():
        assert set(r)=={'profile','kind','body','requires'} and r['profile']=='ans-p1/0.1.1';b=r['body'];q={x['id']:x['kind'] for x in r['requires']};assert len(q)==len(r['requires']) and all(L[x]['kind']==y for x,y in q.items())
        assert all(set(x)=={'id','kind'} for x in r['requires']); typ=r['kind']
        if typ=='asset':
            for f in ['title','scope','mediaType']:s(b[f])
            assert q[b['content']]=='bytes';src=b['source'];s(src['locator']);assert src['access']=='available';assert ni((P/src['locator']).read_bytes())==b['content']
        elif typ=='method':
            for f in ['title','scope','input','output']:s(b[f])
            assert q[b['skill']]=='bytes' and isinstance(b['capabilities'],list);[s(x) for x in b['capabilities']]
        elif typ=='view':
            assert b['mode']=='declared' and 'replay' not in b;assert q[b['policy']]=='record';snap=b['snapshot'];assert len(snap)==len(set(snap)) and all(q[x]=='record' for x in snap)
            assert len(b['states'])==len(snap) and {x['target'] for x in b['states']}==set(snap)
            for x in b['states']:assert x['state']=='candidate';s(x['reason'])
        else:fail('unsupported kind',typ)
    done=set()
    def dfs(k,stack):
        assert k not in stack
        if k in done:return
        for x in R.get(k,{}).get('requires',[]):dfs(x['id'],stack|{k})
        done.add(k)
    for k in L:dfs(k,set())
    assert sum(r['kind']=='view' for r in R.values())==1
    assert not any(r['kind']=='review' for r in R.values())
    print(f'PASS {len(R)} records, {len(L)-len(R)} byte payloads, complete declared-role closure; 1 declared candidate view, no review migration; supported local subset only.')
if __name__=='__main__':run()
