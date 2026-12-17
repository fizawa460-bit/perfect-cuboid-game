from fractions import Fraction as F
import sys
txt=open(sys.argv[1]).read().replace('\n','')
c=[F(t.strip()) for t in txt.split(',') if t.strip()]
# c[0] constant ... c[-1]=1 leading (ascending?)
def v(x,l):
    if x==0: return None
    n,d=x.numerator,x.denominator;k=0
    while n%l==0:n//=l;k+=1
    while d%l==0:d//=l;k-=1
    return k
def newton(coef,l):
    pts=[(i,v(a,l)) for i,a in enumerate(coef) if a!=0]
    # lower hull
    hull=[]
    for P in pts:
        while len(hull)>=2:
            (x1,y1),(x2,y2)=hull[-2],hull[-1]
            if (y2-y1)*(P[0]-x1) >= (P[1]-y1)*(x2-x1): hull.pop()
            else: break
        hull.append(P)
    segs=[]
    for (x1,y1),(x2,y2) in zip(hull,hull[1:]):
        segs.append((x2-x1, F(-(y2-y1),x2-x1)))  # (count roots, valuation)
    return segs
def shift(coef,a): # coefficients of g(X+a), ascending
    n=len(coef)-1; out=[F(0)]*(n+1)
    from math import comb
    for i,ci in enumerate(coef):
        for j in range(i+1):
            out[j]+=ci*comb(i,j)*a**(i-j)
    return out
for l in (2,3,7,11,19,23,43):
    print(l,"f:",newton(c,l)," f-1:",newton(shift(c,1),l))
