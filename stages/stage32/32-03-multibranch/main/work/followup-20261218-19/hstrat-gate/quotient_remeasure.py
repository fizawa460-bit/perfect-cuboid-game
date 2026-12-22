#!/usr/bin/env python3
"""H_strat 弱まった目標(A)への当て直し: 既存多項式の Newton 多角形による
慣性軌道の上限測定 (2026-12-18).

判定基準 (事前に固定):
- H04 (慣性軌道 > 商の半分なら推移的): 商 Q について、ある素数 l で
  慣性軌道 > |Q|/2 が示せれば再判定必要。全ての l in {2,3,5,p} で
  慣性軌道 <= |Q|/2 が示せれば、そのブロックでは死亡維持。
  Newton 多角形の線分の長さ L は慣性軌道の上限 (慣性軌道は付値類に含まれる)。
  ただし座標多項式の根がブロックの点と 1 対 1 の場合に限る。
- A02 (軌道 >= max e で良い脚総数を上回る): ブロック/商の良い脚の上限
  good_Q に対して max e_Q > good_Q なら数字の上では足りる (再判定必要)、
  max e_Q <= good_Q が示せれば死亡維持。e の下限は記録 (S39 等) から取る。
- 商の多項式がリポに無いブロック (p=5 の Q16/Q21, p=7 112233 の Q28) は
  層の e から商の e が決まらない (e_Q は e_層の約数になりうる) ので
  「測れない」として分ける。

材料: main adba34e0e の route-E 配下の多項式を git show で読む (読み取りのみ)。
再現: python3 quotient_remeasure.py
"""
import subprocess
from fractions import Fraction
import sympy as sp

REPO = '/home/hatch/workspace/stage32-work'
R = 'stages/stage32/32-03-multibranch/MB104/route-E/'
x, y = sp.symbols('x y')


def get(path):
    return subprocess.check_output(
        ['git', '-C', REPO, 'show', 'origin/main:' + R + path], text=True)


def parse(s):
    expr = sp.sympify(s.strip().replace('^', '**'), locals={'x': x, 'I': sp.I})
    return sp.Poly(expr, x)


def vp_rational(q, ell):
    """v_ell of a rational number (Fraction), None for 0."""
    if q == 0:
        return None
    q = Fraction(q)
    v = 0
    n, d = abs(q.numerator), q.denominator
    while n % ell == 0:
        n //= ell; v += 1
    while d % ell == 0:
        d //= ell; v -= 1
    return v


def vp_gaussian(a, ell):
    """Valuation at a prime above ell in Q(i), normalized v(ell)=e.
    ell=2: pi=1+i, v_pi(a)=v2(Na). ell=5: pi=2+i (one of the two primes).
    ell=3,7 (inert): v(a)=v_ell(Na)/2.
    a: sympy expression a+b*I with rational a,b. Returns Fraction or None."""
    a = sp.expand(a)
    re = Fraction(a.coeff(sp.I, 0)) if a.coeff(sp.I, 0) is not None else Fraction(0)
    # safer: use as_real_imag
    re_s, im_s = sp.expand_complex(a).as_real_imag()
    re, im = Fraction(re_s), Fraction(im_s)
    if re == 0 and im == 0:
        return None
    norm = re * re + im * im
    if ell == 2:
        return Fraction(vp_rational(norm, 2))
    if ell in (3, 7):
        return Fraction(vp_rational(norm, ell), 2)
    if ell == 5:
        # v_{2+i}: divide by (2+i) while possible in Z[i] localized.
        # Work with (re,im) rationals; clear denominators prime to 5 first is
        # unnecessary: count using norm and the (2-i)-valuation symmetry:
        # v_{2+i}(a) + v_{2-i}(a) = v5(Na). Compute v_{2+i} directly:
        # a divisible by 2+i in Q(i) localized at (2+i) iff
        # (2*re+im) has 5-adic valuation > v5 of denominator part...
        # Use integer arithmetic: write a = (u+vi)/d, u,v,d integers, gcd=1.
        from math import gcd
        d = re.denominator * im.denominator // gcd(re.denominator, im.denominator)
        u, v = int(re * d), int(im * d)
        g = gcd(gcd(abs(u), abs(v)), d)
        u, v, d = u // g, v // g, d // g
        # valuation = v_{2+i}(u+vi) - v_{2+i}(d); d rational integer:
        # v_{2+i}(d) = v5(d) (since 5=(2+i)(2-i), v_{2+i}(5)=1)
        vd = vp_rational(Fraction(d), 5)
        # count divisions of u+vi by 2+i in Z[i]
        k = 0
        while True:
            # (u+vi)/(2+i) = ((2u+v) + (2v-u)i)/5
            if (2 * u + v) % 5 == 0 and (2 * v - u) % 5 == 0:
                u, v = (2 * u + v) // 5, (2 * v - u) // 5
                k += 1
            else:
                break
        return Fraction(k - vd)
    raise ValueError(ell)


