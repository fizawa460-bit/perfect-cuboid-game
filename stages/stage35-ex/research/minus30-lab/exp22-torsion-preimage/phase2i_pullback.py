import sympy as sp
t, s = sp.symbols('t s')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
A = 1+alpha; B = 2*(alpha-1)
f = A*(s**4+1) + B*s**2
D = t**4-1
P2 = (2/(t**4-1))*((t**4+1)*(s**3+s) - (t**2+1)**2 * s**2)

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

tors_phi = [sp.Integer(0), -gam, -2*(t**4+1)/(t**4-1)]
for c in tors_phi:
    poly = sp.expand((c*(s-1)**2 - 2*gam*s)**2 - f)
    poly = sp.Poly(sp.together(poly), s)
    facs = sp.factor_list(poly.as_expr(), s)
    print(f"=== phi = {sp.simplify(c)} : factors over Q(t):")
    for fac, e in facs[1]:
        print("   factor deg", sp.Poly(fac, s).degree(), "exp", e, ":", sp.factor(fac))
    # rational roots
    roots = []
    for fac, e in facs[1]:
        if sp.Poly(fac, s).degree() == 1:
            r = sp.solve(fac, s)[0]
            roots.append(sp.simplify(r))
    for sv in roots:
        if sp.simplify(sv - 1) == 0:
            print("   root s=1 (point (0,1,-gam,1) on F, degenerate image, lifts with y=0) -- skipped as spurious-for-this-c unless c matches")
            continue
        Qv = sp.simplify(c*(sv-1)**2 - 2*gam*sv)
        psiv = sp.simplify((Qv*sv + P2.subs(s, sv))/(sv-1)**3)
        Yv = sp.simplify(psiv - (4*c + 8*(t**4+1)/D)/8)
        y = sp.simplify((1-sv**2)/(1+sv**2)); p = sp.simplify(2*sv/(1+sv**2)); q = sp.simplify(Qv/(1+sv**2))
        print(f"   root s = {sv}, Q = {Qv}, Y = {Yv}  -> F-point (y,p,q,d) = ({y}, {p}, {q}, 1)")
        if Yv == 0:
            x2 = sp.simplify(beta - y**2)
            sq = is_square_ratfunc(x2)
            print(f"      ** TORSION point on F. lift: x^2 = beta - y^2 = {sp.factor(sp.together(x2))}, square in Q(t): {sq}")
            if sq:
                xv = sqrt_ratfunc(x2)
                print(f"      ** lifts to C: [x:y:p:q:d] = [{xv} : {y} : {p} : {q} : 1] and x -> -x ; xy=0 ? {sp.simplify(xv*y)==0}")
