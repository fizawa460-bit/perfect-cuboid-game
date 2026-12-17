import numpy as np, collections, time, sys
from numpy.polynomial import polynomial as P
k=int(sys.argv[2]) if len(sys.argv)>2 else 3; p=4*k+1
def parts(v):
    return np.concatenate([v[:k],[1]]), np.concatenate([v[k:2*k],[1]]), v[2*k]
def Wp(n,d): return P.polyadd(P.polymul(n,d),4*P.polymul([0,1],P.polysub(P.polymul(P.polyder(n),d),P.polymul(n,P.polyder(d)))))
def F0(v):
    n,d,c=parts(v); W=Wp(n,d)
    E=P.polysub(P.polysub(c*P.polymul([0,1],P.polypow(n,4)),P.polypow(d,4)),c*P.polymul([-1,1],P.polymul(W,W)))
    E=np.concatenate([E,np.zeros(p+1-len(E))]); return E[:p]
def res(n,d):
    rn=P.polyroots(n); rd=P.polyroots(d); return np.prod(rn[:,None]-rd[None,:])*np.prod(rn)
def Fd(v):
    n,d,c=parts(v); return F0(v)/(res(n,d)*c)
def newton(v):
    for it in range(150):
        f=Fd(v)
        if not np.all(np.isfinite(f)): return None
        if np.linalg.norm(F0(v))<1e-11*(1+np.linalg.norm(v))**5: return v
        J=np.zeros((len(f),len(v)),complex);h=1e-7
        for i in range(len(v)):
            e=np.zeros(len(v),complex);e[i]=h;J[:,i]=(Fd(v+e)-f)/h
        dv=np.linalg.lstsq(J,-f,rcond=None)[0]
        if np.linalg.norm(dv)>1: dv=dv/np.linalg.norm(dv)
        v=v+dv
        if np.linalg.norm(v)>1e5: return None
    return None
rng=np.random.default_rng(int(sys.argv[1]));stat=collections.Counter();sols=[]
t0=time.time()
while time.time()-t0<float(sys.argv[3]) if len(sys.argv)>3 else 100:
    v=(rng.normal(size=2*k+1)+1j*rng.normal(size=2*k+1))*np.exp(rng.uniform(-4,3,size=2*k+1))
    r=newton(v)
    if r is None: stat['fail']+=1;continue
    n,d,c=parts(r)
    rn=P.polyroots(n); rd=P.polyroots(d)
    if np.min(abs(rn[:,None]-rd[None,:]))<1e-4 or min(abs(rn))<1e-6: stat['deg']+=1;continue
    stat['good']+=1
    # normalized n0: G=c y N^4/D^4 ; y=mu*Y with c*mu=1 -> n0_norm = N(0)/mu = N(0)*c
    n0=r[0]*c
    if not any(abs(n0-s)<1e-7*abs(n0) for s in sols): sols.append(n0); print(repr(n0), r.tolist(),flush=True)
print(stat)
