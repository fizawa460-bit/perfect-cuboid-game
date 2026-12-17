import sys
from fractions import Fraction as F
def v(x,l):
    if x==0: return None
    n,d=x.numerator,x.denominator;k=0
    while n%l==0:n//=l;k+=1
    while d%l==0:d//=l;k-=1
    return k
def shift(c,s):  # coefficients low->high of P(X+s)
    n=len(c);out=[F(0)]*n
    from math import comb
    for i,a in enumerate(c):
        for j in range(i+1): out[j]+=a*comb(i,j)*s**(i-j)
    return out
def newton(c,l):
    pts=[(i,v(a,l)) for i,a in enumerate(c) if a!=0]
    hull=[pts[0]]
    i=0
    res=[]
    while hull[-1][0]<len(c)-1:
        x0,y0=hull[-1]
        best=None
        for (x,y) in pts:
            if x>x0:
                s=F(y-y0,x-x0)
                if best is None or s<=best[0]: best=(s,x,y)
        res.append((-best[0],best[1]-x0)); hull.append((best[1],best[2]))
    return res  # (valuation of roots, count)
c=[F(t.strip()) for t in open(sys.argv[1]).read().split(',')]
for l in [2,3,7,11,19,23,43]:
    print(l,'v(f):',newton(c,l),' v(f-1):',newton(shift(c,1),l))
