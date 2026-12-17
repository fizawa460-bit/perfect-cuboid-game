import sys,realenum as R
from base import comp,ctype
store=[];orig=R.canon
def c2(g):
    k=orig(g)
    if k is not None: store.append(k)
    return k
R.canon=c2
n,a=int(sys.argv[1]),int(sys.argv[2]);R.enum(n,a)
for k in sorted(set(store)):
    print("----")
    for i,s in enumerate(k):
        print(" s%d"%i,[(x,s[x]) for x in range(n) if s[x]>x],"fix",[x for x in range(n) if s[x]==x])
