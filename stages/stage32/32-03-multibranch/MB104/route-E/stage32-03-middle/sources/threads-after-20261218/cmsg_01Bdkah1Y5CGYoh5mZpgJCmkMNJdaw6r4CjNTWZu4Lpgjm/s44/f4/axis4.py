from lat import *
import sys
from collections import defaultdict
S=int(sys.argv[1]);cm=int(sys.argv[2]);worst=0;info=None
for c1 in range(1,cm+1):
  for c2 in range(c1,cm+3):
    M=Cmodel(3,[c1,c2],S,S)
    D=lambda s,t: M.get((s+1,t+1),0)-M.get((s,t),0)
    load=defaultdict(int)
    for s in range(2,S-1,2):
      for t in range(2,S-1,2):
        d=D(s,t)
        if d<0:
          load[('row',s) if s>=t else ('col',t)]+= -d
    for (k,i),v in load.items():
      ax=D(i,0) if k=='row' else D(0,i)
      r=v/ax if ax>0 else 99
      if r>worst: worst=r;info=(c1,c2,k,i,v,ax)
    print(c1,c2,'worst so far',round(worst,3),info,flush=True)
