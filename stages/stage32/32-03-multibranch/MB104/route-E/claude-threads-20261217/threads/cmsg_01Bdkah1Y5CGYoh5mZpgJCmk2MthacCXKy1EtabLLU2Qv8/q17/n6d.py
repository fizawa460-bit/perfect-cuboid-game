import numpy as np, sys, pickle
rng=np.random.default_rng(int(sys.argv[1]))
def P(v):
    a1,a0,b0,c1,c0,d0=v
    A=np.array([1,a1,a0]);B=np.array([1,b0]);C=np.array([1,c1,c0]);D=np.array([1,d0])
    p1=np.polymul(np.polymul(np.array([1,-1]),np.polymul(np.polymul(A,A),np.polymul(A,A))),np.polymul(B,B))
    p2=np.polymul(np.polymul(np.array([1,1]),np.polymul(np.polymul(C,C),np.polymul(C,C))),np.polymul(D,D))
    return p1-p2  # length 12, coeffs z^11..z^0 ; z^11 =0
def F(v):
    p=P(v)
    e=[p[1],p[2]]  # z^10,z^9
    lam=p[3]
    if abs(lam)<1e-12: return None
    r=p[3:]/lam  # monic degree8 , coeffs z^8..z^0
    # sqrt: q=z^4+q3 z^3+...+q0
    q=np.zeros(5,complex);q[0]=1
    for k in range(1,5):
        s=r[k]-sum(q[j]*q[k-j] for j in range(1,k))
        q[k]=s/2
    rem=r-np.polymul(q,q)
    return np.array(e+list(rem[5:]))  # z^3..z^0
def res2(a1,a0,c1,c0):
    r=np.roots([1,a1,a0]);return np.prod([np.polyval([1,c1,c0],x) for x in r])
KN=[]
try:
    import pickle as _p
    KN=_p.load(open('known.pkl','rb'))
except: pass
def G(v):
    f=F(v)
    if f is None: return None
    d=res2(v[0],v[1],v[3],v[4])*(v[2]-v[5]+1e-30)
    for w in KN: d*=np.linalg.norm(v-w)
    return f/d
def J(v,h=1e-7):
    f0=G(v);n=len(v);M=np.zeros((6,n),complex)
    for j in range(n):
        w=v.copy();w[j]+=h;M[:,j]=(G(w)-f0)/h
    return M
sols=[]
for t in range(int(sys.argv[2])):
    v=(rng.normal(size=6)+1j*rng.normal(size=6))*rng.choice([0.5,1,2])
    ok=False
    for it in range(80):
        f=G(v)
        if f is None or not np.all(np.isfinite(f)): break
        if np.linalg.norm(F(v))<1e-11: ok=True;break
        try: dv=np.linalg.solve(J(v),-f)
        except: break
        if np.linalg.norm(dv)>5: dv*=5/np.linalg.norm(dv)
        v=v+dv
    if ok:
        p=P(v); lam=p[3]
        sols.append((v.copy(),lam))
pickle.dump(sols,open('s_%s.pkl'%sys.argv[1],'wb'))
print(len(sols))
