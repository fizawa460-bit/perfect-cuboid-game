import sys, itertools
from fractions import Fraction
from math import factorial
sys.path.insert(0, "../slack0/speedup-20261118"); from hurwitz_char import C
for n in map(int, sys.argv[1:]):
    tot=Fraction(0); cons=Fraction(0)
    for t in itertools.product(range(n//2+1), repeat=6):
        if sum(t)!=2*n-2: continue
        h=Fraction(C(n,t),factorial(n))
        if h==0: continue
        o=[n-2*x for x in t]; ol=[o[0]+o[1],o[2]+o[3],o[4]+o[5]]
        # chi0 = e (pair 0); (2,2): o'=j',o''=j'' each <=8, o'+o''=2g'+2 in [2n-14,16]
        s=ol[1]+ol[2]
        if ol[1]<=8 and ol[2]<=8 and 2*n-14<=s<=16: cons+=h
    print(n, f"{float(cons):.4g}", flush=True)
