import numpy as np, sys, pickle
p=int(sys.argv[1]); seed=int(sys.argv[2]); N=int(sys.argv[3])
k=(p-3)//4; n=2*k+2
rng=np.random.default_rng(seed)
def pm(a,b): return np.polymul(a,b)
def RHS(v):
    kap=v[0]; P=np.r_[1,v[1:k+1]]; E=np.r_[1,v[k+1:2*k+1]]; F=np.array([1,v[2*k+1]])
    E2=pm(E,E);E4=pm(E2,E2);P2=pm(P,P);P4=pm(P2,P2)
    R=kap*pm(pm([1,-1],E4),pm(F,F))
    R=R.astype(complex); R[-len(P4):]-=4*P4
    return R   # degree p (len p+1), coeffs high->low
def G(v):
    R=RHS(v)
    e0=R[-1]
    S=R[:-1]/v[0]  # (RHS)/w /kap : degree p-1=4k+2, monic
    d=2*k+1
    q=np.zeros(d+1,complex);q[0]=1
    for t in range(1,d+1):
        q[t]=(S[t]-sum(q[j]*q[t-j] for j in range(1,t)))/2
    rem=S-pm(q,q)
    return np.r_[e0,rem[d+1:]]
def J(v,h=1e-8):
    f0=G(v);M=np.zeros((n,n),complex)
    for j in range(n):
        w=v.copy();w[j]+=h;M[:,j]=(G(w)-f0)/h
    return f0,M
res=[]
for t in range(N):
    v=(rng.normal(size=n)+1j*rng.normal(size=n))*10**rng.uniform(-0.5,0.7)
    v[0]=(rng.normal()+1j*rng.normal())*10**rng.uniform(-3,2)
    ok=False
    for it in range(100):
        try:
            f0,M=J(v)
            if not np.all(np.isfinite(f0)): break
            d=np.linalg.solve(M,-f0)
        except Exception: break
        v=v+d
        if np.linalg.norm(d)<1e-12*max(1,np.linalg.norm(v)): ok=True;break
        if np.linalg.norm(v)>1e6: break
    if ok: res.append(v)
pickle.dump(res,open(f'h{p}_{seed}.pkl','wb'))
ks=[]
for v in res:
    if all(abs(v[0]-x)>1e-6*abs(x) for x in ks): ks.append(v[0])
print(p,seed,len(res),ks,flush=True)
