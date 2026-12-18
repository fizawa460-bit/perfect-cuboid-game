"""audit-keff-start: independent Lemma-Y chain with (1) k_eff = k_c + 2 k_s on every defect band/level term and
(2) the sub-label7 sec.4 start  E(s0) <= 2 pi a - pi (cosh s0 - 1) |P|,  |P| >= 2a + 4 - |C|_plain - #{depth < T}.
No project module imported. Lambda(T), rho_f(T) follow the E19/chain22 definitions (as re-derived in audit2/chainY).
M(a) is affine in a for each T; fixed point a* = (cst + tc B)/(1 - tc A), min over T (step 0.005)."""
import math, sys
pi = math.pi
L = math.acosh(1 + math.sqrt(2)); l0 = 2 * L
sigma = math.sqrt(1 + (2 * pi / l0) ** 2); c = 1 / sigma; r1 = math.asinh(1 / sigma)
Rc = math.acosh(1 / (math.tan(pi / 8) * math.tan(pi / 3)))
CH2 = math.cosh(L / 2) - 1
S0 = L / 2
EPS0 = 0.13; TAU = 5.0; SEEDMAX = 4.8969; RSEED = 10.78
e = 2 * math.atanh(math.exp(-TAU)); rr = math.tanh(0.5); lam = 2 / (1 - rr * rr); ff = lam ** 2 * (math.exp(2 * e) - 1)
K = (((2 / rr) * (e + rr * rr / 4 * ff) + rr * ff) / 2 + e) / e; K1 = K - 1 + math.exp(e)
beta = 1 / (1 - math.exp(-2 * TAU))
def direct(T, s): return beta * K1 * math.exp(1 - T) * (s * math.exp(s) + math.sinh(s))
def err(T, s, La):
    top = max(La, SEEDMAX); E = direct(T, top)
    if E >= L: return math.inf
    return direct(T, s) + 2 * math.sinh(E / 2) * math.sinh(s) / math.sinh(top)
def bis(pred, lo, hi):
    for _ in range(100):
        m = (lo + hi) / 2
        if pred(m): lo = m
        else: hi = m
    return lo
def Lam(T): return bis(lambda m: err(T, m, m) < L, 0.0, T)
def rhof(T, La): return bis(lambda m: err(T, m + 1, La) < EPS0 and T - m - 2 >= TAU, 0.0, T)
def nvert(s1, s2, ke):
    """#vertices with X1-depth in [s1,s2): their l/2-discs (area >= pi CH2) lie in the band [s1-l/2, s2+l/2) of the
    defects; band area <= sum_q theta_q (cosh hi - cosh lo) = ke pi (...)"""
    return ke * (math.cosh(s2 + L / 2) - math.cosh(max(s1 - L / 2, 0.0))) / CH2
def affine(T, ke, start, wC, wE):
    """returns (A, B): M <= A a + B, or None if T inadmissible"""
    La = Lam(T); rf = rhof(T, La)
    if T < RSEED + L or T - La / 2 - 1 < TAU or rf - Rc < r1 or rf + L >= La: return None
    if (La - L) / 2 < 1 or err(T, (La - L) / 2 + 1, La) >= EPS0: return None
    T0 = T - Rc
    LF = ke * pi * math.sinh(T0)                       # H^1{depth = T0} <= sum theta_q sinh T0
    NL = nvert(T0, T, ke)
    cy = 1.5 / pi * (sigma * LF + pi * NL)             # (3/2pi)(sigma L_F + pi N_L)
    fw = nvert(0.0, L, ke) + max(0.5, wE) * nvert(L, T, ke)
    fL = nvert(T - L, T, ke)
    def area_plain(r):                                 # coefficient of a in the area term, constant 0
        return (2 * pi * math.exp(-c * (r - Rc - r1)), 0.0)
    r2 = La - L
    # |C| <= y_plain(Lambda - l) + f_L  (independent of the new start: no circularity)
    aC, bC = area_plain(r2); Ca, Cb = 1.5 / pi * aC, 1.5 / pi * bC + cy + fL
    def area(r):
        p = area_plain(r)
        if start == 'plain': return p
        s = r - Rc; assert s >= S0 >= r1
        q = math.cosh(S0) - 1; Nlow = nvert(0.0, T, ke)
        # B0 = 2 pi a - pi q (2a + 4 - (Ca a + Cb) - Nlow)
        ba, bb = 2 * pi - pi * q * (2 - Ca), -pi * q * (4 - Cb - Nlow)
        f = math.exp(-c * (s - S0))
        n = (ba * f, bb * f)
        return n                                       # caller takes the better of the two affine bounds
    out = []
    for which in ([start] if start == 'plain' else ['plain', start]):
        def y(r):
            a_, b_ = (area_plain(r) if which == 'plain' else area(r))
            return 1.5 / pi * a_, 1.5 / pi * b_ + cy
        y1a, y1b = y(rf); y2a, y2b = y(r2)
        A = y1a + (1 + wC) * y2a
        B = fw + y1b + (1 + wC) * (y2b + fL)
        out.append((A, B))
    return out
def bound(ke=4, start='plain', cst=9, tc=5.5, wC=2/11, wE=6/11, T1=12.0, T2=40.0):
    best = (math.inf, None, None); T = T1
    while T < T2:
        p = affine(T, ke, start, wC, wE)
        if p:
            for A, B in p:
                if tc * A < 1:
                    a = (cst + tc * B) / (1 - tc * A)
                    if a < best[0]: best = (a, T, tc * A)
        T += 0.005
    return math.log10(best[0]), best[1], best[2]
ROWS = [("C''", {}), ("K_near", dict(cst=3, tc=1.5, wC=0.0, wE=2/3)),
        ("C'", dict(cst=11, tc=49/6, wC=2/7, wE=26/49)), ("cone6", dict(cst=7, wC=6/11))]
if __name__ == '__main__':
    h = math.acosh(math.cos(pi / 4) / math.sin(pi / 8))
    side = math.acosh((math.cos(pi / 4) + math.cos(pi / 4) ** 2) / math.sin(pi / 4) ** 2)
    print("l=%.5f side(pi/4 equilateral)=%.5f height=%.4f s0=%.4f r1=%.4f Rc=%.4f c=%.4f" % (L, side, h, S0, r1, Rc, c))
    q = math.cosh(S0) - 1
    print("sector area per P-anchor pi(cosh s0-1)=%.4f ; 3 sectors / triangle area = %.4f ; start factor ~ (1-q)e^{c(s0-r1)} = %.4f"
          % (pi * q, 3 * q, (1 - q) * math.exp(c * (S0 - r1))))
    for ke in [float(x) for x in (sys.argv[1:] or ['4', '6'])]:
        for st in ('plain', 'disk'):
            print("k_eff=%g %-5s " % (ke, st) + " | ".join("%s %.3f (T*=%.2f, tcA=%.3f)" % ((lab,) + bound(ke=ke, start=st, **kw))
                                                         for lab, kw in ROWS), flush=True)
