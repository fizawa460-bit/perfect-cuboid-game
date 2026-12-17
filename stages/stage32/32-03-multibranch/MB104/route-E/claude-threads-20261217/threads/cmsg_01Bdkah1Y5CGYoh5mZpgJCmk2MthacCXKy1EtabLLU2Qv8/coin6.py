import sys
from hz import *
from collections import Counter
p=int(sys.argv[1]); m=(p-1)//2
res={}
for a in product(range(m+1),repeat=4):
    if sum(a)!=2*p-2-2*m: continue
    key=tuple(sorted(a))
    if key not in res: res[key]=T(p,(m,m)+key)//factorial(p)
c=Counter(res.values())
print(p,"multisets",len(res),"coincidences",[(v,[k for k in res if res[k]==v]) for v,n in c.items() if n>1])
