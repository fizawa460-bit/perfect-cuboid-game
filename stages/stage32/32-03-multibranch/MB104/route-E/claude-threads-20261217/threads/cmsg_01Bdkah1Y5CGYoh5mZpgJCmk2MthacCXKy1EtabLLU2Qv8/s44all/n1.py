import sys
from tab import cnt,one2
from symcount import typ
p=int(sys.argv[1]);a=int(sys.argv[2]);m=(p-1)//2;r=m-a
print(p,a,r,cnt(p,(one2(p),one2(p),typ(p,a),typ(p,a),typ(p,r),typ(p,r))),flush=True)
