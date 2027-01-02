# Exhaustive exact check: all a,b,c in (1/420)Z ∩ [0,1/2] (a<=b<=c) with
#   cos^2(pi a)+cos^2(pi b)+cos^2(pi c) = 1  <=>  alpha := 2 + sum_i (z_i + z_i^-1) = 0,  z_i = exp(2 pi i a_i) in mu_420.
# alpha lies in Z[zeta_420]. If alpha mod P != 0 for one prime P | p (p = 1 mod 420, zeta -> g of order 420), then alpha != 0.
# Survivors of many primes are compared with the analytically verified solutions.
from fractions import Fraction as Fr
N=420
def primes_1modN(cnt):
    out=[];p=N+1
    while len(out)<cnt:
        if all(p%q for q in range(2,int(p**.5)+1)): out.append(p)
        p+=N
    return out
def elem_order_N(p):
    # find g of exact order N in F_p^*
    fac=[q for q in (2,3,5,7)]
    for h in range(2,p):
        g=pow(h,(p-1)//N,p)
        if all(pow(g,N//q,p)!=1 for q in fac): return g
PR=primes_1modN(40)
tabs=[]
for p in PR:
    g=elem_order_N(p); zp=[pow(g,k,p) for k in range(N)]
    c2=[(zp[k]+zp[(-k)%N])%p for k in range(N)]   # z^k + z^-k
    tabs.append((p,c2))
K=list(range(0,N//2+1))  # a = k/N, k in [0,210]
cand=[]
p0,c0=tabs[0]
for i,a in enumerate(K):
    for j in range(i,len(K)):
        b=K[j]; s=(2+c0[a]+c0[b])%p0
        for c in K[j:]:
            if (s+c0[c])%p0==0: cand.append((a,b,c))
surv=[]
for t in cand:
    if all((2+c2[t[0]]+c2[t[1]]+c2[t[2]])%p==0 for p,c2 in tabs): surv.append(t)
print("triples checked:",sum(1 for i in range(len(K)) for j in range(i,len(K)) for _ in K[j:]))
print("pass prime",PR[0],":",len(cand)," pass all",len(PR),"primes:",len(surv))
import math
prod=1
for p in PR: prod*=p
print("log2(prod of primes)=%.1f  vs log2(8^96)=%d (norm bound)"%(math.log2(prod),288))
for t in surv: print([str(Fr(x,N)) for x in t])
