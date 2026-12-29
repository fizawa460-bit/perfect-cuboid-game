# Lemma F6 search (see GGS-RELATIONS-2.md): solutions of cos^2(a)+cos^2(b)+cos^2(c) = 1, a,b,c = pi*j/420, 0<j<210.
# Double-precision search, then exact check in Q(zeta_420): sum of zeta^{2j}+zeta^{-2j} over the three angles = -2.
import math
from fractions import Fraction
D=420; N=2*D   # cos(pi j/D) = (z^j + z^-j)/2 with z = exp(i pi/D), a primitive N-th root of unity
def cyclotomic(n):
    # integer coefficients, low degree first
    from functools import reduce
    def polydiv(a,b):
        a=a[:]; q=[0]*(len(a)-len(b)+1)
        while len(a)>=len(b) and any(a):
            c=a[-1]//b[-1]; d=len(a)-len(b); q[d]=c
            for i,x in enumerate(b): a[i+d]-=c*x
            while a and a[-1]==0: a.pop()
        return q
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0: p=polydiv(p,cyclotomic(d))
    return p
_cache={}
def phi(n):
    if n not in _cache: _cache[n]=cyclotomic(n)
    return _cache[n]
def reduce_mod(coeffs,m):
    a=coeffs[:]
    while len(a)>=len(m):
        c=a[-1]; d=len(a)-len(m)
        if c:
            for i,x in enumerate(m): a[i+d]-=c*x
        a.pop()
    while a and a[-1]==0: a.pop()
    return a
def exact_zero(js):
    # sum_i (z^{2j_i} + z^{-2j_i}) + 2 == 0 in Q(z), z primitive N-th root; work with exponents mod N
    c=[0]*N
    for j in js:
        c[(2*j)%N]+=1; c[(-2*j)%N]+=1
    c[0]+=2
    return reduce_mod(c,phi(N))==[]
vals=[(j, math.cos(math.pi*j/D)**2) for j in range(1,D//2)]
sol=[]
for ia in range(len(vals)):
    for ib in range(ia,len(vals)):
        r=1-vals[ia][1]-vals[ib][1]
        if r<=1e-12: continue
        # find j with cos^2 = r
        x=math.acos(math.sqrt(r))*D/math.pi
        jc=round(x)
        if abs(x-jc)<1e-6 and vals[ib][0]<=jc<D//2:
            js=(vals[ia][0],vals[ib][0],jc)
            if exact_zero(js): sol.append(tuple(Fraction(j,D) for j in js))
for s in sol: print([str(x) for x in s],'orders',[x.denominator for x in s])
print('solutions',len(sol))
