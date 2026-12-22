#!/usr/bin/env python3
"""Recursive Montes stages for l=5 clusters m>=25 (big two).

Stage 1 is montes_big.cluster_stage's shift; this script continues:
a segment of slope -s (in tau_D units, tau_D^D=5) with residual factor
phi2^m2, m2>1 inseparable, is rescaled w = tau_{D2}^{s_num} u,
D2 = D*denom(s), s_num = s*denom(s), shifted u = alpha2 + w2, and the
Newton polygon is read again.  e over Q_5 is D * (e over Q_5(tau_D));
a segment forces denom(s) | e_{tau_D}, and separable residual gives
e_{tau_D} = denom(s) exactly.  So 5-part(D*denom(s)) >= 25 decides
ORBIT>=25, separable with 5-part <= 5 decides orbit <= 5, otherwise
recurse on the subcluster (size denom(s)*deg(phi2)*m2).

Ring arithmetic for stages >= 2 is done by PARI/gp in
(Z/5^B)[tau]/(tau^D2-5) (times unramified theta if present), B chosen
so coefficients are correct modulo tau^{P2}, P2 = precision in tau_{D2}
units.  Polynomial files are parsed as text data only.

Usage: montes_rec.py <polyfile> <label> [A]   (A = base 5-adic digits
of valuation precision, default 60)
"""
import ast
import os
import subprocess
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import montes_big as mb
from montes_big import (embed_coeff, factor_full, factor_f25,
                        hull_segments, residual_of_segment, sqrt_minus1,
                        taylor_G, v5_int, analyze_cluster)
from parse_big import parse_poly, newton
from newton_big import segment_residual
from residual_full_big import pdeg

OFFSET = 170          # extra 5-adic digits carried through Taylor shift
EXTRA = 260           # G_j computed up to m+EXTRA for later stages


def wild5(n):
    w = 1
    while n % 5 == 0:
        n //= 5
        w *= 5
    return w


# ---- ring element representation -------------------------------------
# element of (Z/5^B)[tau]/(tau^D-5) [theta]/(theta^2+p1 theta+p0):
# list over e=0..D-1 of (a_e, b_e) meaning sum_e (a_e + b_e theta) tau^e
# (b_e = 0 if no theta).  Valuation in tau units:
# min_e e + D*min(v5(a_e), v5(b_e)).

