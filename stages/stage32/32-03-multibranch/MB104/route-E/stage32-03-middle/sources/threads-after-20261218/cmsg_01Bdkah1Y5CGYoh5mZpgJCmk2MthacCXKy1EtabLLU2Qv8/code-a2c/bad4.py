import sys
sys.argv=[sys.argv[0],'2305843009213693951']
import fast61 as f
from math import factorial
PR=f.PR
def sym(x): return x if x<PR//2 else x-PR
def H(mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    return sym(f.Ncon(sum(mus[0]),mus)*pow(factorial(sum(mus[0]))%PR,-1,PR)%PR)
def ty(d,c): return tuple(sorted(list(c)+[1]*(d-sum(c)),reverse=True))
for d in range(11,34,2):
    m=(d-1)//2;o=f.typ(d,m);R=f.typ(d,m-4)
    sadj=H((o,o,o,R,ty(d,(2,2,2,2))))
    bad=9*H((o,o,o,R,ty(d,(3,3))))+4*H((o,o,o,R,ty(d,(4,2))))+5*H((o,o,o,R,ty(d,(5,))))+6*H((o,o,o,R,ty(d,(3,2,2))))
    print(d,sadj,bad,round(bad/sadj,3),'need<10',flush=True)
