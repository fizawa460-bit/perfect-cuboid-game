# Residue polynomials at the cluster point: A = t^p + M(t), deg M <= (p+1)/2, with
#  (i) A' | A (every critical point is a root, i.e. ramified only over 0) and no triple roots.
# For pairs (A,B): o = #common simple roots, uA = #simple roots of A not in B, uB likewise.
# extra = deg(A-B) - o (zeros of delta in the cluster beyond matched odd ones).
import sys, itertools
p=int(sys.argv[1]); P=p
def trim(a):
    while a and a[-1]%P==0: a.pop()
    return a
def sub(a,b):
    n=max(len(a),len(b)); return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%P for i in range(n)])
def mul(a,b):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%P
    return trim(r)
def divmod_(a,b):
    a=a[:]; q=[0]*max(1,len(a)-len(b)+1); inv=pow(b[-1],P-2,P)
    while len(a)>=len(b) and a:
        c=a[-1]*inv%P; d=len(a)-len(b); q[d]=c
        for i,y in enumerate(b): a[d+i]=(a[d+i]-c*y)%P
        trim(a)
    return trim(q),a
def gcd(a,b):
    while b: a,b=b,divmod_(a,b)[1]
    if a: inv=pow(a[-1],P-2,P); a=[x*inv%P for x in a]
    return a
def der(a): return trim([(i*a[i])%P for i in range(1,len(a))])
def deg(a): return len(a)-1
good=[]
m=(p+1)//2
for coeffs in itertools.product(range(P),repeat=m+1):
    M=list(coeffs)
    A=M+[0]*(p+1-len(M)); A[p]=1; A=trim(A)
    Ad=der(A)
    if not Ad: continue
    if divmod_(A,Ad)[1]: continue          # A' must divide A
    g=gcd(A,Ad)
    if deg(gcd(g,der(g)))>0: continue       # no triple roots
    D=g; k=deg(D)
    S=divmod_(A,mul(D,D))[0]               # simple-root part
    if k==0: continue
    good.append((A,S,D,k))
print("p",p,"admissible A (k>=1):",len(good))
from collections import Counter
print("k distribution",Counter(x[3] for x in good))
best={}
for (A,SA,DA,kA) in good:
    for (B,SB,DB,kB) in good:
        if A==B: continue
        G=gcd(SA,SB); o=deg(G)
        uA=deg(SA)-o; uB=deg(SB)-o
        if uA+uB==0 or uA>2 or uB>2: continue
        ex=deg(sub(A,B))-o
        key=(uA,uB,kA,kB)
        best[key]=min(best.get(key,99),ex)
for key in sorted(best): print("unmatched(A,B)=%s k(A,B)=%s  min extra=%d"%(key[:2],key[2:],best[key]))
