# toy check: D1,D2 monic deg k with roots in annulus rho<|z|<1 (7-adic), w=1.
# count zeros of M=D1+D2 and N=D1-D2 in annulus and inside |z|<=rho via Newton polygon.
from fractions import Fraction as F
import random, itertools
p=7
def v(x):
    if x==0: return 10**9
    x=F(x); n,d=x.numerator,x.denominator; c=0
    while n%p==0: n//=p; c+=1
    while d%p==0: d//=p; c-=1
    return c
def polymul(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def fromroots(rs):
    P=[F(1)]
    for r in rs: P=polymul(P,[-r,F(1)])
    return P
def nroots_in(P,lo,hi):
    # number of roots with valuation in (lo,hi) exclusive: via Newton polygon (lower convex hull of (i,v(a_i)))
    pts=[(i,v(c)) for i,c in enumerate(P) if c!=0]
    # count roots with valuation s: slopes of hull = -s
    hull=[]
    for pt in pts:
        while len(hull)>=2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0])>=(pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(pt)
    cnt={}
    for (i0,v0),(i1,v1) in zip(hull,hull[1:]):
        s=F(v0-v1,i1-i0)  # root valuation
        cnt[s]=cnt.get(s,0)+(i1-i0)
    zero_mult=pts[0][0]  # roots at 0
    a=sum(m for s,m in cnt.items() if lo<s<hi)
    inner=sum(m for s,m in cnt.items() if s>=hi)+zero_mult
    return a,inner
R=4 # rho=p^-R ; annulus valuations in (0,R)
random.seed(1)
bad=0
for trial in range(400):
    k=random.randint(1,4)
    al=[F(random.randint(1,6))*p**random.randint(1,R-1) for _ in range(k)]
    if trial%2==0:
        # force bad case: choose be with prod(be) = -prod(al) mod higher precision
        be=[F(random.randint(1,6))*p**random.randint(1,R-1) for _ in range(k-1)]
        prod_a=1
        for x in al: prod_a*=x
        prod_b=1
        for x in be: prod_b*=x
        last=(-1)**0*(-prod_a/prod_b)*(-1)**0
        # D(0)=(-1)^k prod roots; want D1(0)/D2(0) = -1 -> prod(be)=-prod(al)
        be.append(-prod_a/prod_b)
        if not (0<v(be[-1])<R): continue
    else:
        be=[F(random.randint(1,6))*p**random.randint(1,R-1) for _ in range(k)]
    D1,D2=fromroots(al),fromroots(be)
    M=[x+y for x,y in zip(D1,D2)]; N=[x-y for x,y in zip(D1,D2)]
    while N and N[-1]==0: N.pop()
    zM,iM=nroots_in(M,0,R); zN,iN=nroots_in(N,0,R) if N else (0,0)
    r0=D1[0]/D2[0]
    isbad = v(r0+1)>0
    delta_inner = iM+iN  # zeros of D1^2-D2^2 inside |z|<=rho
    if isbad: bad+=1
    if trial<40 or (isbad and zM+zN==0):
        print(f"k={k} bad={isbad} extraA={zM+zN} (M:{zM},N:{zN}) inner={delta_inner}")
print("bad cases",bad)

# statistics over many random trials
import collections
st=collections.Counter()
for trial in range(4000):
    k=random.randint(1,5)
    al=[F(random.randint(1,6))*p**random.randint(1,R-1) for _ in range(k)]
    be=[F(random.randint(1,6))*p**random.randint(1,R-1) for _ in range(k-1)]
    pa=1
    for x in al: pa*=x
    pb=1
    for x in be: pb*=x
    if trial%2==0:
        be.append(-pa/pb*(1+p**random.randint(1,3)*random.randint(1,6)))
    else:
        be.append(F(random.randint(1,6))*p**random.randint(1,R-1))
    if not (0<v(be[-1])<R): continue
    D1,D2=fromroots(al),fromroots(be)
    M=[x+y for x,y in zip(D1,D2)]; N=[x-y for x,y in zip(D1,D2)]
    while N and N[-1]==0: N.pop()
    zM,iM=nroots_in(M,0,R); zN,iN=nroots_in(N,0,R) if N else (0,0)
    isbad=v(D1[0]/D2[0]+1)>0
    st[(isbad, 'extraA>=k', zM+zN>=k)]+=1
    st[(isbad, 'extraA+inner>=k', zM+zN+iM+iN>=k)]+=1
    st[(isbad,'extraA>=k-1',zM+zN>=k-1)]+=1
for kk in sorted(st, key=str): print(kk, st[kk])
