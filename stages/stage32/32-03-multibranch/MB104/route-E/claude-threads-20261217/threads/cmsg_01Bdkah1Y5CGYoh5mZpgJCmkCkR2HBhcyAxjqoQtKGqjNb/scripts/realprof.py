import sys,realenum as R
from collections import Counter
store=[];orig=R.canon
def c2(g):
    k=orig(g)
    if k is not None: store.append(k)
    return k
R.canon=c2
n,a=int(sys.argv[1]),int(sys.argv[2]);R.enum(n,a)
C=Counter()
for k in set(store):
    fx=[sum(1 for x in range(n) if s[x]==x) for s in k]
    E=sum((n-f)//2 for f in fx)
    C[(tuple(fx),E-n+1)]+=1
for x,v in sorted(C.items()): print(x,v)
