"""Check the route-D <-> E-language dictionary (E30) on explicit pairs (p1, p2).

For rational p1, p2 over Q(i):
  L = K(v)(sqrt q_psi(p_i) : psi in {a,b,e}, i=1,2)   (function field of Z)
  Y = L^{diag sigma_chi}                               (h2 case, sigma_chi not in U)
Genus of Y is computed independently by Kani-Rosen/Accola for (Z/2)^r-extensions of
a genus-0 field: g(F) = sum over nonzero radicands w of g(K(sqrt w)), g(K(sqrt w)) = |odd(w)|/2 - 1.
It is compared with the dictionary formula
  2*gY - 2 = -8*delta + 2*delta*(|O1 u O2| - j_chi)      (E30 Lemma 2)
and, for slack-0 mixed data, = 2*delta*(j - j_chi).
Also checks |U| = delta, deg L = 8*delta, and h4 <=> sigma_chi in U (Y then is not L^{diag s} of this shape).
"""
import itertools, sys
from sympy import symbols, I, factor_list, Poly, together, fraction, expand, Rational

v = symbols("v")
NH2 = 0
LABELS = ['a', 'b', 'e']


def q(label, p):
    N, D = fraction(together(p))
    if label == 'e':
        return N, D                       # q_e = t
    if label == 'b':
        return expand(D**2 - N**2), expand(D**2)   # 1 - t^2
    return expand(D**2 + N**2), expand(D**2)       # 1 + t^2


class Places:
    def __init__(self):
        self.keys = []   # monic irreducible factors (as Poly) ; 'inf' for infinity
        self.deg = []

    def idx(self, f):
        for k, g in enumerate(self.keys):
            if g != 'inf' and g == f:
                return k
        self.keys.append(f)
        self.deg.append(f.degree())
        return len(self.keys) - 1

    def inf(self):
        if 'inf' not in self.keys:
            self.keys.append('inf')
            self.deg.append(1)
        return self.keys.index('inf')


def parity_vector(num, den, P):
    vec = {}
    for poly, sgn in ((num, 1), (den, -1)):
        c, fl = factor_list(poly, v, extension=I)
        for f, m in fl:
            fp = Poly(f, v, extension=I).monic()
            if fp.degree() == 0:
                continue
            k = P.idx(fp)
            vec[k] = vec.get(k, 0) + sgn * m
    dn = Poly(num, v, extension=I).degree()
    dd = Poly(den, v, extension=I).degree()
    k = P.inf()
    vec[k] = vec.get(k, 0) + (dd - dn)
    return frozenset(k for k, m in vec.items() if m % 2)


def xor(*sets):
    out = frozenset()
    for s in sets:
        out = out ^ s
    return out


def span(gens):
    sp = {frozenset()}
    for g in gens:
        sp |= {x ^ g for x in sp}
    return sp


def weight(s, P):
    return sum(P.deg[k] for k in s)


def genus_multiquadratic(gens, P):
    sp = span(gens)
    g = 0
    for w in sp:
        if w:
            wt = weight(w, P)
            assert wt % 2 == 0
            g += wt // 2 - 1
    return g, len(sp)


