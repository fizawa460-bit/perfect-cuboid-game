from fractions import Fraction as F
K=12
def sig(k,n): return sum(e**k for e in range(1,n+1) if n%e==0)
def ser(c0,mult,k): return [F(c0)]+[F(mult*sig(k,n)) for n in range(1,K+1)]
E2=ser(1,-24,1);E4=ser(1,240,3);E6=ser(1,-504,5);one=[F(1)]+[F(0)]*K
def mul(a,b): return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(K+1)]
B=[one,E2,mul(E2,E2),E4,mul(E2,mul(E2,E2)),mul(E2,E4),E6]
def rank(rows,ncol):
    M=[r[:ncol] for r in rows]; r=0
    for c in range(ncol):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
for ncol in range(1,10): print(ncol,rank(B,ncol))
