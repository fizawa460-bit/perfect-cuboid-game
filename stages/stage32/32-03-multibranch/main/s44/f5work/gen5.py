# generic: structures file with K rest faces; build disjoint start/end events, symbolic over (s,t,c1..cK,1)
import itertools, pickle, sys
from fractions import Fraction as Fr
def load(fn):
    S=[]
    for l in open(fn):
        p=l.split(); m=int(p[0])
        idx=lambda c:{'a':0,'b':1}.get(c, 2+int(c) if c.isdigit() else None)
        S.append((m,[(idx(e[0]),idx(e[1])) for e in p[1:]]))
    return S
def bd(E,v,F):
    f=[0]*F
    for (u,w),x in zip(E,v): f[u]+=x; f[w]+=x
    return f
def chainv(E,F):
    best=None
    tgt=[1,1]+[0]*(F-2)
    for v in itertools.product((-1,0,1),repeat=len(E)):
        if bd(E,v,F)==tgt:
            k=(sum(map(abs,v)), sum(1 for x in v if x<0))
            if best is None or k<best[0]: best=(k,v)
    return best[1]
def solve(M,R,F):
    k=len(M[0]); rows=[[list(map(Fr,M[i])),[Fr(v) for v in R[i]]] for i in range(F)]
    piv=[]; ri=0
    for c in range(k):
        p=next((i for i in range(ri,F) if rows[i][0][c]!=0),None)
        if p is None: continue
        rows[ri],rows[p]=rows[p],rows[ri]
        f=rows[ri][0][c]; rows[ri][0]=[a/f for a in rows[ri][0]]; rows[ri][1]=[a/f for a in rows[ri][1]]
        for i in range(F):
            if i!=ri and rows[i][0][c]!=0:
                g=rows[i][0][c]
                rows[i][0]=[a-g*b for a,b in zip(rows[i][0],rows[ri][0])]
                rows[i][1]=[a-g*b for a,b in zip(rows[i][1],rows[ri][1])]
        piv.append(c); ri+=1
    cons=[rows[i][1] for i in range(ri,F) if any(rows[i][1])]
    free=[c for c in range(k) if c not in piv]
    return piv,free,rows[:ri],cons
def build(fn,K):
    F=K+2; NV=2+K+1
    out=[]
    for gi,(m,E) in enumerate(load(fn)):
        v=chainv(E,F)
        neg=[i for i,x in enumerate(v) if x<0]; pos=[i for i,x in enumerate(v) if x>0]
        for pi in itertools.permutations(range(K)):
            def ev(fix1):
                U=[i for i in range(len(E)) if i not in fix1]
                M=[[0]*len(U) for _ in range(F)]
                R=[[0]*NV for _ in range(F)]; R[0][0]=1; R[1][1]=1
                for k in range(K): R[2+k][2+pi[k]]=2
                for j,i in enumerate(U):
                    u,w=E[i]; M[u][j]+=1; M[w][j]+=1
                for i in fix1:
                    u,w=E[i]; R[u][NV-1]-=1; R[w][NV-1]-=1
                piv,free,rows,cons=solve(M,R,F)
                ys=[(U[piv[k]],rows[k][1],[rows[k][0][f] for f in free]) for k in range(len(piv))]
                return [U[f] for f in free],cons,ys
            for i in neg:
                fr,cons,ys=ev((i,)); out.append(dict(g=gi,pi=pi,kind='END',w=m,free=fr,cons=cons,ys=ys,ge2=[]))
            for k,e in enumerate(pos):
                fr,cons,ys=ev((e,)); out.append(dict(g=gi,pi=pi,kind='START',w=m,free=fr,cons=cons,ys=ys,ge2=pos[:k]))
    return out
if __name__=="__main__":
    fn,K,outfn=sys.argv[1],int(sys.argv[2]),sys.argv[3]
    D=build(fn,K); pickle.dump(D,open(outfn,'wb'))
    from collections import Counter
    print(len(D), Counter((o['kind'],len(o['free']),len(o['cons'])) for o in D))
