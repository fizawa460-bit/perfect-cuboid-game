import random,sys,itertools
n=7
def mul(a,b): return tuple(b[a[i]] for i in range(n))   # apply a then b
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
I=tuple(range(n))
def ctype(a):
    seen=set();c=[]
    for i in range(n):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=a[j];l+=1
        c.append(l)
    return tuple(sorted(c))
def rinv(k):
    p=list(range(n));random.shuffle(p);a=list(range(n))
    for t in range(k): x,y=p[2*t],p[2*t+1];a[x]=y;a[y]=x
    return tuple(a)
def transitive(gs):
    s={0};st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in s: s.add(y);st.append(y)
    return len(s)==n
def canon(t):
    best=None
    for s0 in range(n):
        lab={s0:0};order=[s0];q=0
        while q<len(order):
            x=order[q];q+=1
            for g in t:
                y=g[x]
                if y not in lab: lab[y]=len(order);order.append(y)
        c=tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in t)
        if best is None or c<best: best=c
    return best
def bmove(t,j,sgn):
    t=list(t);a,b=t[j],t[j+1]
    if sgn>0: t[j],t[j+1]=b,mul(mul(inv(b),a),b)
    else: t[j],t[j+1]=mul(mul(a,b),inv(a)),a
    return tuple(t)
def word(t,w):
    for (j,s) in w: t=bmove(t,j,s)
    return t
def A(j,k): # pure braid
    w=[(i,-1) for i in range(k-1,j,-1)]  # placeholder conj
    pre=[(i,1) for i in range(k-1,j,-1)]
    post=[(i,-1) for i in range(j+1,k)]
    return pre+[(j,1),(j,1)]+post
ks=list(map(int,sys.argv[1:5]))  # k at positions 1,i,-1,-i (cyclic)
types=[3]+ks+[3]
random.seed(1)
while True:
    gs=[rinv(k) for k in types[:5]]
    pr=I
    for g in gs: pr=mul(pr,g)
    ginf=inv(pr)
    if ctype(ginf)==tuple(sorted([2,2,2,1])) and transitive(gs+[ginf]): break
seed=canon(tuple(gs+[ginf]))
gens=[A(j,k) for j in range(6) for k in range(j+1,6)]
X={seed:0};L=[seed];q=0
while q<len(L):
    t=L[q];q+=1
    for w in gens:
        u=canon(word(t,w))
        if u not in X: X[u]=len(L);L.append(u)
perms=[tuple(X[canon(word(t,w))] for t in L) for w in gens]
import pickle;pickle.dump((L,perms),open('x_'+''.join(map(str,ks))+'.pkl','wb'))
print(ks,len(L),[ctype_ for ctype_ in [sorted(__import__('collections').Counter(len(c) for c in []))]])
from collections import Counter
def cyc(p):
    seen=set();c=Counter()
    for i in range(len(p)):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=p[j];l+=1
        c[l]+=1
    return tuple(sorted(c.items()))
for (j,k),p in zip([(j,k) for j in range(6) for k in range(j+1,6)],perms): print((j,k),cyc(p))
