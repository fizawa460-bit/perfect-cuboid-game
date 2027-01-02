# Per-solution adaptive path tracking (each solution has its own t and step h), batched.
import numpy as np, sys
sys.path.insert(0,'/tmp/gg2/fork_gap624b')
from track import Track, W0, NP, m, newton, loop_path
def FJw(T,Z,wc,c,fix,fixval):
    # like Track.FJ but the moving branch value w_c is a per-solution array wc (N,)
    N=Z.shape[0]; Pz=Z[:,:NP]; lam=np.concatenate([np.ones((N,1)),Z[:,NP:]],1)
    Pi={cc:T.polyprod(Pz,T.fib[cc]) for cc in range(6)}
    n=T.n; F=np.zeros((N,n),complex); J=np.zeros((N,n,n),complex); Ft=np.zeros((N,n),complex)
    mp=m+1
    W=np.tile(W0,(N,1)); W[:,c]=wc
    for b,cc in enumerate((2,3,4,5)):
        rows=slice(b*mp,(b+1)*mp)
        F[:,rows]=lam[:,cc:cc+1]*Pi[cc]-Pi[0]-W[:,cc:cc+1]*lam[:,1:2]*Pi[1]
        if cc==c: Ft[:,rows]=-lam[:,1:2]*Pi[1]
        J[:,rows,NP+cc-1]=Pi[cc]
        J[:,rows,NP]+=-W[:,cc:cc+1]*Pi[1]
    for i in range(NP):
        ci=T.labs[i]; k=T.mults[i]
        q=T.polyprod(Pz,T.fib[ci],skip=i)
        dq=np.zeros((N,mp),complex); dq[:,:q.shape[1]]=-k*q
        for b,cc in enumerate((2,3,4,5)):
            rows=slice(b*mp,(b+1)*mp)
            if ci==cc: J[:,rows,i]+=lam[:,cc:cc+1]*dq
            elif ci==0: J[:,rows,i]+=-dq
            elif ci==1: J[:,rows,i]+=-W[:,cc:cc+1]*lam[:,1:2]*dq
    ar=np.arange(N)
    for t in range(3):
        F[:,4*mp+t]=Pz[ar,fix[:,t]]-fixval[:,t]
        J[ar,4*mp+t,fix[:,t]]=1
    return F,J,Ft
def solve(J,r):
    with np.errstate(all='ignore'):
        try: return np.linalg.solve(J,r[:,:,None])[:,:,0]
        except np.linalg.LinAlgError:
            out=np.full(r.shape,np.nan,complex)
            for i in range(len(J)):
                try: out[i]=np.linalg.solve(J[i],r[i])
                except np.linalg.LinAlgError: pass
            return out
def track_path(T,Z,fix,fv,c,path,h0=0.05,hmin=1e-4,maxit=4000):
    """path: list of points for w_c. Parametrise by s in [0,L] piecewise linear. Returns Z, alive."""
    P=np.array(path); seg=np.abs(np.diff(P)); cum=np.concatenate([[0],np.cumsum(seg)]); L=cum[-1]
    def wof(s):
        k=np.clip(np.searchsorted(cum,s,side='right')-1,0,len(seg)-1)
        return P[k]+(P[k+1]-P[k])*((s-cum[k])/seg[k])[...] , (P[k+1]-P[k])/seg[k]
    N=len(Z); s=np.zeros(N); h=np.full(N,h0*L/4); alive=np.ones(N,bool); done=np.zeros(N,bool)
    it=0
    while True:
        act=np.where(alive&~done)[0]
        if len(act)==0 or it>maxit: break
        it+=1
        Za=Z[act]; fa=fix[act]; fva=fv[act]; sa=s[act]; ha=np.minimum(h[act],L-sa)
        w0,dw=wof(sa)
        F,J,Ft=FJw(T,Za,w0,c,fa,fva)
        dz=solve(J,-(Ft*dw[:,None]))
        s2=sa+ha; w2,_=wof(np.minimum(s2,L*(1-1e-15)) if False else s2)
        Zc=Za+ha[:,None]*dz; d0=None
        with np.errstate(all='ignore'):
            for k in range(4):
                F2,J2,_=FJw(T,Zc,w2,c,fa,fva)
                d=solve(J2,-F2); Zc=Zc+d
                dn=np.abs(d).max(1)/(1+np.abs(Zc).max(1))
                if d0 is None: d0=dn
        good=np.isfinite(dn)&(dn<1e-9)&(d0<1e-3)&(dn<=0.05*d0+1e-13)
        g=act[good]; Z[g]=Zc[good]; s[g]=s2[good]; h[g]=np.minimum(h[g]*1.6,0.25*L/4)
        done[g[s[g]>=L*(1-1e-12)]]=True
        big=g[np.abs(Z[g][:,:NP]).max(1)>30]
        if len(big):
            w_now,_=wof(s[big]); rechart(T,Z,fix,fv,big,w_now,c)
        b=act[~good]; h[b]/=2; alive[b[h[b]<hmin*L/4]]=False
    global LAST
    LAST=dict(s=s/L,h=h,alive=alive.copy(),done=done.copy(),it=it)
    alive&=done
    return Z,alive

def lam_w(T,z,wc,c):
    cp=2 if c!=2 else 3
    W=W0.copy(); W[c]=wc
    sm=[sum(T.mults[i]*z[i] for i in range(NP) if T.labs[i]==cc) for cc in range(6)]
    l=(sm[cp]-sm[0])/(W[cp]*(sm[1]-sm[cp]))
    return [l]+[1+W[cc]*l for cc in (2,3,4,5)]
def rechart(T,Z,fix,fv,idx,wv,c):
    for i,wc in zip(idx,wv):
        z=Z[i,:NP]
        r=np.abs(z).max()
        best=None
        for z0 in (np.random.default_rng(int(i)).normal(size=200)+1j*np.random.default_rng(int(i)+7).normal(size=200))*np.median(np.abs(z))*1.5:
            dmin=np.abs(z-z0).min()
            if best is None or dmin>best[0]: best=(dmin,z0)
        y=1/(z-best[1]); y=y-y.mean(); y=y/np.abs(y).max()
        ii=int(np.argmax(np.abs(y))); jj=int(np.argmax(np.abs(y-y[ii])))
        dd=np.minimum(np.abs(y-y[ii]),np.abs(y-y[jj])); dd[[ii,jj]]=-1; kk=int(np.argmax(dd))
        Z[i,:NP]=y; Z[i,NP:]=lam_w(T,y,wc,c); fix[i]=[ii,jj,kk]; fv[i]=y[[ii,jj,kk]]
        for _ in range(6):
            F,J,_=FJw(T,Z[i:i+1],np.array([wc]),c,fix[i:i+1],fv[i:i+1])
            d=solve(J,-F); Z[i]=Z[i]+d[0]
