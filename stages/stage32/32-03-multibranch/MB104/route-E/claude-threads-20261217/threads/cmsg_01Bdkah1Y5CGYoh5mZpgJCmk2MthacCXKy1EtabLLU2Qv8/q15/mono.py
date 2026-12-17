import numpy as np,sys,pickle,glob,time
P=np.polynomial.polynomial
def F(v):
    c,p1,p0,q0,r1,r0,s0,t3,t2,t1,t0=v
    A=P.polymul(P.polypow([p0,p1,1],4),P.polymul(P.polypow([q0,1],2),[-2j,1]))
    B=P.polymul(P.polypow([r0,r1,1],4),P.polymul(P.polypow([s0,1],2),[2j,1]))
    S=np.array([t0,t1,t2,t3,1]);Q=P.polymul(S,S)
    r=np.zeros(12,complex); r[:len(A)]+=c*A; r[:len(B)]-=c*B; r[:len(Q)]+=4j*Q
    return r[:11]
def Jac(v,h=1e-8):
    f0=F(v);M=np.zeros((11,11),complex)
    for k in range(11):
        w=v.copy();w[k]+=h;M[:,k]=(F(w)-f0)/h
    return f0,M
def newton(v,p,tol=1e-11,it=6):
    for _ in range(it):
        f0,M=Jac(v);d=np.linalg.solve(M,-(f0-p));v=v+d
        if np.linalg.norm(d)<tol*max(1,np.linalg.norm(v)): return v,True
    return v,np.linalg.norm(d)<1e-7*max(1,np.linalg.norm(v))
def track(v,pfun,dpfun):
    t=0.0;h=0.01
    while t<1:
        h=min(h,1-t)
        try:
            f0,M=Jac(v);dv=np.linalg.solve(M,dpfun(t))
            w=v+h*dv
            w,ok=newton(w,pfun(t+h),tol=1e-10,it=4)
        except np.linalg.LinAlgError: ok=False
        if ok and np.linalg.norm(w-v)<0.3*max(1,np.linalg.norm(v)):
            v=w;t+=h;h=min(h*1.5,0.05)
        else:
            h/=2
            if h<1e-9: return None
        if np.linalg.norm(v)>1e6: return None
    v,ok=newton(v,pfun(1.0),tol=1e-13,it=8)
    return v if ok else None
def good(v):
    c,p1,p0,q0,r1,r0,s0,t3,t2,t1,t0=v
    ra=np.roots([1,p1,p0]);rb=np.roots([1,r1,r0]);rs=np.roots([1,t3,t2,t1,t0])
    pts=list(ra)+[-q0,2j];qts=list(rb)+[-s0,-2j]
    return min([abs(c)]+[abs(pts[i]-pts[j]) for i in range(4) for j in range(i)]+[abs(qts[i]-qts[j]) for i in range(4) for j in range(i)]+[abs(rs[i]-rs[j]) for i in range(4) for j in range(i)])>1e-5
# start: symmetric solutions
start=[]
for f in glob.glob('rsym_*.pkl'):
    for v in pickle.load(open(f,'rb')):
        c,a1,a2,a3,U1,U2=v
        w=np.array([c,-(a1+a2),a1*a2,-a3,a1+a2,a1*a2,a3,0,-(U1+U2),0,U1*U2],complex)
        w,ok=newton(w,np.zeros(11),it=10)
        if ok and all(np.linalg.norm(w-x)>1e-6 for x in start): start.append(w)
print('start',len(start),[s[0] for s in start]);sys.stdout.flush()
rng=np.random.default_rng(int(sys.argv[1]))
sols=list(start)
def key(v): return np.round(v[0],7)
T0=time.time()
for loop in range(int(sys.argv[2])):
    g=rng.normal(size=11)+1j*rng.normal(size=11)
    g*=10**rng.uniform(-1,2)
    # loop p(t)= (1-exp(2 pi i t)) * g  (circle through 0)
    pfun=lambda t: (1-np.exp(2j*np.pi*t))*g
    dpfun=lambda t: (-2j*np.pi*np.exp(2j*np.pi*t))*g
    new=[];stat=[]
    for v in list(sols):
        w=track(v.copy(),pfun,dpfun)
        if w is not None and good(w) and all(np.linalg.norm(w-x)>1e-6*max(1,np.linalg.norm(x)) for x in sols+new):
            new.append(w)
        stat.append(0 if w is None else (1 if good(w) else 2))
    sols+=new
    cs=sorted(set((round(v[0].real,6),round(v[0].imag,6)) for v in sols))
    print(loop,len(sols),len(cs),round(time.time()-T0),stat);sys.stdout.flush()
    pickle.dump(sols,open(f'mono_{sys.argv[1]}.pkl','wb'))
