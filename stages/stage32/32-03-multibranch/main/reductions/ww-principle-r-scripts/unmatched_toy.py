# Toy check: Q = (x-u)D1^2 v1 - (x-w)D2^2 v2 on the p-adic open unit disk.
# extra = #roots of Q with v>0 (Newton polygon); bound = min_l (k_l - j_l),
# j_l = #doubles of leg l in E = {v(x-w) >= v(u-w)}.
import random
from fractions import Fraction as F
p=7
def v(q):
    q=F(q)
    if q==0: return 10**9
    n,d=q.numerator,q.denominator; e=0
    while n%p==0: n//=p; e+=1
    while d%p==0: d//=p; e-=1
    return e
def mul(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def lin(r): return [F(-r),F(1)]
def poly(roots):
    P=[F(1)]
    for r in roots: P=mul(P,lin(r))
    return P
def sub(a,b):
    n=max(len(a),len(b)); a=a+[F(0)]*(n-len(a)); b=b+[F(0)]*(n-len(b))
    return [x-y for x,y in zip(a,b)]
def count_inside(Q):
    while Q and Q[-1]==0: Q=Q[:-1]
    vs=[v(c) for c in Q]; m=min(vs); return vs.index(m)
def rnd(minv=1,maxv=3):
    e=random.randint(minv,maxv); return F(random.randint(1,p-1)+p*random.randint(0,5))*F(p)**e
random.seed(1); bad=0; tot=0; tight=0
for trial in range(4000):
    k=random.randint(1,4)
    u=rnd(); w=rnd()
    if u==w: continue
    D1=[rnd() for _ in range(k)]; D2=[rnd() for _ in range(k)]
    # optionally shift some doubles near w
    for L in (D1,D2):
        for i in range(k):
            if random.random()<0.3: L[i]=w+rnd(v(u-w),v(u-w)+2)
    v1=[F(1),F(p)*random.randint(0,3)]; v2=[F(1),F(p)*random.randint(0,3)]
    P1=mul(mul(lin(u),mul(poly(D1),poly(D1))),v1)
    P2=mul(mul(lin(w),mul(poly(D2),poly(D2))),v2)
    Q=sub(P1,P2)
    if all(c==0 for c in Q): continue
    ex=count_inside(Q)
    r=v(u-w)
    j1=sum(1 for a in D1 if v(a-w)>=r); j2=sum(1 for a in D2 if v(a-w)>=r)
    b=min(k-j1,k-j2); tot+=1
    if ex<b: bad+=1; print("VIOLATION",k,u,w,D1,D2,ex,b)
    if ex==b: tight+=1
print("trials",tot,"violations",bad,"tight",tight)
# Chebyshev-type sharp example (k=1): (x+7)(x-7/2)^2 - (x-7)(x+7/2)^2
Q=sub(mul(lin(-7),mul(lin(F(7,2)),lin(F(7,2)))),mul(lin(7),mul(lin(F(-7,2)),lin(F(-7,2)))))
print("chebyshev Q =",Q,"extra =",count_inside(Q))
