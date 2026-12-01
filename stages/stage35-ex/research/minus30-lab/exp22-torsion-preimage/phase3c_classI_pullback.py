import sympy as sp
t, s = sp.symbols('t s')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
bp = 2*t/(t**2+1)
roots = [ -gam, gam, -(t**4+6*t**2+1)/(t**4-1) ]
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
def sqrt_ratfunc(fr):
    fr = sp.together(fr); num, den = sp.fraction(fr)
    def sq(poly):
        coeff, facs = sp.factor_list(poly, t)
        out = sp.sqrt(sp.Rational(coeff))
        for fac,e in facs: out *= fac**(e//2)
        return out
    return sp.simplify(sq(num)/sq(den))
# halving tests
halvable = []
for i, ri in enumerate(roots):
    others = [roots[j] for j in range(3) if j != i]
    D = sp.simplify((ri-others[0])*(ri-others[1]))
    sq = is_square_ratfunc(D)
    print(f"root {sp.simplify(ri)}: D = {sp.factor(sp.together(D))}, square: {sq}")
    if sq: halvable.append((ri, sqrt_ratfunc(D)))
print("halvable roots:", [(str(r), str(sp.simplify(sd))) for r, sd in halvable])
rh, sqD = halvable[0]
cvals = [sp.simplify(rh + sqD), sp.simplify(rh - sqD)]
print("order-4 phi-values:", cvals)
# pullback: s^2 = (2 c gam + 2 alpha + 4 beta)/(c^2 - alpha)
def pullback(c):
    s2 = sp.simplify((2*c*gam + 2*alpha + 4*beta)/(c**2 - alpha))
    return s2
pts = []
print("\n--- order-4 pullbacks ---")
for c in cvals:
    s2 = pullback(c)
    print(f"c = {c}: s^2 = {s2}, square in Q(t): {is_square_ratfunc(s2)}")
    sv = sqrt_ratfunc(s2)
    for sgn in (1,-1):
        sstar = sgn*sv
        Qstar = sp.simplify(c*sstar**2 - gam)
        x = sp.simplify(bp*(1-sstar**2)/(1+sstar**2)); y = sp.simplify(2*bp*sstar/(1+sstar**2)); q = sp.simplify(Qstar/(1+sstar**2))
        pts.append((x,y,q))
        print(f"   s={sstar}: (x,y,q,d) = ({x}, {y}, {q}, 1)")
print("\n--- all 8 torsion points of F_I and their lifts to C ---")
FI_pts = [(bp,0,gam), (bp,0,-gam), (-bp,0,gam), (-bp,0,-gam)] + pts
for (x,y,q) in FI_pts:
    p2 = sp.simplify(x**2 + alpha)
    sq = is_square_ratfunc(p2)
    pv = sqrt_ratfunc(p2) if sq else None
    print(f"F_I pt ({sp.simplify(x)}, {sp.simplify(y)}, {sp.simplify(q)}, 1): p^2 = {sp.factor(sp.together(p2))} square={sq}" +
          (f" -> C pts [{sp.simplify(x)} : {sp.simplify(y)} : +-({pv}) : {sp.simplify(q)} : 1], xy=0: {sp.simplify(x*y)==0}" if sq else ""))
