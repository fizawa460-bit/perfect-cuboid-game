import sys
from fractions import Fraction
from functools import lru_cache
from collections import Counter
from itertools import product
from mn import count as tot_count, T
def submultisets(t):
    c=sorted(Counter(t).items())
    for ks in product(*[range(k+1) for l,k in c]):
        yield tuple(sorted([l for (l,k),m in zip(c,ks) for _ in range(m)],reverse=True))
def minus(t,s):
    c=Counter(t);c.subtract(Counter(s));return tuple(sorted(c.elements(),reverse=True))
@lru_cache(maxsize=None)
def tot(t1,t2,t3):
    if not t1: return Fraction(1)
    return tot_count(t1,t2,t3)
@lru_cache(maxsize=None)
def conn(t1,t2,t3):
    n=sum(t1); S=Fraction(0)
    s1s=list(submultisets(t1)); s2s=list(submultisets(t2)); s3s=list(submultisets(t3))
    by2={};by3={}
    for s in s2s: by2.setdefault(sum(s),[]).append(s)
    for s in s3s: by3.setdefault(sum(s),[]).append(s)
    for a in s1s:
        k=sum(a)
        if k==0 or k==n: continue
        for b in by2.get(k,[]):
            for c in by3.get(k,[]):
                cc=conn(a,b,c)
                if cc: S+=k*cc*tot(minus(t1,a),minus(t2,b),minus(t3,c))
    return tot(t1,t2,t3)-S/n
if __name__=="__main__":
    print(conn(T(sys.argv[1]),T(sys.argv[2]),T(sys.argv[3])))
