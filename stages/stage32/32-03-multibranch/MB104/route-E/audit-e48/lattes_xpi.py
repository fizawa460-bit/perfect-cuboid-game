import sympy as sp
x,y=sp.symbols('x y')
I=sp.I
def red(e):
    e=sp.together(sp.expand(e)); n,d=sp.fraction(e)
    def r(p):
        p=sp.Poly(sp.expand(p),y); out=0
        for (k,),c in p.terms(): out+=c*(x**3+x)**(k//2)*y**(k%2)
        return sp.expand(out)
    return r(n),r(d)
# 2P
lam=(3*x**2+1)/(2*y); X2=sp.simplify(lam**2-2*x); Y2=sp.simplify(lam*(x-X2)-y)
# iP=(-x, I y)
l2=(Y2-I*y)/(X2+x); X3=sp.simplify(l2**2-X2+x)
f=sp.simplify(X3.subs(y**2,x**3+x))
f=sp.factor(sp.simplify(sp.together(f).subs(y,sp.Symbol('Y'))))
print(f)
