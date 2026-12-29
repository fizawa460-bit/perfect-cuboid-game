import sys; sys.path.insert(0,'/home/user/ps')
from invpair import S2
from math import comb
for p in [int(x) for x in sys.argv[1:]]:
  m=(p-1)//2; worst=None
  for b in range(2,m,2):
    for c in range(2,m,2):
      if b+c>p-2: continue
      Fb=comb((p-b-1)//2,b//2); Fc=comb((p-c-1)//2,c//2)
      r=S2(p,b,c)/(Fb*Fc)
      if worst is None or r<worst[0]: worst=(r,b,c)
  print(p,float(worst[0]) if worst else None,worst[1:] if worst else None,flush=True)
