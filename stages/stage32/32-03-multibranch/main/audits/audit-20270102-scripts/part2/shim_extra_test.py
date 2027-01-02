# extra adversarial tests of shim ball arithmetic: tiny/huge exponents, near-zero divisors, cancellation
import sys,random
sys.path.insert(0,'shim'); import flint
from fractions import Fraction as Fr
arb=flint.arb; random.seed(7); bad=0; n=0
def ex(a): return flint._to_fraction(a.m,a.e)
def inside(b,x):  # x exact Fraction in ball b
    return abs(x-ex(b))<=Fr(b.r)
for t in range(4000):
    e1,e2=random.randint(-300,300),random.randint(-300,300)
    x=Fr(random.randint(-10**30,10**30),1)*Fr(2)**e1; y=Fr(random.randint(1,10**30),1)*Fr(2)**e2
    if random.random()<0.3: y=x+Fr(random.randint(1,1000))*Fr(2)**(e1-200)   # near cancellation
    for p in (53,200,320):
        flint.ctx.prec=p
        a=arb(x.numerator)/arb(x.denominator); b=arb(y.numerator)/arb(y.denominator)
        ok = inside(a,x) and inside(b,y)
        ok &= inside(a+b,x+y) and inside(a-b,x-y) and inside(a*b,x*y)
        if y!=0:
            try: ok &= inside(a/b,x/y)
            except ZeroDivisionError: pass
        n+=1; bad+= (not ok)
print('extra tests',n,'failures',bad)
