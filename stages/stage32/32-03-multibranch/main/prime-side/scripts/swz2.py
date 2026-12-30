import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Improved conditional (SWZ) lower bounds: count legs whose FIRST transitive piece (in a fixed order) is a bad cover.
import itertools
from fractions import Fraction
from hur import Trans, Tup, csize
from swz import M, node_classes, ind
def norm(d): return tuple(sorted(d,reverse=True))
def At(X,Y,lam):
    t=Trans((X,Y,lam))
    if t==0: return 0
    v=Fraction(t,csize(lam)); assert v.denominator==1; return int(v)
def bound4(p,data):
    best=0
    for (a,b),(c,d) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
        X,Y,Z,W=data[a],data[b],data[c],data[d]
        if ind(X)+ind(Y)==p-1: continue
        lams=set(node_classes(X,Y))&set(node_classes(Z,W))
        for first in (0,1):
            tot=0
            for lam in lams:
                if ind(X)+ind(Y)+ind(lam)!=2*p-2 and ind(Z)+ind(W)+ind(lam)!=2*p-2: pass
                A,B=M(X,Y,lam),M(Z,W,lam)
                a_t=At(X,Y,lam) if ind(X)+ind(Y)+ind(lam)==2*p-2 else 0
                b_t=At(Z,W,lam) if ind(Z)+ind(W)+ind(lam)==2*p-2 else 0
                e1,e2=int(a_t>0),int(b_t>0)
                if first==0: tot+=e1*B+e2*(A-a_t)
                else: tot+=e2*A+e1*(B-b_t)
            best=max(best,tot)
    return best
def bound5(p,data):
    best=Fraction(0)
    for c in range(5):
        others=[i for i in range(5) if i!=c]
        for pa in itertools.combinations(others,2):
            pb=tuple(i for i in others if i not in pa)
            A1=(data[pa[0]],data[pa[1]]); A3=(data[pb[0]],data[pb[1]]); C=data[c]
            if ind(A1[0])+ind(A1[1])==p-1 or ind(A3[0])+ind(A3[1])==p-1: continue
            L1=node_classes(*A1); L3=node_classes(*A3)
            pre={}
            for l1 in L1:
                for l2 in L3:
                    m1,m3=M(*A1,l1),M(*A3,l2)
                    t1=At(*A1,l1) if ind(A1[0])+ind(A1[1])+ind(l1)==2*p-2 else 0
                    t3=At(*A3,l2) if ind(A3[0])+ind(A3[1])+ind(l2)==2*p-2 else 0
                    tupc=Tup((l1,C,l2))
                    if tupc==0: continue
                    trc=Trans((l1,C,l2)) if ind(l1)+ind(C)+ind(l2)==2*p-2 else 0
                    pre[(l1,l2)]=(m1,m3,t1,t3,tupc,trc)
            for order in itertools.permutations((1,2,3)):
                tot=Fraction(0)
                for (l1,l2),(m1,m3,t1,t3,tupc,trc) in pre.items():
                    ntr={1:t1*csize(l1),2:trc,3:t3*csize(l2)}
                    seen=[]
                    for P in order:
                        pat={1:'*',2:'*',3:'*'}
                        for q in seen: pat[q]='i'
                        pat[P]='t'
                        c_=trc if pat[2]=='t' else (tupc-trc if pat[2]=='i' else tupc)
                        a_=t1 if pat[1]=='t' else (m1-t1 if pat[1]=='i' else m1)
                        b_=t3 if pat[3]=='t' else (m3-t3 if pat[3]=='i' else m3)
                        k=c_*a_*b_
                        if k and ntr[P]: tot+=Fraction(k,ntr[P])
                        seen.append(P)
                best=max(best,tot)
    return int(best)
def bound(p,data):
    data=[norm(d) for d in data if norm(d)!=(1,)*p]
    if len(data)==4: return bound4(p,data)
    if len(data)==5: return bound5(p,data)
    if len(data)==3: return 1 if Trans(tuple(data))>0 else 0
    return 0
