import pickle,sys
from decimal import Decimal as Dm, getcontext
from fractions import Fraction as Fr
getcontext().prec=140
def load(t):
    d=pickle.load(open('/home/user/k2/hp%s.pkl'%t,'rb'))
    return [((Dm(a),Dm(b)),(Dm(c),Dm(e))) for a,b,c,e in d]
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def inv(x):
    n=x[0]*x[0]+x[1]*x[1]; return (x[0]/n,-x[1]/n)
def pw(x,k):
    r=(Dm(1),Dm(0))
    if k<0: x=inv(x);k=-k
    for _ in range(k): r=mul(r,x)
    return r
def polyfrom(vals):
    c=[(Dm(1),Dm(0))]
    for v in vals:
        n=[(Dm(0),Dm(0))]*(len(c)+1)
        for j,cj in enumerate(c):
            n[j]=(n[j][0]+cj[0],n[j][1]+cj[1])
            m=mul(cj,v); n[j+1]=(n[j+1][0]-m[0],n[j+1][1]-m[1])
        c=n
    return c
def rec(x,tol):
    f=Fr(str(x)).limit_denominator(10**45)
    return f if abs(Dm(f.numerator)/Dm(f.denominator)-x)<tol else None
def vl(f,l):
    if f==0: return None
    v=0;n,d=f.numerator,f.denominator
    while n%l==0: n//=l;v+=1
    while d%l==0: d//=l;v-=1
    return v
