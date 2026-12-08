# Euclidean sub-orbifold (P^1; 2^4 at 0,inf,-1,-i) (legs unramified over 1 and i).
# E: y^2 = x(x+1)(x+i).  j-invariant, and whether x = 1, x = i are torsion x-coordinates (x-only doubling).
from sympy import I, symbols, expand, simplify, nsimplify, Rational, together, fraction, gcd, Poly, re, im
x = symbols('x')
f = expand(x*(x+1)*(x+I))
a = Poly(f, x).all_coeffs()  # x^3 + a2 x^2 + a1 x + a0
a2, a1, a0 = a[1], a[2], a[3]
# j for y^2=x^3+a2x^2+a1x+a0
b2 = 4*a2; b4 = 2*a1; b6 = 4*a0
b8 = b2*a0 - a1**2  # for a1=a3=0 forms: b8 = a2*4*a0... use standard with a1=a3=0
b8 = 4*a2*a0 - a1**2
c4 = b2**2 - 24*b4
disc = -b2**2*b8 - 8*b4**3 - 27*b6**2 + 9*b2*b4*b6
print("j =", simplify(c4**3/disc))
fp = f.diff(x)
def dbl(t):
    return simplify(fp.subs(x, t)**2/(4*f.subs(x, t)) - a2 - 2*t)
for x0 in (1, I):
    t = x0; hs = []
    for k in range(6):
        t = dbl(t)
        num, den = fraction(together(t))
        hs.append(max(len(str(num)), len(str(den))))
    print("x0 =", x0, "string-length of x(2^k P), k=1..6:", hs)
