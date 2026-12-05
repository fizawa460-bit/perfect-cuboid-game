"""E30 hold (1), audit follow-up 2026-12-05: check the h4 dictionary (s = sigma_chi in U).
Y = L^H, H = <(s,1),(1,s)>.  Predicted (derived in E30 section 2A):
   deg(Y/K) = 2*delta,   2*gY - 2 = -4*delta + delta*(|O1 u O2| - j_chi - m_chi),
   m_chi = # points of O1 symmetric-difference O2 with label chi  (places of O1 xor O2 as SETS carrying label chi; a point in both O1 and O2 with different labels is ramified, not counted).
Genus of Y by Kani-Rosen/Accola for multiquadratic extensions of genus 0 (same machinery as check_dictionary.py).
usage: python3 -I check_h4.py [search]"""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sympy import I
import check_dictionary as cd
from check_dictionary import v, q, Places, parity_vector, span, weight, genus_multiquadratic, LABELS

def analyse_h4(p1, p2, name):
    P = Places(); odd = {}
    for i, p in ((1, p1), (2, p2)):
        for lab in LABELS:
            n, d = q(lab, p); odd[(i, lab)] = parity_vector(n, d, P)
    gens = [(i, l) for i in (1, 2) for l in LABELS]
    h = {l: odd[(1, l)] ^ odd[(2, l)] for l in LABELS}
    delta = len(span(list(h.values())))
    gL, degL = genus_multiquadratic([odd[k] for k in gens], P)
    if degL != 8 * delta: return None
    places = set().union(*h.values())
    wv = [tuple(int(k in h[l]) for l in LABELS) for k in places]
    U = {(0, 0, 0)}
    for w in wv: U |= {tuple((x + y) % 2 for x, y in zip(u, w)) for u in U}
    O1 = frozenset().union(*[odd[(1, l)] for l in LABELS]); O2 = frozenset().union(*[odd[(2, l)] for l in LABELS])
    res = []
    for ci, chi in enumerate(LABELS):
        sig = tuple(int(c == ci) for c in range(3))
        if sig not in U: continue
        # element eps in F2^6 -> radicand vector; characters of (s,1),(1,s) are eps[(1,chi)], eps[(2,chi)]
        table = {}; ok = True
        for eps in itertools.product((0, 1), repeat=6):
            vec = frozenset()
            for e, k in zip(eps, gens):
                if e: vec = vec ^ odd[k]
            ch = (eps[gens.index((1, chi))], eps[gens.index((2, chi))])
            if table.setdefault(vec, ch) != ch: ok = False
        if not ok:
            res.append((chi, 'INCONSISTENT: (s,1) not in W (s in U but character not well defined)')); continue
        Yvecs = [vec for vec, ch in table.items() if ch == (0, 0)]
        sp = set(Yvecs)
        gY = sum(weight(w, P) // 2 - 1 for w in sp if w)
        degY = len(sp)
        jchi = weight(odd[(1, chi)] & odd[(2, chi)], P)
        mchi = weight((odd[(1, chi)] - O2) | (odd[(2, chi)] - O1), P)   # set-theoretic symmetric difference of O1, O2, label chi (label-mismatch points are NOT counted: they ramify)
        pred = -4 * delta + delta * (weight(O1 | O2, P) - jchi - mchi)
        good = (degY == 2 * delta) and (2 * gY - 2 == pred)
        res.append((chi, 'OK' if good else 'MISMATCH', 2 * gY - 2, pred, degY, 2 * delta, jchi, mchi, delta))
    return res

if __name__ == '__main__':
    from check_dictionary import CASES
    from sympy import symbols
    cases = list(CASES)
    if len(sys.argv) > 1 and sys.argv[1] == 'search':
        lib = [v**2, ((v + 1) / (v - 1))**2, (v**2 + I) / (I * v**2 + 1), (v**2 - 1) / (v**2 + 1),
               v**2 * (v - 2) / (2 * v - 1), v * (v + 2) / (2 * v + 1), (v**2 + 2*I*v) / (1 + 2*I*v)]
        mobs = [v, -v, 1 / v, I * v, (v + 1) / (v - 1), (v + I) / (v - I), (2 * v + 1) / (v + 3)]
        for (ka, A), (kb, Bf), (km, M) in itertools.product(enumerate(lib), enumerate(lib), enumerate(mobs)):
            cases.append((f"lib{ka} vs lib{kb}(mob{km})", A, Bf.subs(v, M)))
    n = bad = 0
    for name, p1, p2 in cases:
        r = analyse_h4(p1, p2, name)
        if not r: continue
        for t in r:
            n += 1
            print(name, t)
            if t[1] != 'OK': bad += 1
    print('h4 checks:', n, 'failures:', bad)
