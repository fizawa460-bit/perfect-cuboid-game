# find covers p=P/Q deg n branched over B (local deg<=2) with given crit profile; numeric then high-precision
import numpy as np, sys, pickle, itertools
from mpmath import mp, mpc, mpf, matrix, lu_solve
BP=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]   # (y0,y1): value y0/y1
FIX=[0,1,2]
def Lvec(n): 
    r=np.random.default_rng(12345); return np.array([int(v) for v in r.integers(1,7,size=2*(n+1))],float)
def newton_batch(n, ys, N, rng, iters=80):
    K=len(ys); y0=np.array([BP[y][0] for y in ys],complex); y1=np.array([BP[y][1] for y in ys],complex)
    nf=K-3; nu=2*(n+1)+nf; L=Lvec(n).astype(complex)
    c=np.empty((N,K),complex); c[:,:3]=FIX
    c[:,3:]=(rng.normal(size=(N,nf))+1j*rng.normal(size=(N,nf)))*2
    m=np.arange(n+1)
    def mats(c):
        V=c[:,:,None]**m
        D=np.zeros_like(V); D[:,:,1:]=m[1:]*c[:,:,None]**(m[1:]-1)
        D2=np.zeros_like(V); D2[:,:,2:]=m[2:]*(m[2:]-1)*c[:,:,None]**(m[2:]-2)
        return V,D,D2
    V,D,D2=mats(c)
    A=np.concatenate([np.concatenate([y1[:,None]*V, -y0[:,None]*V],2), np.concatenate([y1[:,None]*D,-y0[:,None]*D],2)],1)
    _,_,vh=np.linalg.svd(A); x=vh[:,-1,:].conj(); x=x/(x@L)[:,None]
    for it in range(iters):
        V,D,D2=mats(c); p=x[:,:n+1]; q=x[:,n+1:]
        F=y1*np.einsum('nkm,nm->nk',V,p)-y0*np.einsum('nkm,nm->nk',V,q)
        Fd=y1*np.einsum('nkm,nm->nk',D,p)-y0*np.einsum('nkm,nm->nk',D,q)
        Fdd=y1*np.einsum('nkm,nm->nk',D2,p)-y0*np.einsum('nkm,nm->nk',D2,q)
        R=np.concatenate([F,Fd,(x@L-1)[:,None]],1)
        J=np.zeros((N,2*K+1,nu),complex)
        J[:,:K,:n+1]=y1[:,None]*V; J[:,:K,n+1:2*n+2]=-y0[:,None]*V
        J[:,K:2*K,:n+1]=y1[:,None]*D; J[:,K:2*K,n+1:2*n+2]=-y0[:,None]*D
        J[:,2*K,:2*n+2]=L
        for k in range(3,K):
            J[:,k,2*n+2+k-3]=Fd[:,k]; J[:,K+k,2*n+2+k-3]=Fdd[:,k]
        try: dx=np.linalg.solve(J,R[:,:,None])[:,:,0]
        except np.linalg.LinAlgError:
            dx=np.array([np.linalg.lstsq(J[i],R[i],rcond=None)[0] for i in range(N)])
        nrm=np.linalg.norm(dx,axis=1); s=np.minimum(1,2/np.maximum(nrm,1e-300))[:,None]
        x=x-s*dx[:,:2*n+2]; c[:,3:]=c[:,3:]-s*dx[:,2*n+2:]
        bad=~np.isfinite(x).all(1)|~np.isfinite(c).all(1); x[bad]=1; c[bad,3:]=1
    return x,c,np.linalg.norm(R,axis=1)

def residual_mp(n,ys,X):
    K=len(ys); x=X[:2*n+2]; c=list(map(mpc,FIX))+list(X[2*n+2:]); L=Lvec(n)
    out=[]
    for k in range(K):
        y0,y1=BP[ys[k]]; y0=mpc(y0); y1=mpc(y1)
        P=sum(x[j]*c[k]**j for j in range(n+1)); Q=sum(x[n+1+j]*c[k]**j for j in range(n+1))
        Pd=sum(j*x[j]*c[k]**(j-1) for j in range(1,n+1)); Qd=sum(j*x[n+1+j]*c[k]**(j-1) for j in range(1,n+1))
        out.append((y1*P-y0*Q,y1*Pd-y0*Qd))
    R=[o[0] for o in out]+[o[1] for o in out]+[sum(int(L[j])*x[j] for j in range(2*n+2))-1]
    return R
def refine(n,ys,X0,dps=300,its=40):
    mp.dps=dps; X=[mpc(complex(v)) for v in X0]
    for it in range(its):
        R=residual_mp(n,ys,X); M=len(X); h=mpf(10)**(-dps//2)
        J=matrix(len(R),M)
        for j in range(M):
            Xh=list(X); Xh[j]+=h; Rh=residual_mp(n,ys,Xh)
            for i in range(len(R)): J[i,j]=(Rh[i]-R[i])/h
        dx=lu_solve(J,matrix(R)); X=[X[j]-dx[j] for j in range(M)]
        if max(abs(v) for v in dx) < mpf(10)**(-dps+20): break
    return X,max(abs(v) for v in residual_mp(n,ys,X))

if __name__=="__main__":
    n=int(sys.argv[1]); prof=tuple(map(int,sys.argv[2].split(','))); Ntr=int(sys.argv[3])
    ys=[y for y in range(6) for _ in range(prof[y])]
    # put 3 fixed crit points first: choose first three crit entries
    rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 1)
    sols=[]
    for perm_try in range(1):
        x,c,res=newton_batch(n,ys,Ntr,rng)
        for i in np.where(res<1e-10)[0]:
            cc=c[i]; 
            if len(set(np.round(cc,6)))<len(cc): continue   # crit coincide
            key=tuple(np.round(np.concatenate([x[i],cc[3:]]),6))
            # dedupe ignoring permutation of crit pts within same fibre (indices>=3)
            k2=tuple(np.round(x[i],6))
            if any(np.allclose(x[i],s[0],atol=1e-6) for s in sols): continue
            sols.append((x[i],cc))
    print(n,prof,'distinct numeric sols',len(sols))
    pickle.dump((n,prof,ys,sols),open(f'sols_{n}_{sys.argv[2].replace(",","")}.pkl','wb'))
