"""Build new release-candidate record objects; no old NI is rewritten or imported."""
import pathlib,json,hashlib,base64
P=pathlib.Path(__file__).resolve().parent
O=P/'objects'; O.mkdir(exist_ok=True)
L={}; entries=[]; index={}
def enc(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf-8')
def save(p,v):(P/p).write_bytes(enc(v))
def sha(b):return hashlib.sha256(b).hexdigest()
def object_(raw,kind):
 h=sha(raw); n='ni:///sha-256;'+base64.urlsafe_b64encode(bytes.fromhex(h)).decode().rstrip('='); f=O/h
 if f.exists():assert f.read_bytes()==raw
 else:f.write_bytes(raw)
 if n in L:assert L[n]['kind']==kind
 L[n]={'path':'objects/'+h,'kind':kind};return n
def byt(p):return object_((P/p).read_bytes(),'bytes')
def rec(name,kind,b,deps):
 n=object_(enc({'profile':'ans-p1/0.1.1','kind':kind,'body':b,'requires':[{'id':x,'kind':L[x]['kind']} for x in dict.fromkeys(deps)]}),'record');entries.append({'id':n,'kind':kind,'name':name,'title':b.get('title',name)});index[name]=n;return n
def asset(name,title,scope,p,deps=(),media='text/markdown'):
 b=byt(p);return rec(name,'asset',{'title':title,'scope':scope,'content':b,'mediaType':media,'source':{'locator':p,'access':'available'}},[b,*deps])
source=asset('provenance','Sources, contribution and known limitations','Historical attribution; not a new literature audit or public historical review closure','PROVENANCE.md',[byt('history-index.json')])
rights=asset('rights','Rights and release boundary','Private candidate; licensing not authorized','RIGHTS.md')
math=asset('manuscript','Spatial backflow: full mathematical candidate','Fixed 0<a<b, scalar and scoped positive-mu lossless TE; M2/G2/L2/certificate/truncation; no experimental or priority conclusion','manuscript/MATHEMATICS.md',[source,rights])
code=byt('evidence/reproduce.py'); skill=byt('SKILL.md')
method=rec('reproduction-method','method',{'title':'Repeat inherited rational certificates','scope':'Fixed two rational brackets and three Gaussian rectangles; proof criterion required; Python standard library','skill':skill,'capabilities':['exact rational polynomial integration and residual bounds','alternating Taylor bounds'],'input':'fixed reviewed rational parameters from the manuscript','output':'four exact signs and enclosures and negative witness'},[skill,code,math])
run=asset('reproduction-evidence','P11 actual packaging reproduction log','Four exact sign/enclosure tests and one Gaussian witness; no new scientific review','evidence/run.log',[method,code,math], 'text/plain')
receipt=asset('work-receipt','Editorial assembly receipt','Actual role, activities and boundaries; cost unknown','WORK-RECEIPT.json',[math,source,rights,run], 'application/json')
policy=asset('candidate-policy','Local declaration of pending adoption','Not a replayable evaluator; no adoption','POLICY.md',[rights])
# Individual precise entry points bind the full mathematical manuscript rather than invent separate proofs.
claims=[('M2','Corrected positive-band scalar and ideal TE model','Section 1: 0<a<b<infinity; normalized nonnegative L1 flux weight; mu>0, homogeneous isotropic lossless y-invariant TE, k>b, positive longitudinal branch; inertia but not eigenvalues under power normalization.'),('G2','Analytic response infinite negative index and Gaussian witness','Section 2: fixed separated band, nonzero nonnegative window with exponential moment; Gaussian monochromatic tests iff sigma*a>=1/2, strictly negative three-band witness and nonsharp bounds.'),('L2','Ordinary Lorentzian unique critical width','Section 3: sigma>0, unique sigma_c in (0,1/(2a)); one negative eigenvalue below, strictly positive quadratic form at/above, no zero eigenvector or positive gap; squared response necessary condition only.'),('root-certificate','Two strict rational critical-root enclosures','Section 4: exact rational residual criterion and two fixed brackets with width 10^-20, no floating-point signs.'),('truncation','Finite truncation singular inertia and explicit norm bound','Section 5: sigma>=sigma_c, every finite T>0; infinitely many negatives with norm bound D min(2 tau,tau/(1-tau)); nonsharp, not a detectability claim.')]
for k,title,scope in claims:
 f='claims/'+k+'.md'; (P/'claims').mkdir(exist_ok=True); (P/f).write_text('# '+title+'\n\n'+scope+'\n\nSee manuscript/MATHEMATICS.md for full hypotheses, theorem and proof. See PROVENANCE.md for exact historical contribution and evidence boundaries. Newly registered editorial asset, no independent review of this NI.\n')
 asset(k,title,scope,f,[math,source,*([run] if k in ['G2','root-certificate'] else [])])
snap=[index[k] for k,_,_ in claims]; rec('candidate-view','view',{'policy':policy,'snapshot':snap,'states':[{'target':n,'state':'candidate','reason':'New editorial NI; adoption and public release not authorized; historical review is not transferred.'} for n in snap],'mode':'declared'},[policy,*snap])
save('INDEX.json',index); save('catalog.json',{'entry':entries,'locators':L});save('discovery.json',{'layout':'ans-local-discovery/0.1','catalogs':[{'path':'catalog.json','sha256':sha((P/'catalog.json').read_bytes()),'purpose':'New self-contained editorial candidate, no old private closure'}]})
