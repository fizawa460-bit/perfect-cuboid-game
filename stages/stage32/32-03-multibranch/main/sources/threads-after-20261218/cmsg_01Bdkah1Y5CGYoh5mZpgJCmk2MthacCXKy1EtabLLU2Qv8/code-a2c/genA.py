import sys
sys.argv=[sys.argv[0],'2305843009213693951']+sys.argv[1:]
import fast61 as f
from math import factorial
PR=f.PR
def H(mus):
    mus=tuple(x for x in mus if any(e>1 for e in x))
    return f.Ncon(sum(mus[0]),mus)*pow(factorial(sum(mus[0]))%PR,-1,PR)%PR
for d in map(int,sys.argv[2:]):
    m=(d-1)//2;o=f.typ(d,m)
    for a in range(1,(m+1)//2+1):
        r=m-a
        e,od=(a,r) if a%2==0 else (r,a)
        salt=H((o,f.typ(d,od),f.ttyp(d,e),f.ttyp(d,e)))
        sadj=H((o,o,o,f.typ(d,r),f.typ(d,a)))
        print(d,a,r,'alt',salt,'adj',sadj,'2alt<=adj',2*salt<=sadj,round(salt/sadj,3) if sadj else None,flush=True)
