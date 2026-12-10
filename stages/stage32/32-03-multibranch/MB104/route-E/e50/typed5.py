# p=5 legs x N^2/D^2 of a given type (k_1,k_i,k_-1,k_-i), via typed factorization; numeric Newton
import numpy as np, pickle, sys
typ=[int(c) for c in sys.argv[1]]; R=int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 0
bs=[1,1j,-1,-1j]
nv=4+sum({0:0,1:4,2:3}[k] for k in typ)
P=np.polynomial.polynomial
def pm(a,b): # batched poly mult ascending
    out=np.zeros(a.shape[:-1]+(a.shape[-1]+b.shape[-1]-1,),dtype=complex)
    for i in range(a.shape[-1]): out[...,i:i+b.shape[-1]]+=a[...,i:i+1]*b
    return out
def resid(X):
    o=np.ones(X.shape[0],dtype=complex)
    n0,n1,d0,d1=X[:,0],X[:,1],X[:,2],X[:,3]
    N=np.stack([n0,n1,o],1); D=np.stack([d0,d1,o],1)
    xN2=np.concatenate([0*o[:,None],pm(N,N)],1); D2=pm(D,D)
    res=[]; j=4
    for k,b in zip(typ,bs):
        L=xN2.copy(); L[:,:5]-=b*D2
        if k==2:
            a,p,q=X[:,j],X[:,j+1],X[:,j+2]; j+=3
            Q=np.stack([q,p,o],1); Rr=pm(np.stack([a,o],1),pm(Q,Q))
        elif k==1:
            al,be,ga,de=X[:,j],X[:,j+1],X[:,j+2],X[:,j+3]; j+=4
            C=np.stack([ga,be,al,o],1); Lr=np.stack([de,o],1); Rr=pm(C,pm(Lr,Lr))
        else: continue
        res.append((L-Rr)[:,:5])
    return np.concatenate(res,1)
def newton(X,it=80):
    for _ in range(it):
        r=resid(X); J=np.empty((X.shape[0],r.shape[1],nv),dtype=complex)
        for v in range(nv):
            Y=X.copy(); Y[:,v]+=1e-7; J[:,:,v]=(resid(Y)-r)/1e-7
        dx=np.linalg.lstsq(J[0],r[0],rcond=None)[0] if False else np.linalg.solve(J,r[...,None])[...,0] if r.shape[1]==nv else np.array([np.linalg.lstsq(J[i],r[i],rcond=None)[0] for i in range(len(X))])
        st=np.minimum(1,(1+np.abs(X).max(1,keepdims=True))/np.maximum(np.abs(dx).max(1,keepdims=True),1e-300))
        X=X-st*dx; X[~np.isfinite(X)]=1
    return X,np.abs(resid(X)).max(1)
rng=np.random.default_rng(seed); sols=[]
for rep in range(R):
    X=(rng.standard_normal((3000,nv))+1j*rng.standard_normal((3000,nv)))*rng.choice([0.3,1,3],size=(3000,1))
    with np.errstate(all='ignore'): X,e=newton(X)
    sols.extend(X[e<1e-10])
def nondeg(s):
    n0,n1,d0,d1=s[:4]; N=[1,n1,n0];D=[1,d1,d0]; sc=1+np.abs(s[:4]).max()
    if min(abs(n0),abs(d0))<1e-7*sc: return False
    if abs(np.polyval(N,np.roots(D))).min()<1e-7*sc**2: return False
    W=np.polyadd(np.polymul(N,D),2*np.polymul([1,0],np.polysub(np.polymul(np.polyder(N),D),np.polymul(N,np.polyder(D)))))
    r=np.roots(W)
    if len(r)<4 or min(abs(r[i]-r[j]) for i in range(4) for j in range(i))<1e-6*sc: return False
    if min(abs(np.polyval(N,r)).min(),abs(np.polyval(D,r)).min(),abs(r).min())<1e-7*sc: return False
    v=r*np.polyval(N,r)**2/np.polyval(D,r)**2
    lab=[int(np.round(np.angle(z)/(np.pi/2)))%4 for z in v]
    return tuple(lab.count(k) for k in range(4))==tuple(typ) and np.abs(v**4-1).max()<1e-8
import os
U=list(pickle.load(open(f'legs5_{sys.argv[1]}.pkl','rb'))) if os.path.exists(f'legs5_{sys.argv[1]}.pkl') else []
for s in sols:
    if nondeg(s) and all(np.abs(s[:4]-u[:4]).max()>1e-6*(1+np.abs(s[:4]).max()) for u in U): U.append(s)
print(sys.argv[1],'legs found',len(U))
pickle.dump(U,open(f'legs5_{sys.argv[1]}.pkl','wb'))
