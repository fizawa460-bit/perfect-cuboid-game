import sys, itertools
from fractions import Fraction
from math import factorial
sys.setrecursionlimit(10000)
sys.path.insert(0, "../slack0/speedup-20261118"); from hurwitz_char import C
# points order (0,inf | 1,-1 | i,-i) labels (e|b|a). chi0 = label of pair index L
for n in range(int(sys.argv[1]), int(sys.argv[2])+1):
    tot=Fraction(0); cons={0:Fraction(0),1:Fraction(0),2:Fraction(0)}
    for t in itertools.product(range(n//2+1), repeat=6):
        if sum(t)!=2*n-2: continue
        h=Fraction(C(n,t),factorial(n))
        if h==0: continue
        tot+=h
        o=[n-2*x for x in t]; ol=[o[0]+o[1],o[2]+o[3],o[4]+o[5]]
        for L in range(3):
            others=[ol[k] for k in range(3) if k!=L]
            # (2,2): o_chi' = j_chi' <= 8 each, o_chi0 = j_chi0+2 <= 18 ; (1,3) side: o_chi0 = j_chi0+1 or +3 <= 19
            if max(others)<=8 and ol[L]<=19: cons[L]+=h
    print(n, f"{float(tot):.4g}", {k:f"{float(v):.4g}" for k,v in cons.items()}, flush=True)
