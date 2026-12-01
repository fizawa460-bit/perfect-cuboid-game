import sympy as sp
t = sp.symbols('t', positive=True)
alpha = ((t**2-1)/(t**2+1))**2
beta  = 4*t**2/(t**2+1)**2

def is_square_ratfunc(f):
    """f in Q(t): square iff num and den are squares in Q[t] up to a common square factor.
       Check via factorization multiplicities."""
    f = sp.together(f)
    num, den = sp.fraction(f)
    def sqfree_ok(poly):
        fac = sp.factor_list(poly, t)
        coeff, factors = fac
        # leading coeff must be a square in Q up to factors' parity
        from sympy import Rational
        c = sp.Rational(coeff)
        if c < 0: return False
        # c = p/q in lowest terms: square iff p,q both squares
        def int_sq(n):
            n = int(n); r = int(n**0.5)
            return any((r+k)**2 == n for k in (-1,0,1,2))
        if not (int_sq(c.p) and int_sq(c.q)): return False
        return all(e % 2 == 0 for _, e in factors)
    return sqfree_ok(num) and sqfree_ok(den)

# Halving criterion: (r,0) in 2E(Q(t)) iff (r-a),(r-b) both squares in Q(t), for E: Y^2=X(X-a)(X-b)
classes = {'I {E4}': (alpha, -beta), 'II {E3}': (alpha, -1), 'III {E0}': (1-alpha**2, 1)}
for name,(a,b) in classes.items():
    roots = [sp.Integer(0), a, b]
    halv = []
    for r in roots:
        others = [o for o in roots if o != r]
        ok = all(is_square_ratfunc(sp.simplify(r-o)) for o in others)
        halv.append((sp.simplify(r), ok))
    print(name, "halvable 2-torsion points over Q(t):", halv)
print()
print("key non-square: 2*(t^4+1) square in Q(t)?", is_square_ratfunc(2*(t**4+1)))
print("alpha+1 =", sp.factor(sp.together(alpha+1)))
