import sys
from construct import compose,inv,cycles,isprime
from tree import invols,linepat
from hang import hangtree
from collections import Counter
def ct(x): return tuple(sorted((len(c) for c in cycles(x)),reverse=True))
def factor(X,n):
    # dihedral factorization X = si*s0 (compose(si,s0)) with si type (2^m,1): on each cycle choose reflections
    si=list(range(n));s0=list(range(n))
    for cyc in cycles(X):
        k=len(cyc)
        # X maps cyc[j]->cyc[j+1]; choose s0: j -> -j, si: j -> 1-j  (indices mod k); then si(s0(j))=1+j
        odd = k%2
        sh = 1 if True else 0
        for j in range(k):
            s0[cyc[j]]=cyc[(-j)%k]; si[cyc[j]]=cyc[(1-j)%k]
        if k%2==0:
            pass
    return si,s0
def tuple_from_tree(n,e):
    t=invols(n,e)
    s2=compose(t[1],t[2]);sm=compose(t[2],t[0]);X=compose(t[0],t[1])
    si,s0=factor(X,n)
    assert [si[s0[x]] for x in range(n)]==[X[x] for x in range(n)]
    return si,s0,s2,sm
def test(p,a,c):
    m=(p-1)//2;r=m-(a+c)//2
    if a>=2 and c>=2: e=hangtree(m,a,c)
    else:
        s=linepat(m,a,c); e=[(i,i+1,int(ch)) for i,ch in enumerate(s)]
    si,s0,s2,sm=tuple_from_tree(p,e)
    # types
    fi=sum(1 for x in range(p) if si[x]==x); f0=sum(1 for x in range(p) if s0[x]==x)
    # with j->1-j on even cycles: fixed points of si? j=1-j mod k -> 2j=1 none for even; s0: j=-j -> j=0,k/2 two fixed. good
    assert fi==1 and f0==p-2*r, (fi,f0)
    # product order: si*s0*s2*sm =1 (compose) -> cyclic (−2,∞,0,2); move ∞ to the end
    s0p=compose(si,compose(s0,si)); s2p=compose(si,compose(s2,si))
    idn=compose(s0p,compose(s2p,compose(si,sm))); assert all(idn[x]==x for x in range(p))
    A=ct(compose(s0p,s2p)); Bt=ct(compose(sm,s0p))
    return A!=Bt, A, Bt
if __name__=="__main__":
 P=int(sys.argv[1]);tot=good=0;bad=[]
 for p in range(5,P+1,4):
     if not isprime(p): continue
     m=(p-1)//2
     for a in range(2,m,2):
         r=m-a
         if r%2: continue
         tot+=1
         ok,A,Bt=test(p,a,a)
         good+=ok
         if not ok: bad.append((p,a,A[:4],Bt[:4]))
 print("cases",tot,"distinguished",good,"bad",bad[:6])
 print(test(13,2,2),test(13,4,4) if 4<6 else '')
