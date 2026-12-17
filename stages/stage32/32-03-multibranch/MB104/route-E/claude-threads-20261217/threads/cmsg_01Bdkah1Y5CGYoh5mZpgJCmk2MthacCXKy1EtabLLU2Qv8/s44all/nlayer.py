import sys
from tab import cnt,one2
from symcount import typ
for p in map(int,sys.argv[1:]):
    m=(p-1)//2
    for a in range(0,m+1):
        r=m-a
        if a>r: continue
        N=cnt(p,(one2(p),one2(p),typ(p,a),typ(p,a),typ(p,r),typ(p,r)))
        print(p,a,r,"N",N,"T-formula",p**3*(p*p-1)**2//576 if a==1 else '',flush=True)
