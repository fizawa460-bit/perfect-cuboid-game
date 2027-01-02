import sys,pickle,glob,os,numpy as np
D_=sys.argv[1]; part=int(sys.argv[2]); nparts=int(sys.argv[3])
sys.argv=['x']; exec(open('/tmp/fill/qleg.py').read())
from fractions import Fraction
def chi(p): return 0 if p==2 else (1 if p%4==1 else -1)
def pf(m):
    s=set();dd=2
    while dd*dd<=m:
        while m%dd==0: s.add(dd); m//=dd
        dd+=1
    if m>1: s.add(m)
    return s
def h(f):
    if f==1: return 1
    v=Fraction(f,2)
    for pp in pf(f): v*=Fraction(pp-chi(pp),pp)
    return v
files=sorted(glob.glob(D_+'/leg_*.pkl'))[part::nparts]
N=int(os.environ.get('NCOV','1100')); fmax=max(f for f in range(1,40000) if h(f)<=N)
out=[]
for f in files:
    D=pickle.load(open(f,'rb'))
    try: res=judge_leg(None,None,D['n'],D['prof'],uq=D['uq'],odd=D['odd'])
    except Exception as e: res=None
    if res is None: out.append((f,None)); print(os.path.basename(f),'FAILED',flush=True); continue
    rr,mins=res; ok=[z for z in rr if z and z[3][0]<1e-3]
    if not ok: out.append((f,None)); print(os.path.basename(f),'no base',flush=True); continue
    ts=[canon_tau(z[1]) for z in ok]; dt=max(abs(a-b) for a in ts for b in ts) if len(ts)>1 else np.nan
    d,form=cm_dist(ts[0],fmax)
    out.append((f,dict(N=N,fmax=fmax,tau=ts[0],dtau=dt,nbase=len(ok),cmdist=d,form=form,minsep=mins,tuple=D['tuple'])))
    print(os.path.basename(f),'nbase %d dtau %.1e cmdist %.2e minsep %.1e'%(len(ok),dt,d,mins),flush=True)
pickle.dump(out,open('/tmp/fill/judgegen_%s_%d.pkl'%(os.path.basename(D_),part),'wb'))
