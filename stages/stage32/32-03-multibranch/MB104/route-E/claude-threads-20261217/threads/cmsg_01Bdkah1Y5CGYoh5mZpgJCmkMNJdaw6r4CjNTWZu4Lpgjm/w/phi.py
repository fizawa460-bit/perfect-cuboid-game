# For types t on [-d,-e,0,e,d,inf], Phi(z)=d^2/z maps layer t to layer t'=[t0,t3,t5,t1,t4,t2] (B: e=i d).
# Galois commutes with Phi (K-rational symmetry of B), so any Galois element has equal fixed counts on t and t'.
# Compute fixed counts of X1, R2 on t and t'.
import random,sys
n=int(sys.argv[1]); m=(n-1)//2
T=list(map(int,sys.argv[2:8]))
src=open('brcore.py').read()
def fixcounts(types):
    g=dict(n=n,random=random); exec(src,g)
    mul,inv,I,ctype,rinv,transitive,canon,word,A=[g[k] for k in 'mul inv I ctype rinv transitive canon word A'.split()]
    random.seed(5)
    while True:
        gs=[rinv(k) for k in types[:5]]
        pr=I
        for x in gs: pr=mul(pr,x)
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
    X1=A(3,4)+A(0,1); R=[(1,1),(2,1),(1,1)]
    f1=sum(canon(word(t,X1))==t for t in L); f2=sum(canon(word(t,R+R))==t for t in L)
    return len(L),f1,f2
T2=[T[0],T[3],T[5],T[1],T[4],T[2]]
print(n,T,fixcounts(T),'| Phi ->',T2,fixcounts(T2),flush=True)
