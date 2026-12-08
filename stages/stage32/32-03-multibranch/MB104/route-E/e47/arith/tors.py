# is the point over an edge vertex torsion on the j=128 curve? curve y^2=x(x-1)(x+i), branch 0,1,-i,inf; test x0=-1 and x0=i
from sympy import I, symbols, expand, Rational, simplify, nsimplify, Poly, sqrt
import sympy as sp
x=symbols('x')
# general Weierstrass y^2 = x^3 + a2 x^2 + a4 x  ; f = x(x-1)(x+i) = x^3 + (i-1) x^2 - i x
a2=I-1; a4=-I
# convert to y^2 = x^3 + A x + B via x = X - a2/3
A=sp.expand(a4 - a2**2/3); B=sp.expand(2*a2**3/27 - a2*a4/3)
print('j=',sp.nsimplify(sp.simplify(1728*4*A**3/(4*A**3+27*B**2))))
# division polynomials psi_n as polys in X with y^2 = X^3+AX+B, using standard recursion (psi even contain y; use f-version)
X=symbols('X'); F=X**3+A*X+B
def divpolys(N):
    # f_n: psi_n for odd n, psi_n/(2y) for even n
    f={0:sp.Integer(0),1:sp.Integer(1),2:sp.Integer(1),3:3*X**4+6*A*X**2+12*B*X-A**2,
       4:2*(X**6+5*A*X**4+20*B*X**3-5*A**2*X**2-4*A*B*X-8*B**2-A**3)}
    FF=(2*2*F)**2  # (2y)^4 = 16 F^2
    for n in range(5,N+1):
        m=n//2
        if n%2==1:
            if m%2==0: v=FF*f[m+2]*f[m]**3 - f[m-1]*f[m+1]**3
            else: v=f[m+2]*f[m]**3 - FF*f[m-1]*f[m+1]**3
        else:
            v=f[m]*(f[m+2]*f[m-1]**2 - f[m-2]*f[m+1]**2)
        f[n]=sp.expand(v)
    return f
f=divpolys(26)
for x0 in [-1, I]:
    X0=x0 - a2/3
    hits=[n for n in range(2,27) if sp.simplify(sp.expand(f[n].subs(X,X0)))==0]
    print('x0=',x0,'torsion orders found (n with psi_n(x0)=0):',hits)
