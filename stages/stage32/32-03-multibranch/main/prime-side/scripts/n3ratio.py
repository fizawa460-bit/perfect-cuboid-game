import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hur import H, allparts, ind
from lemk_ref import F
p=int(sys.argv[1])
P=[L for L in allparts(p) if p not in L and L!=(1,)*p]
mx=0; arg=None; cnt=0
import itertools
for i,a in enumerate(P):
    for j in range(i,len(P)):
        b=P[j]
        need=2*p-2-ind(a)-ind(b)
        if need<1 or need>p-2: continue
        for c in P[j:]:
            if ind(c)!=need: continue
            N=H([a,b,c])
            if N==0: continue
            B=F(a)*F(b)*F(c); r=N/B; cnt+=1
            if r>mx: mx=r; arg=(a,b,c,N,B)
print(p,'types',cnt,'max n3/B',float(mx),arg)
