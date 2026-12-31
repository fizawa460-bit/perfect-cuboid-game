import numpy as np, sys, pickle, os, math
from fractions import Fraction
sys.path.insert(0,'/tmp/g2')
import periods as PP, paths, refine as RF
R1,R2=0.3137+0.2718j,-0.5772+1.4142j
def fdist(x, maxden=1000):
    f=Fraction(x).limit_denominator(maxden); return abs(float(f)-x), f
def reduce_tau(t):
    if t.imag<0: t=-t
    for _ in range(200):
        t=t-round(t.real)
        if abs(t)<1-1e-12: t=-1/t
        else: break
    return t
def judge(W,d):
    per,mind=paths.all_periods(W,[np.array([1.0,-d]),np.array([1.0])])
    p1,p2=per[:,0],per[:,1]
    lc=PP.lattice_rank2_coords(p1, tol=1e-7)
    if lc is None: return None
    co,(b1,b2)=lc; tau1=b2/b1
    e1=max(fdist(tau1.real,100)[0],fdist(tau1.imag,100)[0])
    ker=PP.rat_kernel([[c[0] for c in co],[c[1] for c in co]])
    z=[sum(k*p for k,p in zip(kv,p2)) for kv in ker]; z=[v for v in z if abs(v)>1e-6*max(abs(p2))]
    z1=max(z,key=abs)
    z2=max(z,key=lambda v: abs((v/z1).imag)*abs(v))
    t=reduce_tau(z2/z1)
    s=max(fdist(t.real)[0],fdist(t.imag)[0])
    # also worst ratio among all kernel periods
    sr=max(max(fdist((v/z1).real)[0],fdist((v/z1).imag)[0]) for v in z)
    return dict(e1=e1,s=s,sr=sr,mind=mind,tau=t)
out=[]
for fn in sys.argv[2:]:
    d=pickle.load(open(fn,'rb')); n=d['n']
    for ci,(x,an,au) in enumerate(d['covers']):
        crit=[];ys=[]
        for y in range(6):
            for c in an[y][1]: crit.append(c); ys.append(y)
        try:
            a_,b_,cr_,rs_=RF.refine(x,crit,ys,n)
            mobL=lambda z: complex((z-R1)/(z-R2))
            W=np.array([mobL(RF.polish_root(a_,b_,y,z)) for y in [2,3,4,5] for z in an[y][0]])
            kd=[k for k in range(len(ys)) if ys[k]==(0 if an[0][1] else 1)][0]
            r=judge(W,mobL(cr_[kd]))
        except Exception as e: r=None
        out.append((os.path.basename(fn),ci,r))
pickle.dump(out,open(sys.argv[1],'wb'))
ok=[o for o in out if o[2]]
print(len(out),'judged',len(ok),'min s',min(o[2]['s'] for o in ok),'max e1',max(o[2]['e1'] for o in ok))
bad=[o for o in ok if o[2]['s']<1e-6 or o[2]['s']<1e3*o[2]['e1']]
print('uncertified',len(bad)); [print(b) for b in bad[:10]]
