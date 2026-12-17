# D_N = connected degree-N covers of a torus with 2 simple branch points (labelled), = [x^N] (sum c(lam)^2 x^|lam|)/P(x)
from fractions import Fraction
import sys
NMAX=int(sys.argv[1])
def parts(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield []; return
    for k in range(min(n,maxp),0,-1):
        for r in parts(n-k,k): yield [k]+r
S=[0]*(NMAX+1); P=[0]*(NMAX+1)
for n in range(NMAX+1):
    for lam in parts(n):
        c=sum(j-i for i,l in enumerate(lam) for j in range(l))
        S[n]+=c*c; P[n]+=1
# D = S/P
Pinv=[0]*(NMAX+1); Pinv[0]=1
for n in range(1,NMAX+1): Pinv[n]=-sum(P[k]*Pinv[n-k] for k in range(1,n+1))
D=[sum(S[k]*Pinv[n-k] for k in range(n+1)) for n in range(NMAX+1)]
def sig(k,n): return sum(e**k for e in range(1,n+1) if n%e==0)
bad=[n for n in range(1,NMAX+1) if 3*D[n]!=n*sig(3,n)-n*n*sig(1,n)]
print("checked to",NMAX,"bad:",bad)
print([D[n] for n in range(1,12)])
print("D7/4",D[7]//4 if D[7]%4==0 else D[7]/4, "D11/4", D[11]/4, "D13/4",D[13]/4)