def newton_segments(poly, ell, gaussian=False):
    """Newton polygon segments: list of (length, slope) for roots sorted by
    valuation. Points (i, v(a_i)) for poly = sum a_i x^i, lower hull."""
    deg = poly.degree()
    pts = []
    for i in range(deg + 1):
        c = poly.nth(i)
        if c == 0:
            continue
        v = vp_gaussian(c, ell) if gaussian else Fraction(vp_rational(Fraction(c), ell))
        pts.append((i, v))
    # lower convex hull from leftmost to rightmost
    hull = []
    for p in pts:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            # p below line hull[-2]->hull[-1] extended? cross product test:
            # keep hull convex (slopes increasing)
            if (y2 - y1) * (p[0] - x2) >= (p[1] - y2) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(p)
    segs = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        length = x2 - x1
        slope = Fraction(y2 - y1, length)  # root valuation = -slope
        segs.append((length, slope))
    return segs


def show(label, poly, ells, gaussian=False):
    print(f'== {label} deg={poly.degree()}')
    for ell in ells:
        segs = newton_segments(poly, ell, gaussian)
        print(f'  ell={ell}: segments (len, slope) = {segs}  maxlen={max(l for l,_ in segs)}')


def main():
    # p=5, 0211: factors 8 + 32 (n0 roots = legs 40)
    p = parse(get('e48/polys/poly_5_0211.gp'))
    fl = sp.factor_list(p.as_expr())[1]
    for f, e in sorted(fl, key=lambda t: sp.Poly(t[0], x).degree()):
        show(f'p5 0211 factor', sp.Poly(f, x), [2, 3, 5])

    # p=5, 1111: even poly, y=x^2 factors 4+16+42 (x-factors 8, 16+16, 84)
    p = parse(get('e48/polys/poly_5_1111.gp'))
    py = sp.Poly(sum(p.nth(2 * k) * y ** k for k in range(63)), y)
    fl = sp.factor_list(py.as_expr())[1]
    for f, e in sorted(fl, key=lambda t: sp.Poly(t[0], y).degree()):
        fy = sp.Poly(f, y)
        # x-factor(s): substitute y=x^2 (degree doubles; 16_y splits as 16+16 in x
        # but Newton segments in y still bound valuation classes of y=n0^2)
        show(f'p5 1111 y-factor (y=n0^2)', fy, [2, 3, 5])

    # p=7 orbit 48 polynomial (polredbest, from e50/orb48/red.log line 3)
    log = get('e50/orb48/red.log').splitlines()
    p48 = parse(log[2])
    show('p7 022233 orbit48 (Q=48, Sigma trivial on stratum)', p48, [2, 3, 5, 7])

    # p=7 168 strata, quotient = stratum (Sigma_Q trivial), Gaussian coeffs
    for name in ['012333', '021333', '031233']:
        p = parse(get(f'e48/deg7/polys/poly7_{name}_w2.gp'))
        show(f'p7 {name} 168 (Q=168)', p, [2, 3, 5, 7], gaussian=True)
    p = parse(get('e48/deg7/polys/poly7_121233_w2_g168.gp'))
    show('p7 121233 stratum168 (Q=168)', p, [2, 3, 5, 7], gaussian=True)


if __name__ == '__main__':
    main()
