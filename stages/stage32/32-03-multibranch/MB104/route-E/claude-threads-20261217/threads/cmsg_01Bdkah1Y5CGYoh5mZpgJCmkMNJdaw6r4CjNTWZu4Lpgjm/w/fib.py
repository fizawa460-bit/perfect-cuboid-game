# build Hurwitz fiber for types on [-d,-e,0,e,d,inf]; test X1-fixedness criteria
import random,sys
from collections import Counter
n=int(sys.argv[1]); m=(n-1)//2
types=list(map(int,sys.argv[2:8]))
exec(open('brcore.py').read())
def order(a):
    from math import lcm
    return lcm(*ctype(a))
random.seed(5)
while True:
    gs=[rinv(k) for k in types[:5]]
    pr=I
    for g in gs: pr=mul(pr,g)
    ginf=inv(pr)
    if ctype(ginf)==tuple(sorted([2]*types[5]+[1]*(n-2*types[5]))) and transitive(gs+[ginf]): break
seed=canon(tuple(gs+[ginf]))
pure=[A(j,k) for j in range(6) for k in range(j+1,6)]
X={seed:0};L=[seed];q=0
while q<len(L):
    t=L[q];q+=1
    for w in pure:
        u=canon(word(t,w))
        if u not in X: X[u]=len(L);L.append(u)
N=len(L)
X1=A(3,4)+A(0,1); R=[(1,1),(2,1),(1,1)]
res=Counter()
for t in L:
    f1=canon(word(t,X1))==t
    f2=canon(word(t,R+R))==t
    u=mul(t[0],t[1]); v=mul(t[3],t[4]); w=mul(t[1],t[2]); w2=mul(t[2],t[3])
    res[(f1,order(u)<=2 and order(v)<=2,'R2',f2,order(mul(w,t[3]))<=2)] +=1
print(n,types,'N',N,dict(res),flush=True)