def elem_val(el, D, P):
    """(v, unit residue) v exact if v < P else (None, None).
    Unit residue: (a,b) in F_5[theta] (b=0 if no theta)."""
    best = None
    for e, (a, b) in enumerate(el):
        v = e + D * min(v5_int(a), v5_int(b))
        if best is None or v < best[0]:
            best = (v, e, a, b)
    v, e, a, b = best
    if v >= P:
        return None, None
    q = (v - e) // D
    return v, ((a // 5 ** q) % 5, (b // 5 ** q) % 5)


def gp_shift(H, D, theta, alpha, B, Jmax):
    """H: list of ring elements (coeffs of u^k), alpha: int or
    ('theta',) meaning shift u = theta + w.  Returns G_j j=0..Jmax
    as ring elements, computed by gp subst in
    (Z/5^B)[tau]/(tau^D-5)[theta]."""
    def elem_gp(el):
        terms = []
        for e, (a, b) in enumerate(el):
            if a == 0 and b == 0:
                continue
            coeff = f'({a}+{b}*s)' if theta else f'{a}'
            terms.append(f'{coeff}*t^{e}' if e else coeff)
        body = '+'.join(terms) if terms else '0'
        return f'Mod(Mod({body}, t^{D}-5), 5^{B})'
    Hgp = '+'.join(f'{elem_gp(H[k])}*x^{k}' for k in range(len(H))
                   if any(a or b for a, b in H[k])) or '0'
    alpha_gp = 'Mod(s, s^2+%d*s+%d)' % (theta[1], theta[0]) \
        if alpha == ('theta',) else str(alpha)
    script = f"""
H = {Hgp};
G = subst(H, x, {alpha_gp} + x);
for(j=0, {Jmax}, c = polcoeff(G, j); cc = lift(lift(c)); \
print(j, " ", vector({D}, e, polcoeff(cc, e-1, t))));
"""
    out = subprocess.run(['gp', '-q'], input=script, capture_output=True,
                         text=True, timeout=3600)
    if out.returncode != 0:
        raise RuntimeError(f'gp failed: {out.stderr[:2000]}')
    G = [None] * (Jmax + 1)
    for line in out.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        j_str, vec_str = line.split(None, 1)
        vec = ast.literal_eval(vec_str)
        el = []
        for entry in vec:
            if isinstance(entry, tuple):
                el.append(entry)
            elif isinstance(entry, str):
                # gp prints e.g. '3*s+2' -- should not happen since we
                # extract t-coeffs; theta coeffs remain polynomials in s
                raise RuntimeError(f'unparsed gp entry {entry!r}')
            else:
                el.append((entry, 0))
        G[int(j_str)] = el
    assert all(g is not None for g in G)
    return G


def gp_shift_theta(H, D, theta, alpha, B, Jmax):
    """Like gp_shift but theta present: t-coefficients are polynomials
    in s; extract both components."""
    def elem_gp(el):
        terms = []
        for e, (a, b) in enumerate(el):
            if a == 0 and b == 0:
                continue
            terms.append(f'({a}+{b}*s)*t^{e}' if e else f'({a}+{b}*s)')
        body = '+'.join(terms) if terms else '0'
        return f'Mod(Mod({body}, t^{D}-5), 5^{B})'
    Hgp = '+'.join(f'{elem_gp(H[k])}*x^{k}' for k in range(len(H))
                   if any(a or b for a, b in H[k])) or '0'
    alpha_gp = 'Mod(s, s^2+%d*s+%d)' % (theta[1], theta[0]) \
        if alpha == ('theta',) else str(alpha)
    script = f"""
H = {Hgp};
G = subst(H, x, {alpha_gp} + x);
for(j=0, {Jmax}, c = polcoeff(G, j); cc = lift(lift(c)); \
print(j, " ", vector({D}, e, polcoeff(cc, e-1, t))));
"""
    out = subprocess.run(['gp', '-q'], input=script, capture_output=True,
                         text=True, timeout=3600)
    if out.returncode != 0:
        raise RuntimeError(f'gp failed: {out.stderr[:2000]}')
    G = [None] * (Jmax + 1)
    for line in out.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        j_str, vec_str = line.split(None, 1)
        # vec entries: integers or a*s+b / a*s / s forms
        inner = vec_str.strip()[1:-1]
        entries = [e.strip() for e in inner.split(',')] if inner else []
        el = []
        for entry in entries:
            # parse a*s+b with integers a,b (possibly negative)
            a = b = 0
            e = entry.replace('-', '+-').lstrip('+')
            for part in e.split('+'):
                if not part:
                    continue
                if part.endswith('*s'):
                    b = int(part[:-2])
                elif part == 's':
                    b = 1
                elif part == '-s':
                    b = -1
                else:
                    a = int(part)
            el.append((a, b))
        while len(el) < D:
            el.append((0, 0))
        G[int(j_str)] = el
    assert all(g is not None for g in G)
    return G


def recurse(H, D, theta, Lcur, P, depth, indent):
    """H[k] ring elements (D, theta), exactly Lcur roots with v>0,
    coefficients correct modulo tau^P.  Prints verdicts per subcluster.
    Returns list of verdict strings."""
    pts = [elem_val(H[j], D, P) for j in range(Lcur + 1)]
    print(f'{indent}stage depth={depth} D={D} theta={theta} '
          f'L={Lcur} P={P} v={[p[0] for p in pts]}')
    assert pts[Lcur][0] == 0, 'H_L not a unit'
    segs, hull = hull_segments([(j, pts[j][0]) for j in range(Lcur + 1)])
    print(f'{indent} hull={hull}')
    for j1, j2, sl in segs:
        for j in range(j1, j2 + 1):
            if pts[j][0] is None:
                assert pts[j1][0] + sl * (j - j1) < P, 'precision low'
    verdicts = []
    for j1, j2, sl in segs:
        assert sl < 0
        s = -sl
        denom = s.denominator
        res, _ = residual_of_segment(pts, j1, j2, sl)
        if theta:
            facs = factor_f25(res, [(theta[0], 0), (theta[1], 0),
                                    (1, 0)])
        else:
            facs = factor_full(res)
        print(f'{indent} seg j={j1}..{j2} slope={sl} denom={denom} '
              f'D*denom={D*denom} wild5={wild5(D*denom)} '
              f'residual facs={[(pdeg(f), m) for f, m in facs]}')
        if wild5(D * denom) >= 25:
            verdicts.append(f'ORBIT>=25 (seg {j1}..{j2})')
            continue
        for phi2, m2 in facs:
            delta2 = pdeg(phi2)
            if m2 == 1:
                verdicts.append(
                    f'orbit={wild5(D*denom)} (seg {j1}..{j2}, '
                    f'delta2={delta2}, separable)')
                continue
            # recurse on subcluster
            L2 = denom * delta2 * m2
            D2 = D * denom
            s_num = int(s * denom)
            C2 = denom * pts[j1][0] + s_num * j1
            P2 = denom * P - C2
            assert P2 > 0, f'precision exhausted P2={P2}'
            # scaled coefficients Hscaled[k] = H[k] tau2^{s_num k - C2}
            # H[k] is in tau_D ring: exponent e (tau_D units) becomes
            # e*denom in tau2 units.  Truncate k with min exponent >= P2
            # (contribution below precision) -- but keep all k where
            # exponent could be < P2.
            Hscaled = []
            for k in range(len(H)):
                shift = s_num * k - C2
                el2 = [(0, 0)] * D2
                for e, (a, b) in enumerate(H[k]):
                    if a == 0 and b == 0:
                        continue
                    e2 = e * denom + shift
                    if e2 < 0:
                        # borrow: a*tau2^{e2} = (a/5^q)*tau2^{e2+q D2}
                        q = (-e2 + D2 - 1) // D2
                        assert a % 5 ** q == 0 and b % 5 ** q == 0, \
                            (k, e, a, b, e2)
                        a //= 5 ** q
                        b //= 5 ** q
                        e2 += q * D2
                    # write e2 = q*D2 + r, tau2^{e2} = 5^q tau2^r
                    q, r = divmod(e2, D2)
                    aa, bb = el2[r]
                    el2[r] = (aa + a * 5 ** q, bb + b * 5 ** q)
                Hscaled.append(el2)
            # truncate degree: drop trailing k whose scaled valuation
            # is >= P2 for all larger k as well (shift grows with k,
            # H[k] integral => scaled val >= s_num*k - C2)
            Kmax = len(Hscaled) - 1
            while Kmax > L2 and s_num * Kmax - C2 >= P2:
                Kmax -= 1
            Hscaled = Hscaled[:Kmax + 1]
            # alpha2 and theta2
            theta2 = theta
            if delta2 == 1 and not theta:
                alpha2 = (-phi2[0][0] * pow(phi2[1][0], -1, 5)) % 5
            elif delta2 == 1 and theta:
                # phi2 over F_25 linear: root in F_25, lift a+b theta
                # phi2 = c1 y + c0, c_i in F_5[theta]
                # alpha2 = -c0/c1 in F_25; shift by that element:
                # implement via gp with alpha = a + b*s (integers mod 5
                # lifted).  Compute inverse in F_25 by brute force.
                c0, c1 = phi2[0], phi2[1]
                p0, p1 = theta
                def mul25(x, y):
                    return ((x[0]*y[0] - x[1]*y[1]*p0) % 5,
                            (x[0]*y[1] + x[1]*y[0]
                             - x[1]*y[1]*p1) % 5)
                inv = [u for u in [(i, j) for i in range(5)
                                   for j in range(5)]
                       if mul25(c1, u) == (1, 0)][0]
                alpha2 = mul25((-c0[0] % 5, -c0[1] % 5), inv)
                alpha2 = ('elem', alpha2)
            elif delta2 == 2 and not theta:
                assert phi2[2][0] == 1
                theta2 = (phi2[0][0], phi2[1][0])
                alpha2 = ('theta',)
            else:
                verdicts.append(
                    f'UNDECIDED delta2={delta2} theta={theta} '
                    f'(seg {j1}..{j2})')
                continue
            B2 = (P2 + D2 - 1) // D2 + 2
            modB = 5 ** B2
            Hscaled = [[(a % modB, b % modB) for a, b in el]
                       for el in Hscaled]
            Jmax = min(Kmax, L2 + EXTRA)
            print(f'{indent}  recurse subcluster L2={L2} D2={D2} '
                  f's_num={s_num} C2={C2} P2={P2} B2={B2} '
                  f'Kmax={Kmax} alpha2={alpha2} theta2={theta2}')
            if theta2:
                # gp_shift_theta alpha handling: int, ('theta',), or
                # ('elem',(a,b))
                G = gp_shift_theta2(Hscaled, D2, theta2, alpha2, B2,
                                    Jmax)
            else:
                G = gp_shift(Hscaled, D2, None, alpha2, B2, Jmax)
            verdicts += recurse(G, D2, theta2, L2, P2, depth + 1,
                                indent + '  ')
    return verdicts


def gp_shift_theta2(H, D, theta, alpha, B, Jmax):
    def elem_gp(el):
        terms = []
        for e, (a, b) in enumerate(el):
            if a == 0 and b == 0:
                continue
            terms.append(f'({a}+{b}*s)*t^{e}' if e else f'({a}+{b}*s)')
        body = '+'.join(terms) if terms else '0'
        return f'Mod(Mod({body}, t^{D}-5), 5^{B})'
    Hgp = '+'.join(f'{elem_gp(H[k])}*x^{k}' for k in range(len(H))
                   if any(a or b for a, b in H[k])) or '0'
    if alpha == ('theta',):
        alpha_gp = 'Mod(s, s^2+%d*s+%d)' % (theta[1], theta[0])
    elif isinstance(alpha, tuple) and alpha[0] == 'elem':
        a, b = alpha[1]
        alpha_gp = f'Mod({a}+{b}*s, s^2+%d*s+%d)' % (theta[1], theta[0])
    else:
        alpha_gp = str(alpha)
    script = f"""
H = {Hgp};
G = subst(H, x, {alpha_gp} + x);
for(j=0, {Jmax}, c = polcoeff(G, j); cc = lift(lift(c)); \
print(j, " ", vector({D}, e, polcoeff(cc, e-1, t))));
"""
    out = subprocess.run(['gp', '-q'], input=script, capture_output=True,
                         text=True, timeout=3600)
    if out.returncode != 0:
        raise RuntimeError(f'gp failed: {out.stderr[:2000]}')
    G = [None] * (Jmax + 1)
    for line in out.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        j_str, vec_str = line.split(None, 1)
        inner = vec_str.strip()[1:-1]
        entries = [e.strip() for e in inner.split(',')] if inner else []
        el = []
        for entry in entries:
            a = b = 0
            e = entry.replace('-', '+-').lstrip('+')
            for part in e.split('+'):
                if not part:
                    continue
                if part.endswith('*s'):
                    b = int(part[:-2])
                elif part == 's':
                    b = 1
                elif part == '-s':
                    b = -1
                else:
                    a = int(part)
            el.append((a, b))
        while len(el) < D:
            el.append((0, 0))
        G[int(j_str)] = el
    assert all(g is not None for g in G)
    return G


def main():
    polyfile, label = sys.argv[1], sys.argv[2]
    A = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    coeffs = parse_poly(open(polyfile).read())
    N = len(coeffs) - 1
    print(f'== {label} deg={N} A={A}')
    Aeff = A + OFFSET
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
            if not any(m >= 25 for _, m in facs0):
                continue
            F, facs, r, C = analyze_cluster(coeffs, emb, seg, None,
                                            None, s0, A)
            # analyze_cluster built F with Aeff=A+70 internally; rebuild
            # with larger Aeff by monkeypatching: it uses A+70, so call
            # with A' = A+OFFSET-70 to get Aeff = A+OFFSET.  But its
            # precision assertions use A' as bound; valuations < A
            # still exact.  (F already built above with smaller Aeff;
            # rebuild:)
            F, facs, r, C = analyze_cluster(coeffs, emb, seg, None,
                                            None, s0, A + OFFSET - 70)
            print(f' seg len={length} slope={slope} d={d} '
                  f'Rprime facs={[(pdeg(f), m) for f, m in facs]}')
            for phi, m in facs:
                if m < 25:
                    continue
                delta = pdeg(phi)
                Jmax = min(N, m + EXTRA)
                print(f' cluster delta={delta} m={m} size={d*delta*m}')
                if d == 1 and delta == 1:
                    alpha = (-phi[0][0] * pow(phi[1][0], -1, 5)) % 5
                    G = taylor_G(F, alpha, Jmax, Aeff, 'scalar')
                    H = [[(g, 0)] for g in G]
                    verdicts = recurse(H, 1, None, m, A, 1, '  ')
                elif d == 1 and delta == 2:
                    assert phi[2][0] == 1
                    theta = (phi[0][0], phi[1][0])
                    G = taylor_G(F, ('theta', theta[0], theta[1]),
                                 Jmax, Aeff, 'theta')
                    H = [[g] for g in G]
                    verdicts = recurse(H, 1, theta, m, A, 1, '  ')
                elif d == 3 and delta == 1:
                    alpha_y = (-phi[0][0]
                               * pow(phi[1][0], -1, 5)) % 5
                    alpha = [a for a in range(5)
                             if a ** 3 % 5 == alpha_y][0]
                    G = taylor_G(F, alpha, Jmax, Aeff, 'tau')
                    H = [[(g[0], 0), (g[1], 0), (g[2], 0)] for g in G]
                    verdicts = recurse(H, 3, None, m, 3 * A, 1, '  ')
                else:
                    print(f'  SKIP d={d} delta={delta}')
                    continue
                print(f' => cluster verdicts: {verdicts}')


if __name__ == '__main__':
    main()
