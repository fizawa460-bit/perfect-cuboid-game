# Decompose n(full,full,X,Y) by r = number of alternating cycles of s∪t (s,t full involutions), brute force over c in Y.
import sys, itertools, collections
from math import factorial
from fractions import Fraction
def perm_from_cycles(n,cycles):
    p=list(range(n))
    for cy in cycles:
        for i,x in enumerate(cy): p[x]=cy[(i+1)%len(cy)]
    return tuple(p)
def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))  # a∘b
def inv(a):
    r=[0]*len(a)
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def cycles(g):
    n=len(g); seen=[0]*n; out=[]
    for i in range(n):
        if not seen[i]:
            cy=[]; j=i
            while not seen[j]: seen[j]=1; cy.append(j); j=g[j]
            out.append(cy)
    return out
def orbits_count(gens,n):
    par=list(range(n))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for g in gens:
        for i in range(n):
            a,b=f(i),f(g[i])
            if a!=b: par[a]=b
    return len({f(i) for i in range(n)})
def involutions(n,k):
    for S in itertools.combinations(range(n),2*k):
        S=list(S)
        def match(rest):
            if not rest: yield []; return
            a=rest[0]
            for i in range(1,len(rest)):
                for m in match(rest[1:i]+rest[i+1:]): yield [(a,rest[i])]+m
        for m in match(S): yield perm_from_cycles(n,[list(e) for e in m])
def s_choices(g):
    # involutions s (exactly one fixed point) with s g s = g^{-1}, and t = s g also exactly one fixed point; yield (s, r)
    cy=cycles(g); n=len(g)
    bylen=collections.defaultdict(list)
    for c in cy: bylen[len(c)].append(c)
    # assign each cycle: self (reflection, offset k) or paired with another same-length cycle (offset k)
    res=[]
    cyl=cy
    def rec(idx, used, s, r):
        if idx==len(cyl):
            S=tuple(s)
            if sum(1 for i in range(n) if S[i]==i)!=1: return
            T=mul(S,g)
            if sum(1 for i in range(n) if T[i]==i)!=1: return
            res.append((S,r)); return
        if idx in used: rec(idx+1,used,s,r); return
        c=cyl[idx]; L=len(c)
        # self reflection: s(c[i]) = c[(k-i)%L]
        for k in range(L):
            s2=list(s)
            for i in range(L): s2[c[i]]=c[(k-i)%L]
            rec(idx+1,used|{idx},s2,r)
        # pair with later cycle of same length
        for j in range(idx+1,len(cyl)):
            if j in used or len(cyl[j])!=L: continue
            d=cyl[j]
            for k in range(L):
                s2=list(s)
                for i in range(L):
                    s2[c[i]]=d[(k-i)%L]; s2[d[(k-i)%L]]=c[i]
                rec(idx+1,used|{idx,j},s2,r+1)
    rec(0,frozenset(),list(range(n)),0)
    return res
def classsize(n,lam):
    c=collections.Counter(lam); z=1
    for a,m in c.items(): z*=a**m*factorial(m)
    return factorial(n)//z
if __name__=='__main__':
    p=int(sys.argv[1]); c=int(sys.argv[2]); lamX=[int(z) for z in sys.argv[3].split(",")]
    assert sum(lamX)==p
    # a0
    cyc=[]; pos=0
    for L in lamX: cyc.append(list(range(pos,pos+L))); pos+=L
    a0=perm_from_cycles(p,cyc)
    T=collections.Counter()
    for cc in involutions(p,c):
        g=inv(mul(a0,cc))   # s t a0 c = 1 -> s t = (a0 c)^{-1}
        for s,r in s_choices(g):
            if orbits_count([s,a0,cc],p)==1: T[r]+=1
    X=classsize(p,lamX)
    tot=0
    for r in sorted(T):
        v=Fraction(T[r]*X,factorial(p)); tot+=v
        print('r',r,'T_r',v)
    print('n',tot)
