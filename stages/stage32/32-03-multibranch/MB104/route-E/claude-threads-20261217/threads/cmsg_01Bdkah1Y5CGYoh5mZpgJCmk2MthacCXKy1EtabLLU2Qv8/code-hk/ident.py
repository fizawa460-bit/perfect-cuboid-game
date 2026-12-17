# check  D_x S3 = (3/2) A Bt D_x(A^2 Bt^2)  and pieces, in x up to X
import sys
X=int(sys.argv[1])
def z(): return [0]*(X+1)
def mul(a,b):
    r=z()
    for i,x in enumerate(a):
        if x:
            for k in range(X+1-i):
                if b[k]: r[i+k]+=x*b[k]
    return r
A=z();Bt=z()
n=0
while 4*n*n<=X: A[4*n*n]+= 1 if n==0 else 2; n+=1
n=0
while (2*n+1)**2<=X: Bt[(2*n+1)**2]+=2; n+=1
sig=[0]*(X+1)
for d in range(1,X+1):
    for m in range(d,X+1,d): sig[m]+=d
F1=z();F3=z()
for n in range(1,X+1):
    if n%4==1: F1[n]=sig[n]
    if n%4==3: F3[n]=sig[n]
S3=[a+b for a,b in zip(mul(mul(A,A),F3),mul(mul(Bt,Bt),F1))]
D=lambda f:[i*c for i,c in enumerate(f)]
A2B2=mul(mul(A,A),mul(Bt,Bt))
lhs=[2*c for c in D(S3)]
rhs=[3*c for c in mul(mul(A,Bt),D(A2B2))]
print("2*D S3 == 3*A*Bt*D(A^2Bt^2) up to x^%d:"%X, lhs==rhs)
def chi(n): return 0 if n%2==0 else (1 if n%4==1 else -1)
ok=all(S3[d]==sum(chi(d//e)*e*e for e in range(1,d+1) if d%e==0) for d in range(3,X+1,4))
print("S3 coefficients = s(d) at d=3 mod 4:",ok)
# A^2Bt^2/4 = sum sigma1(n) x^{2n}, n odd
ok2=all((A2B2[m]==4*sig[m//2]) if (m%4==2) else A2B2[m]==0 for m in range(1,X+1))
print("A^2Bt^2 = 4 sum_{n odd} sigma1(n) x^{2n}:",ok2)
