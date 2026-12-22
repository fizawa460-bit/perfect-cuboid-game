import sys
sys.argv=[sys.argv[0],'2305843009213693951']
import fast61 as f
from math import factorial
PR=f.PR
def sym(x): return x if x<PR//2 else x-PR
def H(mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    return sym(f.Ncon(sum(mus[0]),mus)*pow(factorial(sum(mus[0]))%PR,-1,PR)%PR)
for d in range(5,30,2):
    m=(d-1)//2;o=f.typ(d,m);R3=f.typ(d,m-1);tau=f.typ(d,1);T1=tuple([4]+[2]*(m-2)+[1])
    X=H((o,o,o,R3,tau));Y=H((o,o,R3,T1))
    print(d,X,Y,X-2*Y,flush=True)
