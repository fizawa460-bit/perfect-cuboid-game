# Enumerate cluster residue polynomials A = t^p + M, M' = lam*D (D monic squarefree deg k), D | A, no triple roots,
# over F_p, via solving for lam, mu.  Then for pairs (A,B) with unmatched (a,b) simple roots, report min deg(A-B) per k.
import sys, itertools
from collections import defaultdict
p=int(sys.argv[1]); P=p
def trim(a):
    while a and a[-1]%P==0: a.pop()
    return a
def sub(a,b):
    n=max(len(a),len(b)); return trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%P for i in range(n)])
def add(a,b):
    n=max(len(a),len(b)); return trim([((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%P for i in range(n)])
def smul(c,a): return trim([c*x%P for x in a])
def mul(a,b):
    if not a or not b: return []
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%P
    return trim(r)
def pmod(a,b):
    a=a[:]; inv=pow(b[-1],P-2,P)
    while len(a)>=len(b) and a:
        c=a[-1]*inv%P; d=len(a)-len(b)
        for i,y in enumerate(b): a[d+i]=(a[d+i]-c*y)%P
        trim(a)
    return a
def pdiv(a,b):
    a=a[:]; q=[0]*max(1,len(a)-len(b)+1); inv=pow(b[-1],P-2,P)
    while len(a)>=len(b) and a:
        c=a[-1]*inv%P; d=len(a)-len(b); q[d]=c
        for i,y in enumerate(b): a[d+i]=(a[d+i]-c*y)%P
        trim(a)
    return trim(q)
def gcd(a,b):
    while b: a,b=b,pmod(a,b)
    if a: inv=pow(a[-1],P-2,P); a=[x*inv%P for x in a]
    return a
def der(a): return trim([(i*a[i])%P for i in range(1,len(a))])
def deg(a): return len(a)-1
inv=[0]+[pow(i,P-2,P) for i in range(1,P)]
tp=[0]*p+[1]
As=[]
kmax=(p-1)//2
for k in range(1,kmax+1):
    for cs in itertools.product(range(P),repeat=k):
        D=list(cs)+[1]
        if deg(gcd(D,der(D)))>0: continue
        I=[0]+[D[i]*inv[i+1]%P for i in range(len(D))]   # antiderivative, deg k+1 < p
        R0=pmod(tp,D); R1=pmod(I,D)
        # need R0+lam*R1 constant: coefficients 1..k-1 vanish
        for lam in range(1,P):
            R=add(R0,smul(lam,R1))
            if deg(R)>0: continue
            c=R[0] if R else 0
            A=add(add(tp,smul(lam,I)),[(-c)%P])
            # check D^2 | A and no triple roots
            if pmod(A,mul(D,D)): continue
            if pmod(A,mul(mul(D,D),D)) == [] : continue
            g=gcd(A,der(A))
            if deg(g)!=k: continue
            S=pdiv(A,mul(D,D))
            if deg(gcd(S,der(S)))>0: continue
            if deg(gcd(S,D))>0: continue
            As.append((tuple(A),S,k))
print("p",p,"admissible A:",len(As), "by k:",{k:sum(1 for a in As if a[2]==k) for k in range(1,kmax+1)})
best=defaultdict(lambda:99)
for i,(A,SA,kA) in enumerate(As):
    for (B,SB,kB) in As:
        if A==B: continue
        o=deg(gcd(SA,SB)); uA=deg(SA)-o; uB=deg(SB)-o
        if uA>2 or uB>2: continue
        d=deg(sub(list(A),list(B)))
        key=(uA,uB,kA,kB); best[key]=min(best[key],d)
for key in sorted(best):
    uA,uB,kA,kB=key
    o=p-2*kA-uA
    print("unm(A,B)=(%d,%d) k=(%d,%d) o=%d  min deg(A-B)=%d  min extra=%d"%(uA,uB,kA,kB,o,best[key],best[key]-o))
