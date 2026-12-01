import sympy as sp
t = sp.symbols('t')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
def is_square_ratfunc(fr):
    fr = sp.together(fr); num, den = sp.fraction(fr)
    def ok(poly):
        coeff, facs = sp.factor_list(poly, t)
        c = sp.Rational(coeff)
        if c < 0: return False
        def int_sq(n):
            n=int(n); r=int(n**0.5)
            return any((r+k)**2==n for k in (-1,0,1,2))
        return int_sq(c.p) and int_sq(c.q) and all(e%2==0 for _,e in facs)
    return ok(num) and ok(den)
r3 = -(t**4+6*t**2+1)/(t**4-1)
sqD3 = 4*t/(t**2-1)
for c in [sp.simplify(r3 + sqD3), sp.simplify(r3 - sqD3)]:
    s2 = sp.simplify((2*c*gam + 2*alpha + 4*beta)/(c**2 - alpha))
    print(f"c = {c}\n   s^2 = {sp.factor(sp.together(s2))}\n   square in Q(t): {is_square_ratfunc(s2)}")
# also verify duplication at t=2 for the gamma-halves in the monic model (X(2P) = gamma)
x = sp.Rational(13,5)
A2p = sp.Rational(41,15); A4p = sp.Rational(-9,25)
Y1sq = (x-sp.Rational(3,5))*(x+sp.Rational(3,5))*(x+sp.Rational(41,15))
lam2 = (3*x**2 + 2*A2p*x + A4p)**2/(4*Y1sq)
X2P = sp.simplify(lam2 - A2p - 2*x)
print("X(2P) at t=2 for X(P)=13/5 (gamma+2):", X2P, " (gamma(2) = 3/5)")
