import sys,pickle; sys.path.insert(0,'/home/user/q10')
from polyg import *
getcontext().prec=440
from fractions import Fraction as Fr
def loadfull(t):
    d=pickle.load(open('/home/user/q10/full%s.pkl'%t,'rb'))
    return [[(Dm(a),Dm(b)) for a,b in z] for z in d]
def rec2(x,tol):
    f=Fr(str(x)).limit_denominator(10**190)
    return f if abs(Dm(f.numerator)/Dm(f.denominator)-x)<tol else None
def analyze(vals,primes=(2,3,5),show=True):
    c=polyfrom(vals); tol=Dm(10)**(-380)
    co=[]
    for re,im in c:
        a=rec2(re,tol*max(1,abs(re))); b=rec2(im,tol*max(1,abs(im)))
        if a is None or b is None: return None
        co.append((a,b))
    return co
# Gaussian valuation: for l odd use v_l of both parts min (l inert or split ignored -> crude), for 2 use (1+i)
def gv(ab,l):
    a,b=ab
    if a==0 and b==0: return None
    if l==2:
        # v_(1+i)(a+bi) = v over Z[i]; norm a^2+b^2 has v_2 = v_(1+i)
        return vl(a*a+b*b,2)
    va=vl(a,l) if a!=0 else 10**9; vb=vl(b,l) if b!=0 else 10**9
    if l%4==3: return min(va,vb)
    return None  # split prime: handled separately
def newton(co,l,deg):
    # points (j, v(c_j)) where poly = sum c_j t^(deg-j); return slopes of roots multiset (crude via lower hull)
    pts=[(k,gv(co[deg-k],l)) for k in range(deg+1)]
    pts=[(k,v) for k,v in pts if v is not None]
    hull=[]
    for p in pts:
        while len(hull)>=2 and (hull[-1][1]-hull[-2][1])*(p[0]-hull[-2][0])>=(p[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(p)
    sl={}
    for (x0,y0),(x1,y1) in zip(hull,hull[1:]):
        s=-Fr(y1-y0,x1-x0); sl[s]=sl.get(s,0)+(x1-x0)
    return sl
def gvpi(ab,pi):
    # valuation at Gaussian prime pi=(u+vi) with norm q prime = 1 mod 4
    a,b=ab
    if a==0 and b==0: return None
    from math import lcm
    D=lcm(a.denominator,b.denominator); A=int(a*D); B=int(b*D)
    u,v=pi; q=u*u+v*v
    k=0
    while True:
        # (A+Bi)/(u+vi) = (A+Bi)(u-vi)/q
        X=A*u+B*v; Y=B*u-A*v
        if X%q==0 and Y%q==0: A,B=X//q,Y//q; k+=1
        else: break
    return k-vl(Fr(D),q)
def newtonpi(co,pi,deg):
    pts=[(k,gvpi(co[deg-k],pi)) for k in range(deg+1)]
    pts=[(k,v) for k,v in pts if v is not None]
    hull=[]
    for p in pts:
        while len(hull)>=2 and (hull[-1][1]-hull[-2][1])*(p[0]-hull[-2][0])>=(p[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(p)
    sl={}
    for (x0,y0),(x1,y1) in zip(hull,hull[1:]):
        s=-Fr(y1-y0,x1-x0); sl[s]=sl.get(s,0)+(x1-x0)
    return sl
def report(vals,deg,tag):
    co=analyze(vals)
    if co is None: print(tag,'NOREC'); return None
    r={2:newton(co,2,deg),3:newton(co,3,deg),'2+i':newtonpi(co,(2,1),deg),'2-i':newtonpi(co,(2,-1),deg)}
    print(tag,r,flush=True); return r
