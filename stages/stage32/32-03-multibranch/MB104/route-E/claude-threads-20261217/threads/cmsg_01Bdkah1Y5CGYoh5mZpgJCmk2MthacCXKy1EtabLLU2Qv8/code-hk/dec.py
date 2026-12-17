import sys; sys.path.insert(0,'/home/user/w11/s44')
from symcount import Ncon,typ,subsplits
from math import factorial
from fractions import Fraction
from itertools import product
d=int(sys.argv[1]); m=(d-1)//2;j=(m-1)//2
T=tuple(sorted([4]*j+[2,1],reverse=True)); o=typ(d,m); t=typ(d,1)
mus=(o,t,T,T)
# list sub-profiles (component containing the t transposition) and print connected counts of each piece
seen=set()
for combo in product(*[list(subsplits(mu)) for mu in mus]):
    A=tuple(x[0] for x in combo)
    a=sum(A[0])
    if a==0 or any(sum(x)!=a for x in A): continue
    if 2 not in A[1]: continue
    if A in seen: continue
    seen.add(A)
    mm=tuple(sorted(x for x in A if any(e>1 for e in x)))
    v=Ncon(a,mm) if mm else (1 if a==1 else 0)
    if v: print(a,A,Fraction(v,factorial(a)))
