import numpy as np, glob, sys, os, itertools
from fractions import Fraction
def group():
    G=set()
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product([1,-1],repeat=3):
            P=np.zeros((3,3),int)
            for i in range(3): P[perm[i],i]=sg[i]
            if round(np.linalg.det(P))!=1: continue
            m=[0]*6
            for a in range(3):
                for k,s in enumerate((1,-1)):
                    v=np.zeros(3,int); v[a]=s; w=P@v
                    b=int(np.nonzero(w)[0][0]); m[2*a+k]=2*b+(0 if w[b]==1 else 1)
            G.add(tuple(m))
    return G
G=group()
def orbit(prof):
    o=set()
    for g in G:
        t=[0]*6
        for i in range(6): t[g[i]]=prof[i]
        o.add(tuple(t))
    return len(o)
def canon(T):
    N,k,n=T.shape
    ar=np.arange(N)
    best=None; cnt_eq=np.zeros(N,np.int16)
    for s in range(n):
        new=-np.ones((N,n),np.int8); q=np.zeros((N,n),np.int8)
        new[ar,s]=0; q[:,0]=s; c=np.ones(N,np.int8)
        for step in range(n):
            x=q[:,step]
            for i in range(k):
                y=T[ar,i,x]
                isnew=new[ar,y]<0
                idx=ar[isnew]
                new[idx,y[isnew]]=c[isnew]
                q[idx,c[isnew]]=y[isnew]
                c[isnew]+=1
        assert (c==n).all()   # transitive
        # relabel: sigma'[new[x]] = new[sigma[x]]
        R=np.empty_like(T)
        for i in range(k):
            tgt=np.take_along_axis(new,T[:,i,:].astype(np.int64),axis=1)   # new[sigma[x]]
            np.put_along_axis(R[:,i,:],new.astype(np.int64),tgt,axis=1)
        R=R.reshape(N,k*n)
        if best is None: best=R; cnt_eq[:]=1
        else:
            diff=R!=best
            first=diff.argmax(axis=1); anyd=diff.any(axis=1)
            less=anyd & (R[ar,first]<best[ar,first])
            eq=~anyd
            cnt_eq[eq]+=1
            best[less]=R[less]; cnt_eq[less]=1
    return best,cnt_eq
def check(tag,T):
    N,k,n=T.shape
    prof=tuple(int(c) for c in tag)
    T=T.astype(np.int8)
    ar=np.arange(N)[:,None]
    # involution, t count, product 1
    for i in range(k):
        S=T[:,i,:].astype(np.int64)
        assert (np.take_along_axis(S,S,axis=1)==np.arange(n)).all(), "not involution"
        t=((S!=np.arange(n)).sum(axis=1))//2
        assert (t==prof[i]).all(), f"profile mismatch at {i}"
    P=np.tile(np.arange(n),(N,1))
    for i in (0,2,5,1,3,4):
        P=np.take_along_axis(T[:,i,:].astype(np.int64),P,axis=1)
    assert (P==np.arange(n)).all(), "product != 1"
    best,ce=canon(T)
    v=np.ascontiguousarray(best).view(np.dtype((np.void,best.shape[1])))
    nu=len(np.unique(v))
    w=sum(Fraction(1,int(a)) for a in np.unique(ce)[:0]) 
    from collections import Counter
    cc=Counter(ce.tolist()); w=sum(Fraction(m,a) for a,m in cc.items())
    return N,nu,w,orbit(prof),cc
if __name__=="__main__":
    tot=Fraction(0); totrep=Fraction(0)
    for b in sys.argv[1:]:
        tag=os.path.basename(b)[len('pack_9_'):]
        data=b''.join(open(p,'rb').read() for p in sorted(glob.glob(b+'.parts/part_*')))
        open(f't_{tag}.npz','wb').write(data)
        z=np.load(f't_{tag}.npz'); T=z['tuples']
        N,nu,w,o,cc=check(tag,T); os.remove(f't_{tag}.npz')
        print(tag,"N",N,"distinct",nu,"weighted",w,"orbit",o,"packcheck",z['check'][2],dict(cc),flush=True)
        tot+=w*o; totrep+=w
    print("TOTAL weighted reps",totrep,"all images",tot)
