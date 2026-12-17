import numpy as np, sys, pickle, time
p=int(sys.argv[1]); seed=int(sys.argv[2]); rounds=int(sys.argv[3]); tlimit=float(sys.argv[4])
k=(p-3)//4; n=2*k+2
rng=np.random.default_rng(seed)
PP=np.polynomial.polynomial
sgn=np.array([(-1)**j for j in range(p+1)])
def F(v):
    c=v[0]; a=v[1:k+1]; aB=v[k+1]; U=v[k+2:]
    fp=PP.polyfromroots(list(np.repeat(a,4))+[aB,aB]+[2j])
    q=PP.polyfromroots(list(np.repeat(U,2)))
    r=np.zeros(p+1,complex); r[:len(fp)]+=c*(fp+fp*sgn[:len(fp)])
    r[0:2*len(q):2]+=4j*q
    return r[0:p:2]
def J(v,h=1e-8):
    f0=F(v);M=np.zeros((n,n),complex)
    for j in range(n):
        w=v.copy();w[j]+=h;M[:,j]=(F(w)-f0)/h
    return M
def track(v,p0,p1):
    t=0.0;dt=0.05
    while t<1:
        dt=min(dt,1-t)
        pa=p0+(p1-p0)*t; pb=p0+(p1-p0)*(t+dt)
        ok=False
        try:
            w=v+np.linalg.solve(J(v),pb-pa)
            for it in range(6):
                f=F(w)-pb
                if not np.all(np.isfinite(f)): break
                dw=np.linalg.solve(J(w),-f); w=w+dw
                if np.linalg.norm(dw)<1e-11*(1+np.linalg.norm(w)): ok=True;break
        except Exception: ok=False
        if ok and np.linalg.norm(w-v)<0.2*(1+np.linalg.norm(v)):
            v=w;t+=dt;dt=min(dt*1.6,0.1)
        else:
            dt/=2
            if dt<1e-8: return None
        if np.linalg.norm(v)>1e5: return None
    return v
T0=time.time()
v0=(rng.normal(size=n)+1j*rng.normal(size=n)); pi0=F(v0)
S=[v0]
def isnew(v): return v is not None and all(np.linalg.norm(v-w)>1e-6*(1+np.linalg.norm(w)) for w in S)
stall=0
for rd in range(rounds):
    sc=np.linalg.norm(pi0)
    p1=pi0+(rng.normal(size=n)+1j*rng.normal(size=n))*sc/np.sqrt(n)
    p2=pi0+(rng.normal(size=n)+1j*rng.normal(size=n))*sc/np.sqrt(n)
    before=len(S)
    for v in list(S):
        w=track(v,pi0,p1)
        if w is None: continue
        w=track(w,p1,p2)
        if w is None: continue
        w=track(w,p2,pi0)
        if isnew(w): S.append(w)
    stall = stall+1 if len(S)==before else 0
    print(rd,len(S),round(time.time()-T0),flush=True)
    pickle.dump((pi0,S),open(f'ms{p}_{seed}.pkl','wb'))
    if stall>=3 or time.time()-T0>tlimit: break
g=np.exp(2j*np.pi*rng.random())
out=[]
for v in S:
    mid=pi0*0.5+0.5*g*np.linalg.norm(pi0)*(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(2*n)
    w=track(v,pi0,mid)
    if w is None: continue
    w=track(w,mid,0*pi0)
    if w is None: continue
    a=list(w[1:k+1])+[w[k+1],2j]; pts=a+[-x for x in a]; U=w[k+2:]
    dl=[abs(w[0])]+[abs(pts[i]-pts[j]) for i in range(len(pts)) for j in range(i)]+[abs(U[i]-U[j]) for i in range(k) for j in range(i)]+list(abs(U))+[abs(U[i]-x*x) for i in range(k) for x in a]
    if min(dl)>1e-5: out.append(w)
cs=[]
for w in out:
    if all(abs(w[0]-x)>1e-7 for x in cs): cs.append(w[0])
pickle.dump(out,open(f'end{p}_{seed}.pkl','wb'))
print("END",len(out),cs,flush=True)