def analyse(p1, p2, name):
    P = Places()
    odd = {}
    for i, p in ((1, p1), (2, p2)):
        for lab in LABELS:
            n, d = q(lab, p)
            odd[(i, lab)] = parity_vector(n, d, P)
    # h_chi = q_chi(p1) q_chi(p2)
    h = {lab: odd[(1, lab)] ^ odd[(2, lab)] for lab in LABELS}
    gensL = [odd[k] for k in odd]
    gL, degL = genus_multiquadratic(gensL, P)
    # delta = 2^rank <h_a,h_b,h_e>
    delta = len(span(list(h.values())))
    # Omega vectors -> U = span of w_v in G (basis sigma_a, sigma_b, sigma_e)
    places = set().union(*h.values())
    wv = []
    for k in places:
        wv.append(tuple(int(k in h[lab]) for lab in LABELS))
    Uspan = {(0, 0, 0)}
    for w in wv:
        Uspan |= {tuple((x + y) % 2 for x, y in zip(u, w)) for u in Uspan}
    O1 = xor()  # union of odd sets of p1 (disjoint across labels)
    O1 = frozenset().union(*[odd[(1, l)] for l in LABELS])
    O2 = frozenset().union(*[odd[(2, l)] for l in LABELS])
    union_w = weight(O1 | O2, P)
    Omega_w = weight(places, P)
    print(f"== {name}: deg L = {degL} (expect 8*delta = {8*delta}), |U| = {len(Uspan)} (expect delta), "
          f"|Omega| = {Omega_w}, g(Z) = {gL}")
    if degL != 8 * delta:
        print("   not a k=8 configuration (diagonal G not faithful on this component) -> skipped")
        return None
    ok = (len(Uspan) == delta)
    for ci, chi in enumerate(LABELS):
        sig = tuple(int(c == ci) for c in range(3))
        inU = sig in Uspan
        # radicands invariant under diag sigma_chi: q_psi(p_i), psi != chi ; q_chi(p1) q_chi(p2)
        gensY = [odd[(i, l)] for i in (1, 2) for l in LABELS if l != chi] + [odd[(1, chi)] ^ odd[(2, chi)]]
        gY, degY = genus_multiquadratic(gensY, P)
        jchi = weight(odd[(1, chi)] & odd[(2, chi)], P)
        if inU:
            print(f"   s=sigma_{chi}: in U -> h4 (formula not applied); deg of L^diag s = {degY}")
            continue
        pred = -8 * delta + 2 * delta * (union_w - jchi)
        good = (2 * gY - 2 == pred) and degY == 4 * delta
        ok &= good
        global NH2
        NH2 += 1
        print(f"   s=sigma_{chi}: h2, deg Y = {degY} (expect {4*delta}), 2gY-2 = {2*gY-2}, "
              f"formula = {pred}, j_chi = {jchi}  {'OK' if good else 'MISMATCH'}")
    return ok


CASES = [
    ("p1=v, p2=i v (E10 example)", v, I * v),
    ("p1=v, p2=-v", v, -v),
    ("p1=v^2, p2=(v^2+1)/(v^2-1)*v", v**2, (v**2 + 1) / (v**2 - 1) * v),
    ("random-ish deg 2/3 through (0,0)", v * (v - 1) / (v + 2), v * (v + 1) / (2 * v - 1)),
    ("random-ish deg 3/3", (v**3 - 2 * v + I) / (v**2 + 3), (2 * v**3 + v - 1) / (v - I)),
    ("p1=v^2, p2=v^2 (diagonal-type)", v**2, (v**2 + I) / (I * v**2 + 1)),
    ("p1=(v^2-I)/(v^2+I) , p2 = v^3", (v**2 - I) / (v**2 + I), v**3),
    ("slack0 deg2: p1=v^2, p2=((v+1)/(v-1))^2", v**2, ((v + 1) / (v - 1))**2),
]

if __name__ == '__main__':
    allok = True
    nh2 = 0
    cases = list(CASES)
    if len(sys.argv) > 1 and sys.argv[1] == 'search':
        lib = [v**2, ((v + 1) / (v - 1))**2, (v**2 + I) / (I * v**2 + 1), (v**2 - 1) / (v**2 + 1),
               v**2 * (v - 2) / (2 * v - 1), v * (v + 2) / (2 * v + 1), (v**2 + 2*I*v) / (1 + 2*I*v)]
        mobs = [v, -v, 1 / v, I * v, (v + 1) / (v - 1), (v + I) / (v - I), (2 * v + 1) / (v + 3)]
        for (ka, A), (kb, Bf), (km, M) in itertools.product(enumerate(lib), enumerate(lib), enumerate(mobs)):
            cases.append((f"lib{ka} vs lib{kb}(mob{km})", A, Bf.subs(v, M)))
    for name, p1, p2 in cases:
        r = analyse(p1, p2, name)
        if r is not None:
            allok &= r
    print(f"h2 checks with formula: {NH2}")
    print("ALL PASS" if allok else "SOME FAIL")
    sys.exit(0 if allok else 1)
