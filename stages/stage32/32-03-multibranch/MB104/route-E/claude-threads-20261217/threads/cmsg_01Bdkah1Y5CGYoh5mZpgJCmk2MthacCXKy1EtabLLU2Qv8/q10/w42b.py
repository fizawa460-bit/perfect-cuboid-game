exec(open('/home/user/k2/npk.py').read().split('K={}')[0])
import pickle
fib=pickle.load(open('/home/user/q10/fib84.pkl','rb'))
def mul(x,y): return C(x.r*y.r-x.i*y.i,x.r*y.i+x.i*y.r)
def neg(z): return C(-z.r,-z.i)
def add(x,y): return C(x.r+y.r,x.i+y.i)
out={}
for name,sg in (('plus',1),('minus',-1)):
    R=[]
    for F,ab in fib:
        for a,b in ab:
            a2=mul(a,a); a4=mul(a2,a2); b3=mul(mul(b,b),b)
            t=div(b3,a4)
            s=add(a,t) if sg==1 else add(a,neg(t))
            if all(abs(float(s.r-u.r))+abs(float(s.i-u.i))>1e-30*(1+abs(float(s.r))) for u in R): R.append(s)
    c=poly(R)
    worst=max(abs((v.r*Dd)-(v.r*Dd).to_integral_value()) for v in c)
    print(name,len(R),'imag',float(max(abs(v.i) for v in c)),'Q-round',float(worst))
    out[name]=[rat(v) for v in c]
pickle.dump(out,open('/home/user/q10/w42.pkl','wb'))
from fractions import Fraction
from decimal import Decimal
def cf(x,maxden):
    return Fraction(str(x)).limit_denominator(maxden)
for name in ('plus','minus'):
    R=None
