import sys
A=int(sys.argv[1]); ds=list(map(int,sys.argv[2:]))
sys.argv=[sys.argv[0],'2305843009213693951']
import fast61 as f
from math import factorial
PR=f.PR
def sym(x): return x if x<PR//2 else x-PR
def H(mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    return sym(f.Ncon(sum(mus[0]),mus)*pow(factorial(sum(mus[0]))%PR,-1,PR)%PR)
for d in ds:
    m=(d-1)//2;o=f.typ(d,m);a=A;r=m-a
    e,od=(a,r) if a%2==0 else (r,a)
    print(d,H((o,f.typ(d,od),f.ttyp(d,e),f.ttyp(d,e))),H((o,o,o,f.typ(d,r),f.typ(d,a))),flush=True)
