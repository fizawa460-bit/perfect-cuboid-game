import random, sys
from negfix import cyc_type, rand_in_class, mul, inv, transitive
p=int(sys.argv[1]); a=int(sys.argv[2]); m=(p-1)//2; b=m-a; k=m//2
c0=[4]*k+[1]; c2=[2]*a+[1]*(p-2*a); c3=sorted([2]*b+[1]*(p-2*b),reverse=True)
def canon(t):
    best=None
    for s in range(p):
        lab={s:0}; order=[s]; i=0
        while i<len(order):
            x=order[i]; i+=1
            for g in t:
                y=g[x]
                if y not in lab: lab[y]=len(order); order.append(y)
        if len(order)<p: return None
        tt=tuple(tuple(lab[g[order[j]]] for j in range(p)) for g in t)
        if best is None or tt<best: best=tt
    return best
def Q(t,i):
    t=list(t); gi,gj=t[i],t[i+1]
    # new_i = gi gj gi^-1 (apply gi^-1, gj, gi with our mul convention: mul(g,h)= g then h)
    t[i]=mul(mul(gi,gj),inv(gi)); t[i+1]=gi
    return t
random.seed(1); cls=set(); reps=[]
tries=0
while len(cls)<int(sys.argv[3]) and tries<50000000:
    tries+=1
    g0=rand_in_class(p,c0); gi=rand_in_class(p,c0); g1=rand_in_class(p,c2)
    g3=inv(mul(mul(g0,gi),g1))
    if cyc_type(g3)!=c3 or not transitive([g0,gi,g1,g3],p): continue
    c=canon([g0,gi,g1,g3])
    if c not in cls: cls.add(c); reps.append(c)
print("classes found",len(cls),"tries",tries)
# orbit under Q_i^2 (pure braids) for i=0,1,2
start=reps[0]; seen={start}; st=[start]
while st:
    t=st.pop()
    for i in range(3):
        u=Q(Q([list(g) for g in t],i),i)
        cu=canon(u)
        if cu not in seen: seen.add(cu); st.append(cu)
print("orbit size",len(seen))
