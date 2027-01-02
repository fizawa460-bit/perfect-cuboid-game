# transitive (connected) tuple counts with product 1, by peeling off the orbit of point 1.
# classes with cycle lengths in {1,2,4}: each class = (c4,c2,c1), 4c4+2c2+c1 = n
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fastchi import ntot as NT
from math import factorial, comb
from functools import lru_cache
def part(c): c4,c2,c1=c; return tuple([4]*c4+[2]*c2+[1]*c1)
def idx(c): return 3*c[0]+c[1]
@lru_cache(None)
def Ntot(n,S):
    if n==0: return 1
    if (sum(idx(c) for c in S))%2: return 0
    return int(NT(n,tuple(part(c) for c in S))*factorial(n))
def subs(c,n1):
    c4,c2,c1=c; out=[]
    for a4 in range(min(c4,n1//4)+1):
        for a2 in range(min(c2,(n1-4*a4)//2)+1):
            a1=n1-4*a4-2*a2
            if a1<=c1: out.append((a4,a2,a1))
    return out
def splits(S,n1):
    T=sum(idx(c) for c in S)
    opts=[sorted(subs(c,n1),key=idx) for c in S]
    mx=[max(idx(o) for o in op) if op else -1 for op in opts]
    if min(mx)<0: return
    suf=[0]*(len(S)+1)
    for i in range(len(S)-1,-1,-1): suf[i]=suf[i+1]+mx[i]
    lo=2*n1-2
    def rec(i,acc,cur):
        if i==len(S):
            if lo<=acc<=T and (acc-lo)%2==0: yield tuple(cur)
            return
        for o in opts[i]:
            a=acc+idx(o)
            if a+suf[i+1]<lo: continue
            if a>T: break
            cur.append(o); yield from rec(i+1,a,cur); cur.pop()
    yield from rec(0,0,[])
@lru_cache(None)
def Nc(n,S):
    tot=Ntot(n,S)
    if tot==0: return 0
    s=0
    for n1 in range(1,n):
        b=comb(n-1,n1-1)
        for comp in splits(S,n1):
            rest=tuple((c[0]-a[0],c[1]-a[1],c[2]-a[2]) for c,a in zip(S,comp))
            nc=Nc(n1,comp)
            if nc==0: continue
            nr=Ntot(n-n1,rest)
            if nr: s+=b*nc*nr
    return tot-s
if __name__=='__main__':
    # test: simple Hurwitz genus 0, 2n-2 transpositions: transitive = n^{n-3}(2n-2)!
    for n in (3,4,5):
        S=tuple([(0,1,n-2)]*(2*n-2))
        print(n,Nc(n,S), n**(n-3)*factorial(2*n-2) if n>=3 else None)
