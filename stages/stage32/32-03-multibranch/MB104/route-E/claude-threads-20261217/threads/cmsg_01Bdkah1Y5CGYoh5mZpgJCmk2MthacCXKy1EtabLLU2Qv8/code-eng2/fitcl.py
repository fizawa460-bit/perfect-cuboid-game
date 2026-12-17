import sys
from fractions import Fraction as F
sys.argv=['x','6','-']
exec(open('direct.py').read().split("JM=int")[0])
d2=open('direct2.py').read()
exec("def quots"+d2.split("def quots")[1].split("def p1")[0])
def p1(mu): return F(sum(mu))-F(1,24)
def p2(mu): return F(2*sum(x*(x-1)//2 - i*x for i,x in enumerate(mu)))
def solve(rows,rhs):
    # least squares exact via normal equations with Fraction gaussian
    n=len(rows[0])
    A=[[sum(r[i]*r[j] for r in rows) for j in range(n)]+[sum(r[i]*y for r,y in zip(rows,rhs))] for i in range(n)]
    piv=[]
    for c in range(n):
        p=next((i for i in range(len(piv),n) if A[i][c]!=0),None)
        if p is None: continue
        k=len(piv); A[k],A[p]=A[p],A[k]
        A[k]=[x/A[k][c] for x in A[k]]
        for i in range(n):
            if i!=k and A[i][c]!=0:
                f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[k])]
        piv.append(c)
    sol=[F(0)]*n
    for k,c in enumerate(piv): sol[c]=A[k][n]
    return sol
for core in [(),(1,)]:
    cs=sum(core); rowsC=[];yC=[];rowsL=[];yL=[]
    for j in range(5):
        for lam in parts(4*j+cs):
            co,_=core_sign(lam,4)
            if co!=core: continue
            c,Ho,H4=stats(lam); n0,n1=q2sizes(lam)
            qs=quots(lam)
            rowsC.append([p2(q[0]) for q in qs]+[p1(q[0]) for q in qs]+[F(1)]); yC.append(F(c))
            rowsL.append([p1(q[0]) for q in qs]+[F(1)]); yL.append(F(n0-n1))
    for nm,rows,y in (('c',rowsC,yC),('L',rowsL,yL)):
        s=solve(rows,y)
        res=max(abs(sum(a*b for a,b in zip(r,s))-t) for r,t in zip(rows,y))
        print(core,nm,[str(x) for x in s],'maxres',res,'charges',quots(list(core) if core else [])[0:4] if False else '')
    print(core,'charges',[q[1] for q in quots(list(core)+[0])] if core else '')
