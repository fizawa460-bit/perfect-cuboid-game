import sys
from flip2 import run
from omall import mk
def parts_list(n,minp):
    def rec(n,mx):
        if n==0: yield (); return
        for k in range(min(n,mx),0,-1):
            for r in rec(n-k,k): yield (k,)+r
    return [p for p in rec(n,n) if len(p)>=minp]
N=int(sys.argv[1])
for p in parts_list(N,2):
    t=len(p)-2+1
    if t<2: continue
    n,nu=mk(p)
    # faces: cycles start indices
    starts=[];s=0
    for k in p: starts.append(s); s+=k
    for i in range(len(p)):
      for j in range(len(p)):
        if i==j: continue
        if j<i and p[j]==p[i]: continue
        r=run(p,starts[i],starts[j])
        if r['WB'][0]: print(p,i,j,r,flush=True)
