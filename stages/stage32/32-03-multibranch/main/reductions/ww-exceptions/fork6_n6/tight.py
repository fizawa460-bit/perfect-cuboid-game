# n=6, p=5, rows 3/4, (S), exotic N: check the solution bookkeeping of f1 = tau f2 over all tau in V4 is exactly tight.
exec(open('exotic5.py').read().split("from collections import Counter")[0])
from collections import Counter
res=Counter()
for M in els:
    T=[x for x in B if lab[ap(M,x)]==lab[x]]
    if len(T)!=3: continue
    for t0 in V4:
        A=mul(t0,M); a,b,c,d=A
        tr=(a+d)%p; det=(a*d-b*c)%p
        disc=(tr*tr-4*det)%p
        ell = disc!=0 and pow(disc,(p-1)//2,p)==p-1   # irreducible char poly: two conjugate fixed points in F25\F5
        if not ell: continue
        # each c in T fixed by exactly two tau; tau0 fixes none in F5
        cnt=Counter(x for t in V4 for x in fix(mul(t,M)) )
        assert all(cnt[x]==2 for x in T) and not fix(A)
        # solutions of f1=tau f2: zeta-directions over c in T: 5 for each fixing tau; U' (other fixed pt of tau0 N): 5;
        # U*: tau0 -> 5 (ord of reduction) + 2 (poles) = 7; tau != tau0 -> 0 + 2 = 2.
        total = sum(5*cnt[x] for x in T) + 5 + 7 + 3*2
        coinc = 13; extras = total - 2*coinc
        res[(total,extras)]+=1
print(res)   # expect {(48,22): 32}: 48 = 4*12, extras 22 = 48-26, no slack
