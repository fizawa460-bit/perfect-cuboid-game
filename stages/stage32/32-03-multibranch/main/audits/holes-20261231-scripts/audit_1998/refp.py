# Recompute the Mobius-invariant fingerprints of all 628 CSV legs and dedupe ORDER-INDEPENDENTLY
# (multiset matching), to detect duplicates left by the rounding-based sort in fpx/dedupe.
import numpy as np, sys, pickle, os, itertools, csv, time, collections
sys.path.insert(0,'/tmp/hole/audit_1998')
import refine as RF
G='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10'
PAIRS=[(0,1),(2,3),(4,5)]
def jl(a,b,c,dd):
    l=((a-c)*(b-dd))/((a-dd)*(b-c)); return 256*(l*l-l+1)**3/(l*l*(l-1)**2)
R=list(csv.DictReader(open('legs.csv')))
cache={}; FP=[]
t0=time.time()
for r in R:
    fn=r['source']; ci=int(r['index'])
    path=os.path.join(G,fn) if fn!='run10t' else os.path.join(os.path.dirname(G),'run10t_'+r['shape'],'c6_'+r['shape']+'.pkl')
    if path not in cache: cache[path]=pickle.load(open(path,'rb'))
    d=cache[path]
    if ci>=len(d['covers']): print('OUT OF RANGE',r['shape'],fn,ci); continue
    n=d['n']; prof=d['prof']
    pr=[p for p in PAIRS if prof[p[0]]+prof[p[1]]==1][0]; others=[y for y in range(6) if y not in pr]
    x,an,au=d['covers'][ci]; crit=[];ysl=[]
    for y in range(6):
        for c in an[y][1]: crit.append(c); ysl.append(y)
    a_,b_,cr_,rs_=RF.refine(x,crit,ysl,n)
    W=[RF.polish_root(a_,b_,y,z) for y in others for z in an[y][0]]
    ydb=pr[0] if an[pr[0]][1] else pr[1]; kd=[k for k in range(len(ysl)) if ysl[k]==ydb][0]
    dd=cr_[kd]
    j15=np.array([jl(*s) for s in itertools.combinations(W,4)]); j20=np.array([jl(dd,*s) for s in itertools.combinations(W,3)])
    FP.append((r['shape'],ci,j15,j20))
print('time',time.time()-t0,flush=True)
def mset_eq(a,b,tol=1e-6):
    used=[False]*len(b)
    for x in a:
        best=None
        for k,y in enumerate(b):
            if not used[k] and abs(x-y)<=tol*(1+abs(y)): best=k; break
        if best is None: return False
        used[best]=True
    return True
by=collections.defaultdict(list)
for f in FP: by[f[0]].append(f)
tot=0
for sh,L in sorted(by.items()):
    reps=[]
    dups=[]
    for f in L:
        hit=None
        for g in reps:
            if mset_eq(f[2],g[2]) and mset_eq(f[3],g[3]): hit=g; break
        if hit: dups.append((f[1],hit[1]))
        else: reps.append(f)
    tot+=len(reps)
    print(sh,'csv rows',len(L),'distinct (order-free)',len(reps),'dups',dups)
print('total distinct',tot)
