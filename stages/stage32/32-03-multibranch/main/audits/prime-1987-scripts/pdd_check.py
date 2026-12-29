# Independent brute-force check of Lemma P'' (PR #1987): for involution classes C_b, C_c in S_n with b+c <= n-2,
# S(n;b,c) = sum over additive products lambda of M(C_b,C_c,lambda) F(lambda) equals n F(C_b) F(C_c),
# F(lambda) = (l-1)!/|Aut lambda|.  Computed as (1/n!) sum_{(s,t), v(st)=b+c} F(type st) * z(type st).
import itertools, sys
from math import factorial
from fractions import Fraction
from collections import Counter
def cyc(q):
    n=len(q); seen=[0]*n; c=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=1; j=q[j]; l+=1
            c.append(l)
    return tuple(sorted(c,reverse=True))
def aut(t):
    r=1
    for v in Counter(t).values(): r*=factorial(v)
    return r
def F(t): return Fraction(factorial(len(t)-1),aut(t))
def z(t):
    r=aut(t)
    for x in t: r*=x
    return r
def invols(n,k):
    out=[]
    for pts in itertools.combinations(range(n),2*k):
        # perfect matchings of pts
        def pm(s):
            if not s: yield []; return
            a=s[0]
            for i in range(1,len(s)):
                for rest in pm(s[1:i]+s[i+1:]): yield [(a,s[i])]+rest
        for M in pm(list(pts)):
            q=list(range(n))
            for a,b in M: q[a]=b; q[b]=a
            out.append(tuple(q))
    return out
for n in range(5,int(sys.argv[1])+1):
    for b in range(1,n//2+1):
        for c in range(b,n//2+1):
            if b+c>n-2: continue
            Cb=invols(n,b); Cc=invols(n,c); S=Fraction(0)
            for s in Cb:
                for t in Cc:
                    st=tuple(s[t[i]] for i in range(n)); ty=cyc(st)
                    if sum(x-1 for x in ty)==b+c: S+=F(ty)*z(ty)
            S/=factorial(n)
            rhs=n*F(tuple([2]*b+[1]*(n-2*b)))*F(tuple([2]*c+[1]*(n-2*c)))
            print(n,b,c,S,rhs,'OK' if S==rhs else 'MISMATCH',flush=True)
