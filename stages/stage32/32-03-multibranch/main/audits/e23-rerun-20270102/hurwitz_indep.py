# Independent recount of the Hurwitz numbers used by certify.py (different method: explicit 6-tuples, 6th factor forced)
import itertools, sys
from fractions import Fraction
from math import factorial
def perms_of_type(n, t):
    out=[]
    for pairs in itertools.combinations(itertools.combinations(range(n),2), t):
        pts=[x for p in pairs for x in p]
        if len(set(pts))!=2*t: continue
        g=list(range(n))
        for a,b in pairs: g[a]=b; g[b]=a
        out.append(tuple(g))
    return sorted(set(out))
def comp(g,h): return tuple(g[h[x]] for x in range(len(g)))   # g after h
def inv(g):
    r=[0]*len(g)
    for i,x in enumerate(g): r[x]=i
    return tuple(r)
def transitive(gs,n):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==n
def H(n):
    T={t:perms_of_type(n,t) for t in range(n//2+1)}
    Tset={t:set(v) for t,v in T.items()}
    res={}
    for prof in itertools.product(range(n//2+1),repeat=6):
        if sum(prof)!=2*n-2: continue
        cnt=0
        for gs in itertools.product(*[T[t] for t in prof[:5]]):
            p=tuple(range(n))
            for g in gs: p=comp(p,g)      # g1 g2 ... g5 (applied right to left)
            g6=inv(p)
            if g6 in Tset[prof[5]] and transitive(list(gs)+[g6],n): cnt+=1
        res[prof]=Fraction(cnt,factorial(n))
    return res
if __name__=='__main__':
    sys.path.insert(0,sys.argv[1])
    from hurwitz_exact import hurwitz
    for n in (3,4,5):
        a=H(n); b=hurwitz(n)
        nz={k:v for k,v in a.items() if v}
        print(n, 'profiles', len(a), 'nonzero', len(nz), 'agree', a==b, 'total', sum(a.values()))
