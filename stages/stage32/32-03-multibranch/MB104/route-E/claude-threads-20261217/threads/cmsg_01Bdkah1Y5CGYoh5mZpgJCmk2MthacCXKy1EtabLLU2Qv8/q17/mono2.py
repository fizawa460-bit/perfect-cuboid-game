import numpy as np, sys, pickle
# generic: deg of a,C (da), q degree dq ; p=7: da=1 ; p=11: da=2
da=int(sys.argv[1]); seed=int(sys.argv[2]); rounds=int(sys.argv[3])
rng=np.random.default_rng(seed)
n=2*da+2   # unknowns: a coeffs(da), b0, C coeffs(da), d0
deg=4*da+3; dq=(deg-3)//2
def P(v):
    A=np.r_[1,v[:da]];B=np.array([1,v[da]]);C=np.r_[1,v[da+1:2*da+1]];D=np.array([1,v[2*da+1]])
    A4=np.polymul(np.polymul(A,A),np.polymul(A,A));C4=np.polymul(np.polymul(C,C),np.polymul(C,C))
    return np.polymul(np.polymul([1,-1],A4),np.polymul(B,B))-np.polymul(np.polymul([1,1],C4),np.polymul(D,D))
def F(v):
    p=P(v)  # length deg+1, p[0]=0
    lam=p[3]; r=p[3:]/lam  # degree deg-3 = 2dq monic
    q=np.zeros(dq+1,complex);q[0]=1
    for k in range(1,dq+1):
        q[k]=(r[k]-sum(q[j]*q[k-j] for j in range(1,k)))/2
    rem=r-np.polymul(q,q)
    return np.r_[p[1],p[2],rem[dq+1:]]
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
        try:
            # predictor
            dv=np.linalg.solve(J(v),pb-pa); w=v+dv
            ok=False
            for it in range(6):
                f=F(w)-pb
                if not np.all(np.isfinite(f)): break
                dw=np.linalg.solve(J(w),-f); w=w+dw
                if np.linalg.norm(dw)<1e-11*(1+np.linalg.norm(w)): ok=True;break
        except Exception: ok=False
        if ok and np.linalg.norm(w-v)<0.3*(1+np.linalg.norm(v)):
            v=w;t+=dt;dt=min(dt*1.5,0.1)
        else:
            dt/=2
            if dt<1e-7: return None
        if np.linalg.norm(v)>1e6: return None
    return v
v0=rng.normal(size=n)+1j*rng.normal(size=n); pi0=F(v0)
S=[v0]
def new(v):
    return v is not None and all(np.linalg.norm(v-w)>1e-6*(1+np.linalg.norm(w)) for w in S)
for rd in range(rounds):
    p1=pi0+ (rng.normal(size=n)+1j*rng.normal(size=n))*np.linalg.norm(pi0)
    p2=pi0+ (rng.normal(size=n)+1j*rng.normal(size=n))*np.linalg.norm(pi0)
    for v in list(S):
        w=track(v,pi0,p1)
        if w is None: continue
        w=track(w,p1,p2)
        if w is None: continue
        w=track(w,p2,pi0)
        if new(w): S.append(w)
    print(rd,len(S),flush=True)
pickle.dump((pi0,S),open('mono_%d_%d.pkl'%(da,seed),'wb'))
# end: track pi0 -> 0 with gamma
g=np.exp(2j*np.pi*rng.random())
ends=[]
for v in S:
    # path pi(t) = (1-t) pi0 , straight with complex gamma trick via midpoint
    mid=pi0*0.5*g
    w=track(v,pi0,mid)
    if w is None: continue
    w=track(w,mid,0*pi0)
    if w is None: continue
    ends.append(w)
for w in ends:
    p=P(w);c=1/(2*p[3])
    A=w[:da];Cc=w[da+1:2*da+1]
    sym=np.linalg.norm(Cc-A*np.array([(-1)**(k+1) for k in range(da)]))<1e-6 and abs(w[da]+w[2*da+1])<1e-6
    print("END c=",np.round(c,10),"sym" if sym else "", "nondeg" if np.linalg.norm(A-Cc)>1e-4 else "deg")
