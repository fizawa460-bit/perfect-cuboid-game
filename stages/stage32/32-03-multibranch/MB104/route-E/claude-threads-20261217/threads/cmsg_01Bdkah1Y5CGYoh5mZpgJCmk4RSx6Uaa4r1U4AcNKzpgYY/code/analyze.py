import sys
from fractions import Fraction as Fr
PR=[2305843009213693951,1000000007,998244353]
R={}
for line in open('results.txt'):
    f=line.split()
    if len(f)<6: continue
    R[(f[0],int(f[1]))]=[int(x) for x in f[3:6]]
J=min(max(j for (n,j) in R if n==nm) for nm in ['U','V','P3','P111','B2','B11'])
X=4*J+3
print("complete through j=",J,"x^",X)
def inv(a,p): return pow(a%p,p-2,p)
def fr(x,p): return x.numerator%p*inv(x.denominator,p)%p
mn={('Psi',3):Fr(9,2),('Psi',7):Fr(513,8),('Psi',11):Fr(16965,64),('Psi',15):Fr(172647,256),('Psi',19):Fr(6385995,4096),
('PsiB',6):Fr(49,8),('PsiB',10):Fr(1069,64),('PsiB',14):Fr(8807,256),('PsiB',18):Fr(305043,4096),
('V',5):Fr(9,4),('V',9):Fr(61,32),('V',13):Fr(447,128),('V',17):Fr(8947,2048),('U',4):Fr(1,4),('U',8):Fr(13,32),('U',12):Fr(55,128),('U',16):Fr(1235,2048)}
def chi(n): return 0 if n%2==0 else (1 if n%4==1 else -1)
def s(d): return sum(chi(d//e)*e*e for e in range(1,d+1) if d%e==0)
def sig(n): return sum(e for e in range(1,n+1) if n%e==0)
allok=True
for k,p in enumerate(PR):
    i4=inv(4,p)
    U=[0]*(X+1);V=[0]*(X+1);P=[0]*(X+1);B=[0]*(X+1)
    for j in range(J+1):
        U[4*j]=R[('U',j)][k]; V[4*j+1]=R[('V',j)][k]
        P[4*j+3]=(R[('P3',j)][k]+R[('P111',j)][k])*i4%p
        if 4*j+2<=X: B[4*j+2]=(R[('B2',j)][k]+R[('B11',j)][k])*i4%p
    # compare with MN
    for (nm,d),v in mn.items():
        arr={'Psi':P,'PsiB':B,'V':V,'U':U}[nm]
        if arr[d]!=fr(v,p): print("MN mismatch",nm,d,p); allok=False
    def div(a,b):
        r=[0]*(X+1); ib=inv(b[0],p)
        for i in range(X+1):
            r[i]=(a[i]-sum(r[i-t]*b[t] for t in range(1,i+1) if b[t]))*ib%p
        return r
    def mul(a,b):
        r=[0]*(X+1)
        for i,x in enumerate(a):
            if x:
                for t in range(X+1-i):
                    if b[t]: r[i+t]=(r[i+t]+x*b[t])%p
        return r
    PU=div(P,U); BU=div(B,U); G=div(V,U)
    alt=[(a-b)%p for a,b in zip(PU,mul(BU,G))]
    bad=[d for d in range(X+1) if alt[d]!=(fr(Fr(d*s(d),6),p) if d%4==3 else 0)]
    print("p",p,"alt=d s/6 failures:",bad[:10])
    # pieces
    A=[0]*(X+1);Bt=[0]*(X+1)
    n=0
    while 4*n*n<=X: A[4*n*n]+=1 if n==0 else 2; n+=1
    n=0
    while (2*n+1)**2<=X: Bt[(2*n+1)**2]+=2; n+=1
    ABt=mul(A,Bt); A2B2=mul(mul(A,A),mul(Bt,Bt))
    g_ok=all(G[i]==ABt[i]*inv(2,p)%p for i in range(X+1))
    b_ok=all(BU[i]==i*A2B2[i]%p*inv(16,p)%p for i in range(X+1))
    F1=[sig(n) if n%4==1 else 0 for n in range(X+1)]; F3=[sig(n) if n%4==3 else 0 for n in range(X+1)]
    S3=[(a+b)%p for a,b in zip(mul(mul(A,A),F3),mul(mul(Bt,Bt),F1))]
    p_ok=all(PU[i]==3*i*S3[i]%p*inv(16,p)%p for i in range(X+1))
    # U = prod (1-x^{4m})^{-1/4}: log-derivative check: x U'/U = sum_n sigma1(n) x^{4n}  (since -1/4 * -4 m ... )
    DU=[i*U[i]%p for i in range(X+1)]
    rhs=[0]*(X+1)
    for n in range(1,X//4+1): rhs[4*n]=sig(n)%p
    u_ok= div(DU,U)==rhs
    print("  V/U=A*Bt/2:",g_ok," PsiB/U=D(A^2Bt^2)/16:",b_ok," Psi/U=(3/16)D S3:",p_ok," U=prod(1-x^4m)^(-1/4):",u_ok)
print("MN all ok" if allok else "MN problem")
