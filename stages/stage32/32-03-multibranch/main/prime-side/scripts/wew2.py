# Two-sided version: near a tame boundary, bad = sum over node classes of (prod n_i - prod g_i), all pieces 3-point,
# g_i = n_i - B_i with B_i the Wewers-count bad number (outer pieces counted in pairs: bad pairs = B*p!/|C_l|).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import itertools, ast
from math import factorial
from fractions import Fraction
from hur import Trans, H, csize
from swz import M, node_classes, ind
from wew import B_exact
from symfix import layers
def norm(d): return tuple(sorted(d,reverse=True))
def Bc(p,tau):
    if any(p in L for L in tau): return None
    return int(B_exact(p,tuple(tau)))
def outer(p,x,y,l):
    """(pairs, bad pairs) for outer piece (x,y) with node class l"""
    m=M(x,y,l)
    tr=Trans((x,y,l))
    if tr==0: return m,Fraction(0)
    b=Bc(p,(x,y,l))
    if b is None: return m,Fraction(tr,csize(l))   # wild piece: all bad (cannot happen for tame nodes)
    return m,Fraction(b*factorial(p),csize(l))
def central(p,tau):
    n=H(tuple(tau))
    if n==0: return 0,0
    b=Bc(p,tau)
    return n,b
def bound2(p,data):
    data=[norm(d) for d in data if norm(d)!=(1,)*p]
    r=len(data); best=Fraction(0)
    if r==3:
        n,b=central(p,data); return b
    if r==4:
        for (a,b_),(c,d) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
            for (x,y),(z,w) in [((a,b_),(c,d)),((c,d),(a,b_))]:
                X,Y,Z,W=data[x],data[y],data[z],data[w]
                if ind(X)+ind(Y)==p-1: continue
                tot=Fraction(0)
                for lam in node_classes(Z,W):
                    if ind(X)+ind(Y)+ind(lam)!=2*p-2: continue
                    n,bb=central(p,(X,Y,lam))
                    if n==0: continue
                    mo,bo=outer(p,Z,W,lam)
                    tot+=mo*n-(mo-bo)*(n-bb)
                best=max(best,tot)
        return best
    if r==5:
        for c in range(5):
            others=[i for i in range(5) if i!=c]
            for pa in itertools.combinations(others,2):
                pb=tuple(i for i in others if i not in pa)
                A=(data[pa[0]],data[pa[1]]); Bp=(data[pb[0]],data[pb[1]])
                if ind(A[0])+ind(A[1])==p-1 or ind(Bp[0])+ind(Bp[1])==p-1: continue
                tot=Fraction(0)
                for l1 in node_classes(*A):
                    for l2 in node_classes(*Bp):
                        if ind(l1)+ind(data[c])+ind(l2)!=2*p-2: continue
                        n,bb=central(p,(l1,data[c],l2))
                        if n==0: continue
                        m1,b1=outer(p,*A,l1); m2,b2=outer(p,*Bp,l2)
                        tot+=m1*m2*n-(m1-b1)*(m2-b2)*(n-bb)
                best=max(best,tot)
        return best
    if r==6:
        pairings=set()
        for perm in itertools.permutations(range(6)):
            pairings.add(tuple(sorted([tuple(sorted(perm[0:2])),tuple(sorted(perm[2:4])),tuple(sorted(perm[4:6]))])))
        for P in pairings:
            prs=[(data[i],data[j]) for i,j in P]
            if any(ind(x)+ind(y)==p-1 for x,y in prs): continue
            tot=Fraction(0)
            L=[node_classes(*pr) for pr in prs]
            for l1 in L[0]:
                for l2 in L[1]:
                    for l3 in L[2]:
                        if ind(l1)+ind(l2)+ind(l3)!=2*p-2: continue
                        n,bb=central(p,(l1,l2,l3))
                        if n==0: continue
                        o=[outer(p,*prs[0],l1),outer(p,*prs[1],l2),outer(p,*prs[2],l3)]
                        tot+=o[0][0]*o[1][0]*o[2][0]*n-(o[0][0]-o[0][1])*(o[1][0]-o[1][1])*(o[2][0]-o[2][1])*(n-bb)
            best=max(best,tot)
        return best
    return 0
if __name__=="__main__":
    p=int(sys.argv[1])
    for line in open(sys.argv[2]):
        if not (line.startswith('(') and 'NO' in line): continue
        T=ast.literal_eval(line.split(' |H|')[0]); hs=int(line.split('|H| ')[1].split()[0]); ex=int(line.split('exact ')[1].split()[0])
        AT,subs,fix,exact=layers(p,T)
        for S in subs:
            if len(S)!=hs or exact[S]!=ex: continue
            lb=max(bound2(p,list(d)) for d,h in fix[S][1])
            big=fix[S][0]-ex
            print(T,'|H|',hs,'exact',ex,'bigger',big,'two-sided LB',float(lb),'OK' if lb>big else 'NO',[ (len(x),x) for x in [fix[S][1][0][0]]],flush=True)
            break
