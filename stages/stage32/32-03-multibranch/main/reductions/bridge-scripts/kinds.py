import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import needpairs as N, itertools
from fractions import Fraction; from math import factorial
from collections import Counter
def kind(t,m):
    for x,y in N.PAIRS:
        if t[x]==m and t[y]==m:
            rest=[t[i] for i in range(6) if i not in (x,y)]; break
    c=Counter(rest)
    if sorted(rest)==[0,0,m,m]: return '{0,0,m,m}'
    if len(c)==2 and sorted(c.values())==[2,2]: return '{a,a,r,r}'
    if len(c)==4: return '3つ組'
    if len(c)==3:
        r=[v for v in c if c[v]==2][0]; a,cc=[v for v in c if c[v]==1]
        return '偶型{a,c,r,r}' if a%2==0 and cc%2==0 else '奇型{a,c,r,r}'
    return 'other'
for n in map(int,sys.argv[1:]):
    m=(n-1)//2
    types=[t for t in itertools.product(range(n//2+1),repeat=6) if sum(t)==2*n-2]
    H={}
    for t in types:
        k=tuple(sorted(t))
        if k not in H: H[k]=Fraction(N.Ncon(n,k),factorial(n))
    cls={}
    for t in types:
        if H[tuple(sorted(t))]: cls.setdefault(min(N.act(g,t) for g in N.G),[]).append(t)
    reps=sorted(cls)
    led=[(A,B) for i,A in enumerate(reps) for B in reps[i+1:] if sorted(A)==sorted(B) and all(any(X[x]==m and X[y]==m for x,y in N.PAIRS) for X in (A,B))]
    tot=Counter(kind(A,m) for A,B in led)
    need=Counter(kind(A,m) for A,B in led if any(N.admissible(n,A,t2,N.CONF['row3 (1,1) d4']) for t2 in cls[B]))
    print(n,'ledger',dict(tot),'needed(rows3,4,6)',dict(need))
