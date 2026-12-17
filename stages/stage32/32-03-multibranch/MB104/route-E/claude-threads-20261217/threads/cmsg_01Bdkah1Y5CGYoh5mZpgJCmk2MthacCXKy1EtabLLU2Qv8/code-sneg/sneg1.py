import sys
from tab import cnt
from symcount import typ
for p in map(int,sys.argv[1:]):
    m=(p-1)//2;q=tuple(sorted([4]*(m//2)+[1],reverse=True))
    print(p,cnt(p,(q,q,typ(p,1),typ(p,m-1))),flush=True)
