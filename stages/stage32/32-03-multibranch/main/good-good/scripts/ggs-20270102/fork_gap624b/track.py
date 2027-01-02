# Monodromy closure for the covers of one type tuple (m=6): batched path tracking in the points formulation
#   F_c = lam_c Pi_c - Pi_0 - w_c lam1 Pi_1 (c=2..5, w=(1,-1,i,-i)),  plus 3 point-fixing equations per solution,
# moving one branch value w_c around another branch value along a closed loop. New solutions (new fingerprints)
# are added and the closure is iterated until the Hurwitz count is reached (then certified separately).
import sys, pickle, time, itertools, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624')
m=6; NP=4*m+2
W0=np.array([0,np.inf,1,-1,1j,-1j],complex)
G=np.exp(1j*np.arange(12)*0.7)*(1+0.1*np.arange(12))
SUB=np.array(list(itertools.combinations(range(NP),4)))
def keys_batch(Pz,labs):   # Pz (N,NP) finite points; labs list -> fingerprint (same formula as covers6.key_of)
    a,b,c,d=SUB.T
    l=(Pz[:,a]-Pz[:,c])*(Pz[:,b]-Pz[:,d])/((Pz[:,a]-Pz[:,d])*(Pz[:,b]-Pz[:,c]))
    j=(l*l-l+1)**3/(l*l*(l-1)**2); j=j/(1+np.abs(j))
    w=np.prod(G[np.array(labs)[SUB]],axis=1)
    return (j*w[None,:]).sum(1)
class Track:
    def __init__(s,labs,mults):
        s.labs=labs; s.mults=mults   # canonical order shared by all solutions
        s.fib={c:[i for i in range(NP) if labs[i]==c] for c in range(6)}
        s.n=NP+5
    def polyprod(s,Pz,idx,skip=None):
        N=Pz.shape[0]; co=np.ones((N,1),complex); sk=False
        for i in idx:
            for t in range(s.mults[i]):
                if i==skip and not sk: sk=True; continue
                new=np.zeros((N,co.shape[1]+1),complex); new[:,1:]+=co; new[:,:-1]-=Pz[:,i:i+1]*co; co=new
        return co
    def FJ(s,Z,w,fix,fixval):
        # Z (N, NP+5): points then lam1..lam5 ; fix (N,3) indices ; returns F (N,n), J (N,n,n), Ft (N,n) wrt w of moving c
        N=Z.shape[0]; Pz=Z[:,:NP]; lam=np.concatenate([np.ones((N,1)),Z[:,NP:]],1)
        Pi={c:s.polyprod(Pz,s.fib[c]) for c in range(6)}
        F=np.zeros((N,s.n),complex); J=np.zeros((N,s.n,s.n),complex); Ft=np.zeros((N,s.n,4),complex)
        mp=m+1
        for b,c in enumerate((2,3,4,5)):
            rows=slice(b*mp,(b+1)*mp)
            F[:,rows]=lam[:,c:c+1]*Pi[c]-Pi[0]-w[c]*lam[:,1:2]*Pi[1]
            Ft[:,rows,b]=-lam[:,1:2]*Pi[1]
            J[:,rows,NP+c-1]=Pi[c]
            J[:,rows,NP]+=-w[c]*Pi[1]
        for i in range(NP):
            c=s.labs[i]; k=s.mults[i]
            q=s.polyprod(Pz,s.fib[c],skip=i)
            dq=np.zeros((N,mp),complex); dq[:,:q.shape[1]]=-k*q
            for b,cc in enumerate((2,3,4,5)):
                rows=slice(b*mp,(b+1)*mp)
                if c==cc: J[:,rows,i]+=lam[:,cc:cc+1]*dq
                elif c==0: J[:,rows,i]+=-dq
                elif c==1: J[:,rows,i]+=-w[cc]*lam[:,1:2]*dq
        ar=np.arange(N)
        for t in range(3):
            F[:,4*mp+t]=Pz[ar,fix[:,t]]-fixval[:,t]
            J[ar,4*mp+t,fix[:,t]]=1
        return F,J,Ft
def newton(T,Z,w,fix,fv,it=6,tol=1e-12):
    for _ in range(it):
        F,J,_=T.FJ(Z,w,fix,fv)
        try: d=np.linalg.solve(J,-F[:,:,None])[:,:,0]
        except np.linalg.LinAlgError: return Z,np.full(Z.shape[0],np.inf)
        Z=Z+d
        nd=np.abs(d).max(1)/(1+np.abs(Z).max(1))
        if nd.max()<tol: break
    F,_,_=T.FJ(Z,w,fix,fv)
    return Z,np.abs(F).max(1)
def track(T,Z,fix,fv,c,path,h0=0.05):
    # per-solution failure dropping: returns (Z, alive mask)
    N=Z.shape[0]; b=c-2; alive=np.ones(N,bool)
    for (p0,p1) in zip(path[:-1],path[1:]):
        t=0.0; h=h0
        while t<1-1e-12 and alive.any():
            h=min(h,1-t); A=np.where(alive)[0]
            Za=Z[A]; fa=fix[A]; fva=fv[A]
            w=W0.copy(); w[c]=p0+(p1-p0)*t
            F,J,Ft=T.FJ(Za,w,fa,fva)
            with np.errstate(all='ignore'):
                try: dz=np.linalg.solve(J,-(Ft[:,:,b]*(p1-p0))[:,:,None])[:,:,0]
                except np.linalg.LinAlgError: dz=np.full_like(Za,np.nan)
                w2=W0.copy(); w2[c]=p0+(p1-p0)*(t+h)
                Zc=Za+h*dz; d0=None
                for k in range(4):
                    F2,J2,_=T.FJ(Zc,w2,fa,fva)
                    try: d=np.linalg.solve(J2,-F2[:,:,None])[:,:,0]
                    except np.linalg.LinAlgError: d=np.full_like(Zc,np.nan)
                    Zc=Zc+d
                    dn=np.abs(d).max(1)/(1+np.abs(Zc).max(1))
                    if d0 is None: d0=dn
            good=np.isfinite(dn)&(dn<1e-11)&(d0<1e-3)
            if good.all():
                Z[A]=Zc; t+=h; h=min(h*1.6,0.25)
            elif h>2e-4: h/=2
            else:
                alive[A[~good]]=False; Z[A[good]]=Zc[good]; t+=h
    return Z,alive
def loop_path(c,d,r=0.25):
    A=W0[c]; B=W0[d]; others=[W0[e] for e in (0,2,3,4,5) if e not in (c,d)]
    def segok(p,q):
        for o in others:
            tt=np.clip(((o-p)*np.conj(q-p)).real/abs(q-p)**2,0,1)
            if abs(p+(q-p)*tt-o)<0.18: return False
        return True
    u=(A-B)/abs(A-B)
    for off in (0,0.35,-0.35,0.7,-0.7):
        mid=(A+B)/2+off*1j*(B-A)
        qv=B+r*((mid-B)/abs(mid-B))
        if segok(A,mid) and segok(mid,qv): break
    else: raise Exception('no path')
    ang0=np.angle(qv-B); circ=[B+r*np.exp(1j*(ang0+2*np.pi*k/16)) for k in range(17)]
    return [A,mid]+circ+[mid,A]
