# Lemma F6 check: the two solutions give finite groups (orders 24 and 60) in SO(3).
import math, itertools
def rot_pi(v):
    n=math.sqrt(sum(x*x for x in v)); u=[x/n for x in v]
    return [[2*u[i]*u[j]-(1 if i==j else 0) for j in range(3)] for i in range(3)]
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def key(A): return tuple(round(x,6) for r in A for x in r)
def closure(gens,cap=1000):
    I=[[1 if i==j else 0 for j in range(3)] for i in range(3)]
    seen={key(I):I}; frontier=[I]
    while frontier and len(seen)<=cap:
        nf=[]
        for A in frontier:
            for g in gens:
                B=mul(A,g); k=key(B)
                if k not in seen: seen[k]=B; nf.append(B)
        frontier=nf
    return len(seen)
for angs in [(1/4,1/3,1/3),(1/5,1/3,2/5)]:
    s=[math.cos(math.pi*a) for a in angs]
    gens=[rot_pi(s),rot_pi([1,0,0]),rot_pi([0,1,0])]
    print(angs,'group order',closure(gens))
