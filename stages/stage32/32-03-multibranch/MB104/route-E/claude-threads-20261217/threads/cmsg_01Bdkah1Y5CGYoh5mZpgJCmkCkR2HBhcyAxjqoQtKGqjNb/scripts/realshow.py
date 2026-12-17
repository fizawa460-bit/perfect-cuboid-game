import sys
import realenum as R
from base import comp,ctype
def fixc(s): return sum(1 for i,x in enumerate(s) if x==i)
n,a=int(sys.argv[1]),int(sys.argv[2])
m=(n-1)//2;r=m-a;TA=R.T(n,a);TR=R.T(n,r)
# reuse enum but keep keys
res={}
import itertools
orig=R.canon
store=[]
def canon2(g):
    k=orig(g)
    if k is not None: store.append(k)
    return k
R.canon=canon2
R.enum(n,a)
keys=sorted(set(store))
for k in keys:
    s0,s1,s2=[list(x) for x in k]
    print([fixc(s) for s in (s0,s1,s2)], ctype(comp(s0,s1)),ctype(comp(s1,s2)),ctype(comp(s2,s0)))
