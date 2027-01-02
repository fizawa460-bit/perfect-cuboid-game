# Robust Mobius-invariant dedupe of cover configurations (points with class labels (c,k)).
# Two configurations are the same cover class iff some Mobius map sends every class onto the same class.
# Key: fix an ordered class sequence (K1,K2,K3); for every ordered triple of distinct points of those classes,
# normalise a->0, b->1, c->inf and take per-class power sums of g(w)=w/(1+|w|^2) (= conj(v)/(1+|v|^2), v=1/w).
# Any equivalence carries some triple of one config to the primary triple of the other, so equal classes
# share a key exactly; numerically we bucket on a grid. Rigorous version (disk arithmetic) in rig_keys().
import itertools, numpy as np, sys
sys.path.insert(0,'/tmp/gg2/fork_gap624')
from disk import D, disjoint
class Classes:
    def __init__(s,labs,mults):
        s.labs=list(labs); s.mults=list(mults); s.NP=len(labs)
        s.keys=sorted(set(zip(labs,mults)))
        s.idx={K:[i for i in range(s.NP) if (labs[i],mults[i])==K] for K in s.keys}
        best=None
        for K1 in s.keys:
            for K2 in s.keys:
                for K3 in s.keys:
                    trs=s._triples(K1,K2,K3)
                    if len(trs)==0: continue
                    if best is None or len(trs)<len(best[1]): best=((K1,K2,K3),trs)
        s.seq,s.triples=best
        s.triples=np.array(s.triples)
        s.kidx=[np.array(s.idx[K]) for K in s.keys]
    def _triples(s,K1,K2,K3):
        return [(a,b,c) for a in s.idx[K1] for b in s.idx[K2] for c in s.idx[K3] if len({a,b,c})==3]
def feat_num(C,Z,tri):
    # Z (N,NP) complex; tri (T,3) -> features (N,T,2*len(keys)) complex
    a=Z[:,tri[:,0]][:,:,None]; b=Z[:,tri[:,1]][:,:,None]; c=Z[:,tri[:,2]][:,:,None]; p=Z[:,None,:]
    with np.errstate(all='ignore'):
        Nn=(p-a)*(b-c); Dd=(p-c)*(b-a)
        use_w=np.abs(Nn)<=np.abs(Dd)
        w=np.where(use_w,Nn/Dd,0); v=np.where(use_w,0,Dd/Nn)
        g=np.where(use_w,w/(1+np.abs(w)**2),np.conj(v)/(1+np.abs(v)**2))
    out=[]
    for ki in C.kidx:
        gk=g[:,:,ki]; out.append(gk.sum(2)); out.append((gk*gk).sum(2))
    return np.stack(out,2)
class Keeper:
    """numeric dedupe: primary key = triple 0; a new config is a duplicate if any of its triple keys matches a kept primary"""
    def __init__(s,C,res=1e-5,tol=1e-7):
        s.C=C; s.res=res; s.tol=tol; s.grid={}; s.prim=[]; s.z=[]
    def _cell(s,v): return (int(np.floor(v.real/s.res)),int(np.floor(v.imag/s.res)))
    def add_batch(s,Z):
        Z=np.asarray(Z); new=0; newidx=[]
        if len(Z)==0: return 0,[]
        F=feat_num(s.C,Z,s.C.triples)
        for n in range(len(Z)):
            if not np.all(np.isfinite(F[n])): continue
            dup=False
            for t in range(F.shape[1]):
                f=F[n,t]; cx,cy=s._cell(f[0])
                for dx in (-1,0,1):
                    for dy in (-1,0,1):
                        for j in s.grid.get((cx+dx,cy+dy),()):
                            if np.abs(s.prim[j]-f).max()<s.tol*(1+np.abs(f).max()): dup=True; break
                        if dup: break
                    if dup: break
                if dup: break
            if dup: continue
            j=len(s.prim); s.prim.append(F[n,0]); s.z.append(Z[n]); s.grid.setdefault(s._cell(F[n,0][0]),[]).append(j)
            new+=1; newidx.append(n)
        return new,newidx
# ---------- rigorous ----------
def conjD(x): return D(np.conj(x.c),x.r)
def feat_rig(C,Pd,tri):
    """Pd: D of shape (NP,) (finite disks). returns list over triples of list of feature disks (D arrays, len 2*#keys)"""
    res=[]
    for (ia,ib,ic) in tri:
        a=Pd[ia]; b=Pd[ib]; c=Pd[ic]
        others=np.array([i for i in range(C.NP) if i not in (ia,ib,ic)])
        p=Pd[others]
        Nn=(p-a)*(b-c); Dd=(p-c)*(b-a)
        g=D(np.zeros(len(others),complex),np.zeros(len(others)))
        usew=np.abs(Nn.c)<=np.abs(Dd.c)
        for s_,idx in ((True,np.where(usew)[0]),(False,np.where(~usew)[0])):
            if len(idx)==0: continue
            if s_:
                w=Nn[idx]/Dd[idx]; val=w/(1.0+w*conjD(w))
            else:
                v=Dd[idx]/Nn[idx]; val=conjD(v)/(1.0+v*conjD(v))
            g.c[idx]=val.c; g.r[idx]=val.r
        feats=[]
        for K,ki in zip(C.keys,C.kidx):
            sel=np.array([j for j,i in enumerate(others) if (C.labs[i],C.mults[i])==K],int)
            if len(sel)==0:
                feats+= [D(0j,0.0),D(0j,0.0)]; continue
            gk=g[sel]; feats.append(gk.sum()); feats.append((gk*gk).sum())
        res.append(feats)
    return res
def rig_distinct_greedy(C,Pds,cnt_hint=None,res=1e-6):
    """Pds: list of D (NP,) rigorous point disks of certified covers. Greedy: keep a cover iff it is PROVEN distinct
    (some feature disk disjoint, for every triple) from every kept cover. Returns kept indices and #undecided-dropped.
    Proof of distinctness for non-neighbouring grid cells: |centre diff| >= res > r1+r2 (asserted)."""
    kept=[]; grid={}; prim=[]; dropped=[]
    maxr=0.0
    for n,Pd in enumerate(Pds):
        FR=feat_rig(C,Pd,C.triples)
        for fl in FR:
            for f in fl: maxr=max(maxr,float(np.max(f.r)))
        assert maxr<res/10, maxr
        cand=set()
        for fl in FR:
            f0=fl[0]; cx=int(np.floor(f0.c.real/res)); cy=int(np.floor(f0.c.imag/res))
            for dx in (-1,0,1):
                for dy in (-1,0,1): cand.update(grid.get((cx+dx,cy+dy),()))
        undecided=False
        for j in cand:
            pj=prim[j]
            # distinct iff for every triple some component disjoint
            for fl in FR:
                if not any(bool(disjoint(x,y)) for x,y in zip(fl,pj)): undecided=True; break
            if undecided: break
        if undecided: dropped.append(n); continue
        j=len(prim); prim.append(FR[0]); kept.append(n)
        f0=FR[0][0]; grid.setdefault((int(np.floor(f0.c.real/res)),int(np.floor(f0.c.imag/res))),[]).append(j)
    return kept,dropped,maxr
