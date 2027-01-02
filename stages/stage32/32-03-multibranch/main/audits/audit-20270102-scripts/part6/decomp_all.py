# Audit: build every decomposable degree-6 cover F = tau^{-1} o G' o H (deg G' = 3, deg H = 2, all critical points of F
# simple) of a given type, for seeding the certification (numerical here; certall2/certall4 certify and deduplicate).
# Structure: G = tau^{-1} o G' has 4 simple critical values W; H(y) = (h1 + h2 y^2)/(1 + y^2) has critical values h1, h2
# (y = 0, inf) which must be non-critical points of G; a = G(h1), b = G(h2). The double points of F over c number
# 2*[c in W] + [c = a] + [c = b]. G' = P(x)/x (P monic cubic) has its double point over inf at x = inf.
# usage: python3 decomp_all.py INIT.pkl OUT.pkl
import numpy as np, pickle, sys, itertools
rng=np.random.default_rng(7); INF=np.inf
Bv=[0,INF,1,-1,1j,-1j]
d=pickle.load(open(sys.argv[1],'rb')); tt=d['tt']; labs=d['labs']; mults=d['mults']
nd=[sum(1 for x in tt[c] if x==2) for c in range(6)]
def mobv(M,z):
    a,b,c,dd=M
    if z==INF: return INF if c==0 else a/c
    den=c*z+dd
    return INF if den==0 else (a*z+b)/den
def solveG(V):
    def eqs(u):
        p2,p1,p0,r1,r2,r3=u; r=[r1,r2,r3]
        return np.array([2*x**3+p2*x**2-p0 for x in r]+[(x**3+p2*x**2+p1*x+p0)/x-v for x,v in zip(r,V)])
    def jac(u,h=1e-7):
        f0=eqs(u); J=np.zeros((6,6),complex)
        for k in range(6):
            e=np.zeros(6,complex); e[k]=h; J[:,k]=(eqs(u+e)-f0)/h
        return J
    sols=[]
    for trial in range(6000):
        u=(rng.normal(size=6)+1j*rng.normal(size=6))*1.5; ok=False
        for it in range(80):
            f=eqs(u)
            if not np.all(np.isfinite(f)): break
            if np.max(np.abs(f))<1e-13: ok=True; break
            try: u=u-np.linalg.solve(jac(u),f)
            except Exception: break
        if not ok: continue
        p2,p1,p0,r1,r2,r3=u
        if abs(p0)<1e-6 or min(abs(r1-r2),abs(r1-r3),abs(r2-r3))<1e-6: continue
        if all(max(abs(p2-a),abs(p1-b),abs(p0-c))>1e-8 for a,b,c,*_ in sols): sols.append((p2,p1,p0,r1,r2,r3))
    cls=[]
    for s in sols:
        if all(max(abs(-s[0]-a[0]),abs(s[1]-a[1]),abs(-s[2]-a[2]))>1e-8 for a in cls): cls.append(s)
    return cls
y0=0.31+0.47j
def Yof(y): return 0j if y==INF else 1/(y-y0)
out=[]; info=[]
for W in itertools.combinations(range(6),4):
    rest=[nd[c]-2*(c in W) for c in range(6)]
    if min(rest)<0 or sum(rest)!=2: continue
    ab=[c for c in range(6) for _ in range(rest[c])]; a,b=ab
    ws=1 if (1 in W and 1 not in (a,b)) else [c for c in W if c not in (a,b)][0]
    tau=(1,0,0,1) if ws==1 else (0,1,1,-Bv[ws])
    Wf=[c for c in W if c!=ws]; V=[mobv(tau,Bv[c]) for c in Wf]
    cls=solveG(V); cnt0=len(out)
    for (p2,p1,p0,r1,r2,r3) in cls:
        P=np.array([1,p2,p1,p0],complex); r=[r1,r2,r3]
        def xpre(c):   # list of (x, G-multiplicity) over value c
            v=mobv(tau,Bv[c])
            if v==INF: return [(INF,2),(0j,1)]
            if c in Wf: j=Wf.index(c); return [(r[j],2),(-p0/r[j]**2,1)]
            return [(x,1) for x in np.roots(P-np.array([0,0,v,0]))]
        simp=lambda c:[x for x,k in xpre(c) if k==1]
        pairs=[(x1,x2) for x1 in simp(a) for x2 in simp(b)] if a!=b else list(itertools.combinations(simp(a),2))
        for h1,h2 in pairs:
            def Hinv(x):
                s=-1+0j if x==INF else (x-h1)/(h2-x); q=np.sqrt(s); return [q,-q]
            fib={c:([],[]) for c in range(6)}
            for c in range(6):
                for x,k in xpre(c):
                    if k==2: fib[c][0].extend(Hinv(x))
                    elif x==h1: fib[c][0].append(0j)
                    elif x==h2: fib[c][0].append(INF)
                    else: fib[c][1].extend(Hinv(x))
            def F(y):
                x=h2 if y==INF else ((h1+h2*y*y)/(1+y*y) if abs(1+y*y)>1e-300 else INF)
                g=INF if (x==INF or x==0) else (x**3+p2*x**2+p1*x+p0)/x
                if ws==1: return g
                return Bv[ws] if g==INF else (INF if g==0 else Bv[ws]+1/g)
            err=0
            for c in range(6):
                for y in fib[c][0]+fib[c][1]:
                    fy=F(y); v=Bv[c]
                    e=(0 if (fy==INF or abs(fy)>1e7) else 1) if v==INF else (1 if fy==INF else abs(fy-v))
                    err=max(err,e)
            assert err<1e-7,(W,a,b,err)
            used={c:[0,0] for c in range(6)}; z=[]
            for c,k in zip(labs,mults):
                i=0 if k==2 else 1; lst=fib[c][i]; z.append(Yof(lst[used[c][i]])); used[c][i]+=1
            assert all(used[c][0]==len(fib[c][0]) and used[c][1]==len(fib[c][1]) for c in range(6)),(W,a,b)
            out.append(np.array(z,complex))
    info.append((W,(a,b),len(cls),len(out)-cnt0))
print('tt',[n for n in nd],'choices (W,(a,b),G classes,configs):',info,'decomposable configurations',len(out))
new=dict(d); new['sols']=list(d['sols'])+out
pickle.dump(new,open(sys.argv[2],'wb'))
