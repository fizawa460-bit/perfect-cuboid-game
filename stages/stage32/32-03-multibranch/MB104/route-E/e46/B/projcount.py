#!/usr/bin/env python3
"""From an msolve -P 1 parametrization over F_p: count distinct points of V(I) projected to the shared
variables (C', W'_rest, W''), i.e. rank of Krylov space of g(theta)=random shared linear form mod elim(theta).
Nontrivial two-sided pairs (same normalisation) <=> projection not injective.
usage: projcount.py param.out"""
import sys,re,random,ast
import numpy as np
txt=open(sys.argv[1]).read().strip().rstrip(":")
d=ast.literal_eval(txt.replace("\n",""))
assert d[0]==0
p,nv,deg,vars_,lin,par=d[1]
elim=par[1][0][1] if isinstance(par[1][0],list) else None
# structure: par = [1, [[deg,[coeffs]], [deg,[den]] ], [[ [deg,[num]], c ], ...]]  -- be tolerant
pp=par[1]
elim=pp[0][1]; den=pp[1][1]; nums=pp[2]
assert len(den)==1, "nonconstant denominator"
P=p
def pmod(a,f):
    a=[x%P for x in a]; n=len(f)-1; inv=pow(f[-1],P-2,P)
    while len(a)-1>=n:
        c=a[-1]*inv%P; s=len(a)-1-n
        if c:
            for i in range(n+1): a[s+i]=(a[s+i]-c*f[i])%P
        a.pop()
    return a+[0]*(n-len(a))
def pmul(a,b,f):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%P
    return pmod(r,f)
def rank(M):
    M=np.array(M,dtype=np.int64)%P; r=0; rows,cols=M.shape
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i,c]: piv=i;break
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]; M[r]=M[r]*pow(int(M[r,c]),P-2,P)%P
        for i in range(rows):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%P
        r+=1
        if r==rows: break
    return r
names=vars_
shared=[i for i,v in enumerate(names) if re.match(r"^(c|wp|wq)\d",v)]
n=len(elim)-1
def count(idx,seed):
    random.seed(seed); g=[0]*n
    for i in idx:
        num=nums[i][0][1]
        r=random.randint(1,P-1)
        for k,x in enumerate(num): g[k]=(g[k]+r*x)%P
    g=pmod(g,elim)
    rows=[[1]+[0]*(n-1)]; cur=rows[0]
    for k in range(n-1):
        cur=pmul(cur,g,elim); rows.append(cur)
    return rank(rows)
allv=[i for i in range(len(nums))]
print(f"deg elim={n}; distinct points (all vars) = {count(allv,1)}; distinct projections to shared {[names[i] for i in shared]} = {count(shared,2)},{count(shared,3)}")
