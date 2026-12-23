#!/usr/bin/env python3
"""Montes type refinement for l=5 clusters m>=25 (big two).

Stage 1 (montes_big): cluster centre alpha0, G(w)=F(alpha0+w) Newton
segment slope -s (tau_D units, D=d), residual factor phi2^m2.
Montes type starts with Phi1 = z-alpha0 (deg delta=1, or deg 2 if
alpha0=theta in F_25), lambda1 = s/D, e1 = denom(lambda1),
f1 = deg phi2.  Next key polynomial
  Phi2 = sum_k C_k(z) 5^{e1 lambda1 (f1-k)} Phi1^{e1 k},
phi2(y) = sum c_k y^k, C_k a lift of c_k (integer, or a+bz if residue
field is F_25 with theta = z mod Phi1).  Expand F in Phi2, read the
Newton polygon with augmented valuation v1 (v1(Phi1)=lambda1, residue
Phi1/5^{lambda1} -> alpha2, root of phi2): segment of length m2 and
slope -lambda2 gives e2 = denom(lambda2), residual factor phi3^m3.
Iterate.  e = prod e_i (times initial d? no: lambda1 already includes
the d=3 slope, e1=30 there), f = delta * prod f_i.  Stop when
wild5(e) >= 25 (ORBIT>=25), or m_next = 1 (separable residual,
orbit = wild5(e)), or no segment of length m_next (Phi_next is the
key polynomial of the factor itself, orbit = wild5(e)).

All polynomial arithmetic modulo 5^{Aeff}, Aeff = A+170; valuations
< Aeff are exact.  Polynomial files parsed as text data only.

Usage: montes_type.py <polyfile> <label> [A]
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montes_big import (embed_coeff, factor_full, factor_f25,
                        hull_segments, residual_of_segment, sqrt_minus1,
                        taylor_G, v5_int, analyze_cluster, valuation_G)
from parse_big import parse_poly, newton
from newton_big import segment_residual
from residual_full_big import pdeg

OFFSET = 170


def wild5(n):
    w = 1
    while n % 5 == 0:
        n //= 5
        w *= 5
    return w


# ---- polynomials over ring R=(Z/mod)[tau]/(tau^DB-5), DB=1 or 3 ----
# coefficients are tuples of length DB; DB=1 is plain Z/mod.
DB = 1
MOD = None


def rzero():
    return (0,) * DB


def rone():
    return (1,) + (0,) * (DB - 1)


def radd(x, y):
    return tuple((a + b) % MOD for a, b in zip(x, y))


def rsub(x, y):
    return tuple((a - b) % MOD for a, b in zip(x, y))


def rmul(x, y):
    out = [0] * DB
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b:
                    e = i + j
                    out[e % DB] = (out[e % DB]
                                   + a * b * 5 ** (e // DB)) % MOD
    return tuple(out)


def rtau_pow(e):
    out = [0] * DB
    out[e % DB] = pow(5, e // DB, MOD)
    return tuple(out)


def rval_unit(el):
    """tau-valuation (v'(tau)=1, v'(5)=DB) and unit residue in F_5."""
    best = None
    for i, a in enumerate(el):
        v = i + DB * v5_int(a)
        if best is None or v < best[0]:
            best = (v, i, a)
    v, i, a = best
    return v, (a // 5 ** ((v - i) // DB)) % 5


def ptrim(a):
    a = list(a)
    while a and all(x == 0 for x in a[-1]):
        a.pop()
    return a


def padd(a, b):
    n = max(len(a), len(b))
    return ptrim([radd(a[i] if i < len(a) else rzero(),
                       b[i] if i < len(b) else rzero())
                  for i in range(n)])


def pmul(a, b):
    if not a or not b:
        return []
    out = [rzero()] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if any(x):
            for j, y in enumerate(b):
                if any(y):
                    out[i + j] = radd(out[i + j], rmul(x, y))
    return ptrim(out)


def ppow(a, e):
    r = [rone()]
    while e:
        if e & 1:
            r = pmul(r, a)
        a = pmul(a, a)
        e >>= 1
    return r


def pdivrem(a, b):
    """b monic (leading coeff rone). Returns (q, r)."""
    a = list(a)
    db = len(b) - 1
    assert b[-1] == rone(), b[-1]
    q = [rzero()] * max(0, len(a) - db)
    for k in range(len(a) - 1, db - 1, -1):
        c = a[k]
        if any(c):
            q[k - db] = c
            for j in range(db + 1):
                a[k - db + j] = rsub(a[k - db + j], rmul(c, b[j]))
    return ptrim(q), ptrim(a[:db] if db else [])


def expand_in(F, Phi):
    """F = sum_j B_j Phi^j, deg B_j < deg Phi. Returns [B_j]."""
    out = []
    cur = ptrim(list(F))
    while cur:
        q, r = pdivrem(cur, Phi)
        out.append(r)
        cur = q
    return out


class TypeState:
    """History of Montes stages.  stages[i] = dict(Phi, lam, phi_next,
    alpha_next, e, f) for i>=1 (1-indexed in list order stages[0] is
    stage 1).  theta = (p0,p1) if residue field F_25 else None.
    alpha_next / residue elements are (a,b) in F_5[theta] (b=0 if
    no theta)."""

    def __init__(self, theta, mod, Aeff):
        self.theta = theta
        self.mod = mod
        self.Aeff = Aeff
        self.Aval = DB * Aeff     # valuation precision in tau units
        self.stages = []

    def res_mul(self, x, y):
        if not self.theta:
            return (x[0] * y[0] % 5, 0)
        p0, p1 = self.theta
        return ((x[0] * y[0] - x[1] * y[1] * p0) % 5,
                (x[0] * y[1] + x[1] * y[0] - x[1] * y[1] * p1) % 5)

    def res_add(self, x, y):
        return ((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)

    def res_pow(self, x, e):
        r = (1, 0)
        while e:
            if e & 1:
                r = self.res_mul(r, x)
            x = self.res_mul(x, x)
            e >>= 1
        return r

    def val_unit(self, B, i):
        """Augmented valuation v_i(B) and unit residue."""
        if i == 0:
            if not B:
                return None, None
            vals = [rval_unit(c) for c in B]
            v = min(x[0] for x in vals)
            if v >= self.Aval:
                return None, None
            unit = (0, 0)
            for k, (vk, uk) in enumerate(vals):
                if vk == v:
                    unit = self.res_add(
                        unit, self.res_mul((uk, 0), self.res_pow(
                            self.alpha0, k)))
            return Fraction(v), unit
        st = self.stages[i - 1]
        Phi, lam, alpha_next = st['Phi'], st['lam'], st['alpha_next']
        coeffs = expand_in(B, Phi) if B else []
        best = None
        terms = []
        for k, Bk in enumerate(coeffs):
            if not Bk:
                continue
            vk, uk = self.val_unit(Bk, i - 1)
            if vk is None:
                continue
            t = vk + k * lam
            terms.append((t, k, uk))
            if best is None or t < best:
                best = t
        if best is None or best >= self.Aval:
            return None, None
        unit = (0, 0)
        for t, k, uk in terms:
            if t == best:
                unit = self.res_add(
                    unit, self.res_mul(uk, self.res_pow(alpha_next, k)))
        return best, unit

    def teichmuller(self, c):
        """Teichmueller lift of residue element c=(a,b) to polynomial
        C(z), deg < deg Phi_1, ring coefficients, via X -> X^5
        iteration modulo Phi_1."""
        if c == (0, 0):
            return []
        if not hasattr(self, '_teich_cache'):
            self._teich_cache = {}
        if c in self._teich_cache:
            return self._teich_cache[c]
        Phi1 = self.stages[0]['Phi']
        if os.environ.get('LIFT') == 'balanced':
            bal = lambda a: a if a <= 2 else a - 5
            if self.theta:
                return [(bal(c[0]) % self.mod,),
                        (bal(c[1]) % self.mod,)]
            return [(bal(c[0]) % self.mod,) + (0,) * (DB - 1)]
        if self.theta:
            X = [(c[0] % self.mod,), (c[1] % self.mod,)]
        else:
            X = [(c[0] % self.mod,) + (0,) * (DB - 1)]
        for _ in range(self.Aeff):
            X = ppow(X, 5)
            _, X = pdivrem(X, Phi1)
        self._teich_cache[c] = X
        return X

    def construct_next_Phi(self, st):
        """Phi_next from stage st.  Term k: C_k * Phi^{e k} where C_k
        has v_i-valuation e*lam*(f-k) and unit residue phi_next[k].
        C_k = Teich(c/unit(monomial)) * monomial, monomial =
        pi^a prod_{j<i} Phi_j^{b_j} with matching valuation."""
        Phi, lam, phi_next = st['Phi'], st['lam'], st['phi_next']
        e = st.get('e_i', lam.denominator)
        f = pdeg(phi_next)
        i = self.stages.index(st) + 1
        Phi_e = ppow(Phi, e)
        out = []
        for k in range(f + 1):
            c = phi_next[k] if k < len(phi_next) else (0, 0)
            if c == (0, 0):
                continue
            V = e * lam * (f - k)
            # monomial search: pi^a prod_{j<i} Phi_j^{b_j}, v_i = V
            prev = self.stages[:i - 1]
            mono = None
            def search(idx, rem, cur):
                nonlocal mono
                if mono is not None:
                    return
                if idx == len(prev):
                    if rem.denominator == 1 and rem >= 0:
                        a = int(rem)
                        scale = rtau_pow(a) if DB == 3 else \
                            (pow(5, a, self.mod),)
                        mono = [rmul(x, scale) for x in cur] \
                            if cur else [scale]
                    return
                stj = prev[idx]
                bj_max = stj.get('e_i', stj['lam'].denominator) * \
                    pdeg(stj['phi_next'])
                for bj in range(bj_max):
                    if bj * stj['lam'] > rem:
                        break
                    search(idx + 1, rem - bj * stj['lam'],
                           pmul(cur, ppow(stj['Phi'], bj))
                           if bj else cur)
                    if mono is not None:
                        return
            search(0, V, [(1,) + (0,) * (DB - 1)])
            assert mono is not None, ('no monomial', V, i)
            v_mono, unit_mono = self.val_unit(mono, i)
            assert v_mono == V, (v_mono, V)
            # adjust residue: Teich(c / unit_mono) * mono
            inv = None
            for a in range(5):
                for b in range(5 if self.theta else 1):
                    if self.res_mul(unit_mono, (a, b)) == (1, 0):
                        inv = (a, b)
            assert inv is not None
            Ck = pmul(self.teichmuller(self.res_mul(c, inv)), mono)
            term = pmul(Ck, ppow(Phi_e, k))
            out = padd(out, term)
        return out


def root_of_linear(phi, state):
    """phi degree1 over residue field: root (a,b)."""
    c0, c1 = phi[0], phi[1]
    # inverse of c1 in residue field by brute force
    for a in range(5):
        for b in range(5 if state.theta else 1):
            if state.res_mul(c1, (a, b)) == (1, 0):
                inv = (a, b)
                return state.res_mul((-c0[0] % 5, -c0[1] % 5), inv)
    raise ValueError(phi)


def refine(F, state, m_next, e_prod, indent):
    """Iterate Montes stages.  state.stages[-1] is current stage with
    phi_next multiplicity m_next in residual.  Returns verdict str."""
    while True:
        st = state.stages[-1]
        lam, phi_next = st['lam'], st['phi_next']
        e_i, f_i = st.get('e_i', lam.denominator), pdeg(phi_next)
        print(f'{indent}stage {len(state.stages)}: degPhi='
              f'{len(st["Phi"])-1} lambda={lam} e_i={e_i} f_i={f_i} '
              f'm_next={m_next} e_prod={e_prod}')
        if wild5(e_prod) >= 25:
            return f'ORBIT>=25 (e_prod={e_prod})'
        if m_next == 1:
            return f'orbit={wild5(e_prod)} (separable residual, ' \
                   f'e_prod={e_prod})'
        if f_i > 1:
            return f'UNDECIDED f_i={f_i}>1 at stage {len(state.stages)}'
        Phi_next = state.construct_next_Phi(st)
        M_next = len(Phi_next) - 1
        print(f'{indent} Phi_next deg={M_next}')
        B = expand_in(F, Phi_next)
        i = len(state.stages)          # v_i, i = current stage index
        pts = []
        for j, Bj in enumerate(B):
            v, unit = state.val_unit(Bj, i)
            pts.append((v, unit))
        print(f'{indent} v_i(B_j) j=0..{len(B)-1}: '
              f'{[str(p[0]) if p[0] is not None else None for p in pts]}')
        segs, hull = hull_segments([(j, pts[j][0])
                                     for j in range(len(pts))])
        print(f'{indent} hull={hull} segs={segs}')
        # find segment length m_next, slope -lam_next,
        # lam_next > e_i f_i lam
        cand = None
        for j1, j2, sl in segs:
            if j2 - j1 == m_next and -sl >= e_i * f_i * lam:
                cand = (j1, j2, sl)
        if cand is None:
            return (f'orbit={wild5(e_prod)} (no segment of length '
                    f'{m_next}; Phi_next is factor key polynomial, '
                    f'e_prod={e_prod})')
        j1, j2, sl = cand
        lam_next = -sl
        # certification: unknown-valuation points above line
        for j in range(j1, j2 + 1):
            if pts[j][0] is None:
                assert pts[j1][0] + sl * (j - j1) < state.Aval
        # Lattice residual: value group of v_i is (1/e_prod)Z.
        # Segment length L, height H; lattice step s=L/gcd(L,H*e_prod),
        # residual degree gcd(L,H*e_prod).  If residual is a polynomial
        # in y^t, effective degree divides by t and e_next=L/deg_eff.
        from math import gcd as _gcd
        L = j2 - j1
        H = pts[j1][0] - pts[j2][0]
        assert (H * e_prod).denominator == 1, (H, e_prod)
        g = _gcd(L, int(H * e_prod))
        step = L // g
        res_lat = []
        for k in range(g + 1):
            j = j1 + k * step
            if pts[j][0] == pts[j1][0] + sl * (j - j1):
                res_lat.append(pts[j][1])
            else:
                res_lat.append((0, 0))
        t = g
        while t > 1:
            if g % t == 0 and all(res_lat[k] == (0, 0)
                                  for k in range(g + 1) if k % t):
                break
            t -= 1
        res = [res_lat[k * t] for k in range(g // t + 1)]
        denom = L // (g // t)   # e_next
        print(f'{indent} lattice g={g} step={step} t={t} '
              f'res_eff_deg={g // t} e_next={denom}')
        if state.theta:
            facs = factor_f25(res, [(state.theta[0], 0),
                                    (state.theta[1], 0), (1, 0)])
        else:
            facs = factor_full(res)
        print(f'{indent} lambda_next={lam_next} e_next={denom} '
              f'residual facs={[(pdeg(f), m) for f, m in facs]}')
        if len(facs) != 1:
            # multiple residual factors: each is a separate branch;
            # report all (caller would need branching).  For our data
            # expect single factor.
            return (f'BRANCH residual facs='
                    f'{[(pdeg(f), m) for f, m in facs]} '
                    f'lambda_next={lam_next} e_prod={e_prod * denom}')
        phi_next2, m_next2 = facs[0]
        if pdeg(phi_next2) > 1:
            return (f'UNDECIDED residual factor degree '
                    f'{pdeg(phi_next2)}>1 lambda_next={lam_next} '
                    f'e_prod={e_prod * denom}')
        alpha_next2 = root_of_linear(phi_next2, state)
        state.stages.append(dict(Phi=Phi_next, lam=lam_next,
                                 phi_next=phi_next2,
                                 alpha_next=alpha_next2,
                                 e_i=denom))
        e_prod *= denom
        m_next = m_next2


def main():
    global DB, MOD
    polyfile, label = sys.argv[1], sys.argv[2]
    A = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    Aeff = A + OFFSET
    mod = 5 ** Aeff
    MOD = mod
    coeffs = parse_poly(open(polyfile).read())
    N = len(coeffs) - 1
    print(f'== {label} deg={N} A={A} Aeff={Aeff}')
    Rd = Aeff + 20
    for s0, prime in [(2, (2, -1)), (3, (2, 1))]:
        print(f' pi={prime} s0={s0}')
        t = sqrt_minus1(s0, Rd)
        emb = [embed_coeff(c, t, Rd) for c in coeffs]
        segs = newton(coeffs, 5, prime)
        for seg in segs:
            length, slope, x1, y1 = seg
            res, d = segment_residual(coeffs, 5, prime, seg)
            facs0 = factor_full(res)
            if not any(m >= int(os.environ.get('MMIN', '25')) for _, m in facs0):
                continue
            F, facs, r, C = analyze_cluster(
                coeffs, emb, seg, None, None, s0, A + OFFSET - 70)
            print(f' seg len={length} slope={slope} d={d} '
                  f'Rprime facs={[(pdeg(f), m) for f, m in facs]}')
            for phi, m in facs:
                if m < int(os.environ.get('MMIN', '25')):
                    continue
                delta = pdeg(phi)
                print(f' cluster delta={delta} m={m} size={d*delta*m}')
                # stage 1 via G Newton (montes_big)
                if d == 1 and delta == 1:
                    DB = 1
                    alpha = (-phi[0][0] * pow(phi[1][0], -1, 5)) % 5
                    G = taylor_G(F, alpha, m, Aeff, 'scalar')
                    ring, theta = 'scalar', None
                    Phi1 = [((-alpha) % mod,), (1,)]
                    alpha0 = (alpha, 0)
                    F_ring = [(x,) for x in F]
                elif d == 1 and delta == 2:
                    DB = 1
                    assert phi[2][0] == 1
                    theta = (phi[0][0], phi[1][0])
                    G = taylor_G(F, ('theta', theta[0], theta[1]), m,
                                 Aeff, 'theta')
                    ring = 'theta'
                    Phi1 = [(phi[0][0],), (phi[1][0],), (1,)]
                    alpha0 = (0, 1)      # theta itself
                    F_ring = [(x,) for x in F]
                elif d == 3 and delta == 1:
                    # base field K'=Q_5(tau), tau^3=5; lambda in tau
                    # units; wild5(e over K') = wild5(e over Q_5)
                    DB = 3
                    alpha_y = (-phi[0][0]
                               * pow(phi[1][0], -1, 5)) % 5
                    alpha = [a for a in range(5)
                             if a ** 3 % 5 == alpha_y][0]
                    G = taylor_G(F, alpha, m, Aeff, 'tau')
                    ring, theta = 'tau', None
                    Phi1 = [((-alpha_y) % mod, 0, 0), (0, 0, 0),
                            (0, 0, 0), (1, 0, 0)]
                    alpha0 = (alpha, 0)
                    F_ring = F
                else:
                    print(f'  SKIP d={d} delta={delta}')
                    continue
                pts = [valuation_G(G[j], ring, A) for j in range(m + 1)]
                gsegs, hull = hull_segments(
                    [(j, pts[j][0]) for j in range(m + 1)])
                print(f'  G hull={hull}')
                for j1, j2, sl in gsegs:
                    assert sl < 0
                    lam1 = Fraction(-sl)  # tau_D units (D=d)
                    res2, denom = residual_of_segment(pts, j1, j2, sl)
                    if theta:
                        facs2 = factor_f25(
                            res2, [(theta[0], 0), (theta[1], 0), (1, 0)])
                    else:
                        facs2 = factor_full(res2)
                    print(f'  G seg j={j1}..{j2} slope={sl} '
                          f'lambda1={lam1} e1={lam1.denominator} '
                          f'residual facs='
                          f'{[(pdeg(f), mm, f) for f, mm in facs2]}')
                    for phi2, m2 in facs2:
                        state = TypeState(theta, mod, Aeff)
                        state.alpha0 = alpha0
                        if pdeg(phi2) > 1:
                            print(f'   UNDECIDED phi2 degree '
                                  f'{pdeg(phi2)}>1')
                            continue
                        alpha2 = root_of_linear(phi2, state)
                        if theta:
                            # G residual variable is w^{e1}/5^{e1 lam1},
                            # w=z-theta; Montes variable is
                            # Phi1^{e1}/5^{e1 lam1}, Phi1=w(w+u),
                            # u=Phi1'(theta).  Root scales by u^{e1}.
                            u = (theta[1] % 5, 2)
                            alpha2 = state.res_mul(
                                alpha2,
                                state.res_pow(u, lam1.denominator))
                            phi2 = [(-alpha2[0] % 5, -alpha2[1] % 5),
                                    (1, 0)]
                        state.stages.append(
                            dict(Phi=Phi1, lam=lam1, phi_next=phi2,
                                 alpha_next=alpha2))
                        verdict = refine(F_ring, state, m2,
                                         lam1.denominator, '   ')
                        print(f'  => cluster branch verdict: {verdict}')


if __name__ == '__main__':
    main()
