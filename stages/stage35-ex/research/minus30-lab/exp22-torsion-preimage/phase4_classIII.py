import sympy as sp
t, m, phi, psi, Y = sp.symbols('t m phi psi Y')
gam = (t**2-1)/(t**2+1)
alpha = gam**2
beta = 4*t**2/(t**2+1)**2
bp = 2*t/(t**2+1)
# F_III (forget d), chart: affine p=1, lines through origin's conic point:
# x = -2 bp gam m/(1+alpha m^2), y = bp (1-alpha m^2)/(gam (1+alpha m^2)), Qt = q gam (1+alpha m^2)
# Qt^2 = (1-alpha m^2)^2 + 4 alpha^3 m^2 ; origin (m,Qt) = (0,1)
A = alpha*(2*alpha**2 - 1)
f = (1-alpha*m**2)**2 + 4*alpha**3*m**2
mm = (phi + A)/psi
rel = sp.together((phi*mm**2 - 1)**2 - ((1-alpha*mm**2)**2 + 4*alpha**3*mm**2))
num = sp.factor(sp.fraction(rel)[0])
fac = None
for fac_, e in sp.factor_list(num)[1]:
    P = sp.Poly(fac_, phi, psi)
    if P.degree(psi) == 2 and P.degree(phi) == 3: fac = fac_
assert fac is not None
A2 = sp.expand(fac).coeff(psi, 2); B1 = sp.expand(fac).coeff(psi, 1)
relY = sp.expand(fac.subs(psi, Y - B1/(2*A2)))
assert sp.simplify(sp.expand(relY).coeff(Y, 1)) == 0
cubic = sp.expand(relY - relY.coeff(Y, 2)*Y**2)
lc = cubic.coeff(phi, 3)
monic = sp.expand(cubic/lc)
print("monic cubic:", sp.factor(monic))
roots = [sp.simplify(r) for r in sp.solve(monic, phi)]
print("2-torsion phi-values:", roots)
# j check vs E0: roots {0, 1-alpha^2, 1}: j = 256 (a^2-ab+b^2)^3/(a^2 b^2 (a-b)^2), a=1-alpha^2, b=1
aE, bE = 1-alpha**2, sp.Integer(1)
jE0 = 256*(aE**2 - aE*bE + bE**2)**3/(aE**2 * bE**2 * (aE-bE)**2)
r = roots
a_, b_ = sp.simplify(r[0]-r[2]), sp.simplify(r[1]-r[2])
jMine = sp.simplify(256*(a_**2 - a_*b_ + b_**2)**3/(a_**2 * b_**2 * (a_-b_)**2))
print("j matches E0:", sp.simplify(jMine - jE0) == 0)

def is_square_ratfunc(fr):
    fr = sp.together(fr); num_, den_ = sp.fraction(fr)
    def ok(poly):
        coeff, facs = sp.factor_list(poly, t)
        c = sp.Rational(coeff)
        if c < 0: return False
        def int_sq(n):
            n=int(n); rr=int(n**0.5)
            return any((rr+k)**2==n for k in (-1,0,1,2))
        return int_sq(c.p) and int_sq(c.q) and all(e%2==0 for _,e in facs)
    return ok(num_) and ok(den_)
def sqrt_ratfunc(fr):
    fr = sp.together(fr); num_, den_ = sp.fraction(fr)
    def sq(poly):
        coeff, facs = sp.factor_list(poly, t)
        out = sp.sqrt(sp.Rational(coeff))
        for fac2,e in facs: out *= fac2**(e//2)
        return out
    return sp.simplify(sq(num_)/sq(den_))

def pullback_m2(c):
    # Qt = c m^2 - 1 in Qt^2 = f(m): m^2 [ (c^2-alpha^2) m^2 - (2c - 2alpha + 4 alpha^3) ] = 0
    return sp.simplify((2*c - 2*alpha + 4*alpha**3)/(c**2 - alpha**2))

def chart_point(mv, Qtv):
    x = sp.simplify(-2*bp*gam*mv/(1+alpha*mv**2))
    y = sp.simplify(bp*(1-alpha*mv**2)/(gam*(1+alpha*mv**2)))
    q = sp.simplify(Qtv/(gam*(1+alpha*mv**2)))
    return x, y, q   # (x, y, q) with p = 1

print("\n--- candidate order-4 X-values (halves) ---")
order4_pts = []
for i, ri in enumerate(roots):
    others = [roots[j] for j in range(3) if j != i]
    D = sp.simplify((ri-others[0])*(ri-others[1]))
    if not is_square_ratfunc(D):
        print(f"root {ri}: D not square, skip"); continue
    sqD = sqrt_ratfunc(D)
    for c in [sp.simplify(ri+sqD), sp.simplify(ri-sqD)]:
        m2 = pullback_m2(c)
        sq = is_square_ratfunc(m2)
        print(f"root {ri}, c = {c}: m^2 = {sp.factor(sp.together(m2))}, square: {sq}")
        if sq:
            mv = sqrt_ratfunc(m2)
            for sgn in (1,-1):
                mstar = sgn*mv
                Qtstar = sp.simplify(c*mstar**2 - 1)
                x, y, q = chart_point(mstar, Qtstar)
                order4_pts.append((x,y,q))
                print(f"    m={mstar}: (x,y,p,q) = ({x}, {y}, 1, {q})")
print("\n--- all torsion points of F_III and lifts to C (d^2 = (x^2+y^2)/beta) ---")
FI_pts = [(0,bp,gam,1),(0,bp,gam,-1),(0,-bp,gam,1),(0,-bp,gam,-1)]
FI_pts += [(x,y,sp.Integer(1),q) for (x,y,q) in order4_pts]
for (x,y,p,q) in FI_pts:
    d2 = sp.simplify((x**2 + y**2)/beta)
    sq = is_square_ratfunc(d2)
    dv = sqrt_ratfunc(d2) if sq else None
    print(f"F_III pt ({sp.simplify(x)}, {sp.simplify(y)}, {p}, {sp.simplify(q)}): d^2 = {sp.factor(sp.together(d2))} square={sq}" +
          (f" -> C [{sp.simplify(x)} : {sp.simplify(y)} : {p} : {sp.simplify(q)} : +-({dv})], xy=0: {sp.simplify(x*y)==0}" if sq else ""))
