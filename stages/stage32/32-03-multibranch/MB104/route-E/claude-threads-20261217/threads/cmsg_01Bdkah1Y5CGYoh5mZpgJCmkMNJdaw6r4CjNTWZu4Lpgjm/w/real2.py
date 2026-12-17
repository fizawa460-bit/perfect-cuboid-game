# Real covers w.r.t. y -> 1/conj(y) (unit circle real).  w-coords: real points -1(y=-i),0(y=1),1(y=i),inf(y=-1); q=i (y=0), qbar=-i (y=inf).
# tuple order (nu=qbar, l1=-1, l2=0, l3=1, mu=q, om=inf), relation g_nu g_l1 g_l2 g_l3 g_mu g_om = 1.
# conj: nu<->mu, l1->l1, l2->l1 l2 l1, l3->(l1 l2) l3 (l1 l2)^-1, om->om.
import random,sys
n=int(sys.argv[1]); m=(n-1)//2
k1,km1,ki,kmi=map(int,sys.argv[2:6])
rot=int(sys.argv[7]); R=[kmi,k1,ki,km1]; R=R[rot:]+R[:rot]; types=[m,R[0],R[1],R[2],m,R[3]]
exec(open('brcore.py').read())
random.seed(int(sys.argv[6]) if len(sys.argv)>6 else 5)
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
def conj(t):
    nu,l1,l2,l3,mu,om=t
    a=mul(l1,l2)
    s=(mu,l1,mul(mul(l1,l2),l1),mul(mul(a,l3),inv(a)),nu,om)
    pr=I
    for g in s: pr=mul(pr,g)
    assert pr==I
    return canon(s)
img=[X.get(conj(t),-1) for t in L]
assert -1 not in img
assert all(img[img[i]]==i for i in range(len(L)))
r=sum(img[i]==i for i in range(len(L)))
print(n,'label(k1,k-1,ki,k-i)=',(k1,km1,ki,kmi),'N',len(L),'real',r,flush=True)
