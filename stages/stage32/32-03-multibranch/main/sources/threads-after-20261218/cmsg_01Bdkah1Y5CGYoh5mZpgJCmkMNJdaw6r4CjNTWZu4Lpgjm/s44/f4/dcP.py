import sys
from anti import grid
sk=sys.argv[1]; S=int(sys.argv[2]); cmax=int(sys.argv[3]); k=int(sys.argv[4])  # number of rest faces
import itertools
def Pfails(M,S):
    g=lambda s,t:M.get((s,t),0); bad=[]; 
    for w in range(-S,S+1):
        s,t=max(0,w),max(0,-w); W=0; j=0
        while s<=S and t<=S:
            W+= g(s,t) if j%2 else -g(s,t)
            if j%2 and W<0: bad.append((s,t,W))
            s+=1;t+=1;j+=1
    return bad
cache={}
def G(c):
    c=tuple(sorted(c))
    if c not in cache: cache[c]=grid(sk,S,c)
    return cache[c]
tot=0;nb=0
for c in itertools.combinations_with_replacement(range(1,cmax+1),k):
    for i in range(k):
        c2=list(c); c2[i]+=1
        if c2[i]>cmax: continue
        A=G(c2);B=G(c)
        Dm={p:A.get(p,0)-B.get(p,0) for p in set(A)|set(B)}
        b=Pfails(Dm,S); tot+=1
        if b: nb+=1; print("fail",c,"->",c2,b[:3],flush=True)
print("pairs",tot,"failing",nb)
