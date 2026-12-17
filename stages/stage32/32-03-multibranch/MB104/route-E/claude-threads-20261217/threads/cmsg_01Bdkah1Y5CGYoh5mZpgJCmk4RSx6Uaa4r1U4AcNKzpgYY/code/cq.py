from fractions import Fraction as F
import itertools
def parts(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for p in parts(n-k,k): yield (k,)+p
def content(l): return sum(j-i for i,r in enumerate(l) for j in range(r))
def quot(l,N,nb):
    lam=list(l)+[0]*(nb-len(l))
    beta=[lam[i]+nb-1-i for i in range(nb)]
    res=[]
    for r in range(N):
        ys=sorted([b//N for b in beta if b%N==r],reverse=True)
        k=len(ys)
        mu=[ys[i]-(k-1-i) for i in range(k)]
        res.append(([x for x in mu if x>0],k))
    return res
def core(l,N,nb):
    q=quot(l,N,nb); return tuple(k for _,k in q)
for N2check in [0]:
    pass
nb=48
rows={}
for n in range(0,26):
    for l in parts(n):
        q=quot(l,4,nb); key=tuple(k for _,k in q)
        rows.setdefault(key,[]).append((l,q))
import sys
def p1(m): return F(sum(m))-F(1,24)
def p2(m): return 2*content(m)
for key,R in rows.items():
    if len(R)<40: continue
    # fit alpha_r,K from data: c - 8 sum p2 = 4 sum alpha_r p1 + K
    # solve exactly using 5 independent rows via Gaussian elim over fractions
    A=[];b=[]
    for l,q in R:
        A.append([4*p1(m) for m,_ in q]+[F(1)]); b.append(F(content(l))-8*sum(p2(m) for m,_ in q))
    # least: pick rows greedily
    import copy
    M=[];rhs=[]
    def rank(Mx):
        Mx=[r[:] for r in Mx];rk=0;cols=len(Mx[0])
        for c in range(cols):
            piv=next((i for i in range(rk,len(Mx)) if Mx[i][c]!=0),None)
            if piv is None: continue
            Mx[rk],Mx[piv]=Mx[piv],Mx[rk]
            for i in range(len(Mx)):
                if i!=rk and Mx[i][c]!=0:
                    f=Mx[i][c]/Mx[rk][c]; Mx[i]=[a-f*bb for a,bb in zip(Mx[i],Mx[rk])]
            rk+=1
        return rk
    for i in range(len(A)):
        if rank(M+[A[i]])>len(M): M.append(A[i]); rhs.append(b[i])
        if len(M)==5: break
    # solve
    Mx=[r[:]+[v] for r,v in zip(M,rhs)]
    n=len(Mx)
    for c in range(n):
        piv=next(i for i in range(c,n) if Mx[i][c]!=0); Mx[c],Mx[piv]=Mx[piv],Mx[c]
        for i in range(n):
            if i!=c and Mx[i][c]!=0:
                f=Mx[i][c]/Mx[c][c]; Mx[i]=[a-f*bb for a,bb in zip(Mx[i],Mx[c])]
    sol=[Mx[i][n]/Mx[i][i] for i in range(n)]
    bad=sum(1 for a,v in zip(A,b) if sum(x*y for x,y in zip(a,sol))!=v)
    # L check
    badL=0;Lconst=set()
    for l,q in R:
        lam=list(l)+[0]*(nb-len(l)); beta=[lam[i]+nb-1-i for i in range(nb)]
        nus=[0,0];nn=[0,0]
        for x in sorted(beta):
            r=x&1; nus[r]+=x//2-nn[r]; nn[r]+=1
        L=nus[0]-nus[1]
        Lconst.add(L-2*(p1(q[0][0])-p1(q[1][0])+p1(q[2][0])-p1(q[3][0])))
    print('charges',key,'n',len(R),'alpha',[str(s) for s in sol[:4]],'K',sol[4],'resid c bad',bad,'L-2(...) values',Lconst)
