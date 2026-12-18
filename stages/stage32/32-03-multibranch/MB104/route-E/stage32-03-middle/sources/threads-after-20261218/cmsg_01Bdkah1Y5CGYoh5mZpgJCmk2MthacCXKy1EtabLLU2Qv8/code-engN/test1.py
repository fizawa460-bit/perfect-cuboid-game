import sys,pickle
from fractions import Fraction
from engN import Eng
PR=2305843009213693951
def rat(x):
    x%=PR
    for den in range(1,200000):
        n=x*den%PR
        if n<10**9: return str(Fraction(n,den))
        if PR-n<10**9: return str(Fraction(n-PR,den))
    return '?'
Q=int(sys.argv[1]);C=eval(sys.argv[2])
E=Eng(2,PR,Q,C)
for rs,K in [((0,),(1,)),((1,),(1,)),((0,),(2,)),((1,),(2,)),((0,0),(2,2)),((0,1),(2,2))]:
    print(rs,K,[rat(x) for x in E.coef(rs,K)],flush=True)
