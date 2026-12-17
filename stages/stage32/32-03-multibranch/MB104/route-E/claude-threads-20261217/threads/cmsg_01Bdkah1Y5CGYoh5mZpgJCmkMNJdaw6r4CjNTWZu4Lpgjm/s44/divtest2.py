from fastN import H,typ
import sys
from itertools import combinations_with_replacement as cwr
p=int(sys.argv[1]);m=(p-1)//2;res=[]
for k in (4,5,6):
  for ks in cwr(range(1,m+1),k):
    if sum(ks)!=4*m: continue
    v=H(p,tuple(typ(p,x) for x in ks))
    if v: res.append((ks,v%p,v))
for x in res: print(x)
