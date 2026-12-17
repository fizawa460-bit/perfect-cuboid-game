import numpy as np
from basis import mul,pw,N,sig
th=[0]*N
for k in range(-20,21):
    if k*k<N: th[k*k]+=1
F=[0]+[sum(d for d in range(1,n+1) if n%d==0 and d%2) if n%2 else sum(d for d in range(1,n+1) if n%d==0 and d%2) for n in range(1,N)]
F=[0]+[ sum(d for d in range(1,n+1) if n%d==0 and (n//d)%2==1) for n in range(1,N)]
def E(s): return [1 if n==0 else (-24*sig(n//s) if n%s==0 else 0) for n in range(N)]
Es={1:E(1),2:E(2),4:E(4)}
B2={}
TH=[pw(th,k) for k in range(9)];FF=[pw(F,j) for j in range(3)]
for k in range(0,9):
    for j in range(0,3):
        w=k/2+2*j
        if w>4 or w==0: continue
        base=mul(TH[k],FF[j])
        B2[(k,j,0)]=base
        for s in (1,2,4):
            if w+2<=4: B2[(k,j,'E%d'%s)]=mul(Es[s],base)
for s in (1,2,4):
    for s2 in (1,2,4):
        if s<=s2: B2[(0,0,'E%dE%d'%(s,s2))]=mul(Es[s],Es[s2])
for k in list(B2):
    v=B2[k];B2[k]=[x if n%4==1 else 0 for n,x in enumerate(v)]
