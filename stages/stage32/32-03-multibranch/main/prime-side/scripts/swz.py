import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Conditional (Song-Wen-Zhang) lower bound on bad legs via tame tripod degeneration (ab)(cd)(ef).
import sys, itertools
from functools import lru_cache
from fractions import Fraction
from math import factorial
from hur import chi, allparts, csize, Trans, tk
@lru_cache(None)
def M(x,y,lam):
    """#{(s,t) in C_x x C_y : s t = g}, g of class lam"""
    p=sum(lam); s=Fraction(0)
    for mu in allparts(p):
        d=chi(mu,(1,)*p)
        a=chi(mu,x)
        if a==0: continue
        b=chi(mu,y)
        if b==0: continue
        s+=Fraction(a*b*chi(mu,lam),d)
    v=s*csize(x)*csize(y)/factorial(p)
    assert v.denominator==1
    return int(v)
def ind(l): return sum(l)-len(l)
@lru_cache(None)
def node_classes(x,y):
    p=sum(x)
    return tuple(lam for lam in allparts(p) if p not in lam and ind(lam)<=ind(x)+ind(y) and (ind(lam)-ind(x)-ind(y))%2==0 and M(x,y,lam)>0)
def H3(a,b,c):
    t=Trans(tuple(sorted(x,reverse=True) for x in (a,b,c)) if False else (a,b,c))
    return t
def tripod_bound(p,classes,need=None):
    """classes: list of 6 partitions. max over pairings of sum_{tau transitive} prod M_j"""
    best=0; bestpair=None
    idx=list(range(6))
    pairings=set()
    for perm in itertools.permutations(idx):
        P=tuple(sorted([tuple(sorted(perm[0:2])),tuple(sorted(perm[2:4])),tuple(sorted(perm[4:6]))]))
        pairings.add(P)
    for P in pairings:
        prs=[(classes[i],classes[j]) for i,j in P]
        if any(ind(x)+ind(y)==p-1 for x,y in prs): continue   # only then can a node be a p-cycle
        tot=0
        L=[node_classes(*pr) for pr in prs]
        for l1 in L[0]:
            for l2 in L[1]:
                for l3 in L[2]:
                    if ind(l1)+ind(l2)+ind(l3)!=2*p-2: continue
                    if Trans((l1,l2,l3))==0: continue
                    tot+=M(*prs[0],l1)*M(*prs[1],l2)*M(*prs[2],l3)
                    if need is not None and tot>need: return tot,P
        if tot>best: best=tot; bestpair=P
    return best,bestpair
if __name__=="__main__":
    import ast
    p=int(sys.argv[1]); log=sys.argv[2]
    m=(p-1)//2
    for line in open(log):
        if line.startswith('(') and "|H| 1 " in line and 'open' in line:
            T=ast.literal_eval(line.split(' |H|')[0])
            bigger=int(line.split('bigger ')[1].split()[0]); exact=int(line.split('exact ')[1].split()[0])
            b,P=tripod_bound(p,[tk(p,k) for k in T])
            print(T,'exact',exact,'sym',bigger,'Ntri',b,'pairing',P,'OK' if b>bigger else 'NO')
