import sympy as sp
from fractions import Fraction as Fr

s, phi, psi, Y = sp.symbols('s phi psi Y')

def build_model(f, s0, Q0):
    """quartic Q^2=f(s), origin (s0,Q0). Returns (phi_expr(s,Q), psi_expr, cubic_in_phi, d)
       with model Y^2 = d * cubic(phi), Y = psi - shift(phi)."""
    u = sp.Symbol('u')
    Qser = sp.expand(sp.series(-sp.sqrt(f.subs(s, u+s0)), u, 0, 6).removeO()).subs(u, s-s0)
    Q = sp.Symbol('Q')
    def conds(N, order):
        e = sp.expand(N.subs(Q, Qser))
        return [sp.simplify(e.coeff(s-s0, k)) for k in range(order)]
    # phi
    p2,p1,p0,r0 = sp.symbols('p2 p1 p0 r0')
    Np = p2*s**2+p1*s+p0 + Q*r0
    M,_ = sp.linear_eq_to_matrix(conds(Np,2), [p2,p1,p0,r0])
    ns = M.nullspace()
    assert len(ns)==2
    # pick the nonconstant basis vector (the one that is not (s-s0)^2)
    vec = None
    for v in ns:
        cand = sum(sp.expand(v[i]*[s**2,s,1,Q][i]) for i in range(4))
        if sp.expand(cand - (s-s0)**2) != 0 and cand != 0:
            vec = v; Nphi = cand
    assert vec is not None
    r_phi = sp.expand(Nphi).coeff(Q)
    phi_of = Nphi/(s-s0)**2
    # psi
    p3,p2_,p1_,p0_,r1,r_0 = sp.symbols('p3 p2_ p1_ p0_ r1 r_0')
    Ns = p3*s**3+p2_*s**2+p1_*s+p0_ + Q*(r1*s+r_0)
    M2,_ = sp.linear_eq_to_matrix(conds(Ns,3), [p3,p2_,p1_,p0_,r1,r_0])
    ns2 = M2.nullspace()
    assert len(ns2)==3, len(ns2)
    psi_of = None
    for v in ns2:
        cand = sum(sp.expand(v[i]*[s**3,s**2,s,1,Q*s,Q][i]) for i in range(6))
        if cand==0: continue
        # genuine psi: pole order exactly 3 at origin <=> numerator nonzero at (s0,Q0)
        if sp.simplify(cand.subs({s: s0, Q: Q0})) == 0: continue
        psi_of = cand/(s-s0)**3; Npsi = cand; break
    assert psi_of is not None
    # eliminate: Q from phi: Nphi = phi (s-s0)^2 -> Q linear
    Qexpr = (phi*(s-s0)**2 - (Nphi - r_phi*Q))/r_phi
    eq1 = sp.expand(psi*(s-s0)**3 - Npsi.subs(Q, Qexpr))
    eq2 = sp.expand(Qexpr**2 - f)
    g = sp.gcd(eq1, eq2, s)
    eq1q,_ = sp.div(eq1, g, s); eq2q,_ = sp.div(eq2, g, s)
    if sp.Poly(eq1q, s).degree() > sp.Poly(eq2q, s).degree(): eq1q, eq2q = eq2q, eq1q
    a1 = sp.expand(eq1q).coeff(s,1); a0 = sp.expand(eq1q).coeff(s,0)
    s_sol = sp.simplify(-a0/a1)
    rel = sp.together(eq2q.subs(s, s_sol))
    num = sp.factor(sp.fraction(rel)[0])
    # pick the factor that is quadratic in psi and cubic in phi
    fac = None
    for fac_, e in sp.factor_list(num)[1]:
        P = sp.Poly(fac_, phi, psi)
        if P.degree(psi)==2 and P.degree(phi)==3: fac = fac_
    assert fac is not None
    # complete square in psi
    a_psi = sp.expand(fac).coeff(psi,1)
    # fac = A psi^2 + B psi + C ; shift psi = Y - B/(2A) -> use sympy: collect
    A2 = sp.expand(fac).coeff(psi,2)
    relY = sp.expand(fac.subs(psi, Y - a_psi/(2*A2)))
    assert sp.expand(relY).coeff(Y,1)==0
    cubic = sp.expand(relY - relY.coeff(Y,2)*Y**2)  # = -A2*(Y^2 - ...) -> relY = A2 Y^2 + cubic(phi)
    Acoef = relY.coeff(Y,2)
    d = sp.simplify(-cubic.coeff(phi,3)/Acoef)  # Y^2 = d * monic cubic
    monic = sp.expand(cubic/cubic.coeff(phi,3))
    return phi_of, psi_of, (a_psi/(2*A2)), monic, d

def analyze(name, f, s0, Q0, test_pts, target_roots):
    f = sp.expand(f.subs(s, s + s0))          # shift origin to s=0
    test_pts = [(sv - s0, Qv) for (sv, Qv) in test_pts]
    phi_of, psi_of, shiftc, monic, d = build_model(f, sp.Integer(0), Q0)
    roots = sp.solve(monic, phi)
    print(f"[{name}] my 2-torsion phi-roots: {roots}, d = {d}")
    # match roots to target roots
    import itertools
    Q = sp.Symbol('Q')
    for perm in itertools.permutations(target_roots):
        a = (perm[0]-perm[1])/(roots[0]-roots[1]); b = perm[0] - a*roots[0]
        if sp.simplify(a*roots[2]+b - perm[2]) != 0: continue
        da3 = sp.simplify(d*a**3)
        c2 = sp.Rational(da3)
        if c2 < 0: continue
        rn, rd = sp.fraction(c2); 
        def is_sq(n):
            n=int(n); r=int(n**0.5); return any((r+k)**2==n for k in (-1,0,1,2))
        if not (is_sq(rn) and is_sq(rd)): continue
        c = sp.sqrt(c2)
        print(f"[{name}] iso: X = {a}*phi + {b}, Y = {c}*Ymine")
        for (sv, Qv) in test_pts:
            phiv = sp.simplify(phi_of.subs({s:sv, Q:Qv}))
            psiv = sp.simplify(psi_of.subs({s:sv, Q:Qv}))
            Yv = sp.simplify(psiv + shiftc.subs(phi, phiv))
            X = sp.simplify(a*phiv + b); YY = sp.simplify(c*Yv)
            print(f"[{name}] test point (s,Q)=({sv},{Qv}) -> (X,Y) = ({X}, {YY})")
            return (X, YY)
    raise RuntimeError("no iso found")

# ---- Class I at t=2: quartic in Qtil=5Q: f=9s^4+82s^2+9, origin (0,3)
fI = 9*s**4 + 82*s**2 + 9
ptI = analyze("class I", fI, sp.Integer(0), sp.Integer(3), [(sp.Integer(1), sp.Integer(10))],
              [sp.Integer(0), sp.Rational(9,25), sp.Rational(-16,25)])
# ---- Class III at t=2: f = alpha(1-alpha s^2)^2 + 4 s^2, alpha=9/25; origin (-5/3, 10/3)
al = sp.Rational(9,25)
fIII = al*(1-al*s**2)**2 + 4*s**2
ptIII = analyze("class III", fIII, sp.Rational(-5,3), sp.Rational(10,3), [(sp.Integer(0), sp.Rational(3,5))],
                [sp.Integer(0), sp.Rational(544,625), sp.Integer(1)])
import pickle
pickle.dump({'I': (str(ptI[0]), str(ptI[1])), 'III': (str(ptIII[0]), str(ptIII[1]))}, open('/tmp/ranktest_pts.pkl','wb'))
