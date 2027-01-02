# Build all decomposable degree-6 covers F = G o H (deg G = 3, deg H = 2) of type [1,2,1,2,2,2]
# (B = [0, inf, 1, -1, i, -i] for c = 0..5). Structure (proof in fork_gap624d.md): G has simple critical
# values exactly inf, -1, i, -i; H has its two critical values h1 in G^-1(0), h2 in G^-1(1).
# Normalisation of G: G = P(x)/x, P monic cubic (critical point over inf at x=inf, other inf-preimage at 0).
import numpy as np, pickle, sys
rng=np.random.default_rng(1)
V=[-1,1j,-1j]
def eqs(u):
    p2,p1,p0,r1,r2,r3=u; r=[r1,r2,r3]
    f=[2*x**3+p2*x**2-p0 for x in r]+[(x**3+p2*x**2+p1*x+p0)/x-v for x,v in zip(r,V)]
    return np.array(f)
def jac(u,h=1e-7):
    f0=eqs(u); J=np.zeros((6,6),complex)
    for k in range(6):
        e=np.zeros(6,complex); e[k]=h; J[:,k]=(eqs(u+e)-f0)/h
    return J
sols=[]
for trial in range(4000):
    u=(rng.normal(size=6)+1j*rng.normal(size=6))*1.5
    ok=False
    for it in range(80):
        f=eqs(u)
        if not np.all(np.isfinite(f)): break
        if np.max(np.abs(f))<1e-13: ok=True; break
        try: u=u-np.linalg.solve(jac(u),f)
        except Exception: break
    if not ok: continue
    p2,p1,p0,r1,r2,r3=u
    if abs(p0)<1e-6 or min(abs(r1-r2),abs(r1-r3),abs(r2-r3))<1e-6: continue
    key=(p2,p1,p0)
    if all(max(abs(p2-a),abs(p1-b),abs(p0-c))>1e-8 for a,b,c,*_ in sols): sols.append((p2,p1,p0,r1,r2,r3))
print('G solutions (with x->-x symmetry)',len(sols))
# mod x -> -x : (p2,p1,p0)->(-p2,p1,-p0)
cls=[]
for s in sols:
    p2,p1,p0=s[:3]
    if all(max(abs(-p2-a[0]),abs(p1-a[1]),abs(-p0-a[2]))>1e-8 for a in cls): cls.append(s)
print('G classes',len(cls))
Bv=[0,np.inf,1,-1,1j,-1j]
out=[]
y0=0.31+0.47j   # source Mobius Y = 1/(y - y0) to keep all points finite
def Yof(y): return 0j if y==np.inf else 1/(y-y0)
for (p2,p1,p0,r1,r2,r3) in cls:
    P=np.array([1,p2,p1,p0]); r=[r1,r2,r3]
    Z0=np.roots(P); Z1=np.roots(P-np.array([0,0,1,0]))
    t=[-p0/x**2 for x in r]
    for a in range(3):
        for b in range(3):
            h1=Z0[a]; h2=Z1[b]
            def Hinv(x):
                if x==np.inf: s=-1+0j
                else: s=(x-h1)/(h2-x)
                q=np.sqrt(s); return [q,-q]
            pts={c:([],[]) for c in range(6)}   # (double, simple)
            pts[0][0].append(0j); [pts[0][1].extend(Hinv(Z0[k])) for k in range(3) if k!=a]
            pts[2][0].append(np.inf); [pts[2][1].extend(Hinv(Z1[k])) for k in range(3) if k!=b]
            pts[1][0].extend(Hinv(np.inf)); pts[1][1].extend(Hinv(0j))
            for j,c in enumerate((3,4,5)):
                pts[c][0].extend(Hinv(r[j])); pts[c][1].extend(Hinv(t[j]))
            # numerical check F = G o H at the points
            def F(y):
                if y==np.inf: x=h2
                else:
                    s=y*y; x=(h1+h2*s)/(1+s) if abs(1+s)>1e-300 else np.inf
                if x==np.inf: return np.inf
                return (x**3+p2*x**2+p1*x+p0)/x if x!=0 else np.inf
            err=0
            for c in range(6):
                for y in pts[c][0]+pts[c][1]:
                    fy=F(y)
                    if Bv[c]==np.inf: err=max(err,0 if (fy==np.inf or abs(fy)>1e8) else 1)
                    else: err=max(err,abs(fy-Bv[c]) if fy!=np.inf else 1)
            z=[]
            for c in range(6): z+= [Yof(y) for y in pts[c][0]]+[Yof(y) for y in pts[c][1]]
            out.append(np.array(z,complex))
            assert err<1e-8, err
print('decomposable point configurations',len(out))
d=pickle.load(open('/tmp/gg2/fork_gap624c_data/init_121222.pkl','rb'))
assert len(out[0])==len(d['labs'])
new=dict(d); new['sols']=list(d['sols'])+out
pickle.dump(new,open('/tmp/gg2/fork_gap624d_data/in_121222.pkl','wb'))
pickle.dump(dict(Gcls=cls,decomp=out),open('/tmp/gg2/fork_gap624d_data/decomp_121222.pkl','wb'))
print('wrote',len(new['sols']))
