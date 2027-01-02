from decimal import Decimal as Dm,getcontext
getcontext().prec=60
from jtest import verdict
class Cx:
    def __init__(s,a,b=Dm(0)): s.a=Dm(a); s.b=Dm(b)
    def __add__(s,o): o=o if isinstance(o,Cx) else Cx(o); return Cx(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __sub__(s,o): o=o if isinstance(o,Cx) else Cx(o); return Cx(s.a-o.a,s.b-o.b)
    def __rsub__(s,o): return Cx(o)-s
    def __mul__(s,o): o=o if isinstance(o,Cx) else Cx(o); return Cx(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def __truediv__(s,o):
        o=o if isinstance(o,Cx) else Cx(o); d=o.a*o.a+o.b*o.b; return Cx((s.a*o.a+s.b*o.b)/d,(s.b*o.a-s.a*o.b)/d)
    def __rtruediv__(s,o): return Cx(o)/s
    def __neg__(s): return Cx(-s.a,-s.b)
    def ab(s): return (s.a*s.a+s.b*s.b).sqrt()
    def sqrt(s):
        r=s.ab(); re=((r+s.a)/2).sqrt(); im=((r-s.a)/2).sqrt()
        return Cx(re, im if s.b>=0 else -im)
def jq(r):
    a,b,c,d=r; lam=((c-a)*(d-b))/((c-b)*(d-a)); return 256*(lam*lam-lam+1)*(lam*lam-lam+1)*(lam*lam-lam+1)/(lam*lam*(lam-1)*(lam-1))
def F(t): return jq([Cx(0),Cx(1),t,2*t-1])-1728
t=Cx(Dm('0.3'),Dm('0.4'))
for it in range(200):
    h=Cx(Dm('1e-25'))
    d=(F(t+h)-F(t))/h; t=t-F(t)/d
    if F(t).ab()<Dm('1e-50'): break
print('t',t.a,t.b,'res',F(t).ab())
def pts(a,b,c):
    out=[]
    for x in (a,b,c):
        r=x.sqrt(); out+=[(str(r.a),str(r.b)),(str(-r.a),str(-r.b))]
    return out
print('POS  E_i x E_i  :',verdict(pts(Cx(1),t,2*t-1)))
print('HALF E_i x gen  :',verdict(pts(Cx(1),Cx(2),Cx(3)))[:2])
print('HALF2 gen x gen :',verdict(pts(Cx(1),Cx(Dm('2.3'),Dm('0.7')),Cx(Dm('-1.1'),Dm('0.2'))))[:2])
