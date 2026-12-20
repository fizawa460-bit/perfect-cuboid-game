#!/usr/bin/env python3
"""Truncated tower: coeffs mod 7^18 (7-adic, no integerize scaling),
shift via C program. Gate against known segments m<=5, then m=6,7.
Usage: python3 tower_trunc.py <name> <max_m>"""
import sys, os, subprocess, time
sys.path.insert(0, '.')
sys.path.insert(0, '..')
import numpy as np
from tower import F49, segments_from_pts
from measure_w2 import parse_poly

MOD = 7**18
name = sys.argv[1]; max_m = int(sys.argv[2])
coeffs_q = parse_poly(open(f'poly7_{name}_w2.gp').read())
ndeg = len(coeffs_q) - 1

def rat_mod(fr):
    # Gaussian rational component mod 7^18; denominator may have 7 factor:
    # return (value_mod, valuation) with value = 7^val * unit, unit mod 7^(18-val)
    n, d = fr.numerator, fr.denominator
    if n == 0:
        return 0, 99
    v = 0
    while n % 7 == 0:
        n //= 7; v += 1
    while d % 7 == 0:
        d //= 7; v -= 1
    unit = (n % MOD) * pow(d % MOD, -1, MOD) % MOD
    return unit, v

# initial coeffs: scale by 7^{-vmin} so all valuations >=0, track scale
vals = []
for a, b in coeffs_q:
    ua, va = rat_mod(a); ub, vb = rat_mod(b)
    vals.append((ua, va, ub, vb))
vmin = min(min(va, vb) for ua, va, ub, vb in vals if va < 99 or vb < 99)
arr = np.zeros((ndeg + 1, 1, 2), dtype=np.int64)
for k, (ua, va, ub, vb) in enumerate(vals):
    if va < 99 and va - vmin < 18:
        arr[k, 0, 0] = ua * pow(7, va - vmin, MOD) % MOD
    if vb < 99 and vb - vmin < 18:
        arr[k, 0, 1] = ub * pow(7, vb - vmin, MOD) % MOD
print(name, 'degree', ndeg, 'initial scale vmin', vmin, flush=True)

def vp_mod(x):
    if x == 0:
        return 18
    v = 0
    while x % 7 == 0:
        x //= 7; v += 1
        if v >= 18:
            break
    return v

def pts_units(arr, N):
    pts, units = [], []
    for k in range(arr.shape[0]):
        best = None; bestr = None; bestv = None
        for r in range(N):
            re, im = int(arr[k, r, 0]), int(arr[k, r, 1])
            if re == 0 and im == 0:
                continue
            v = min(vp_mod(re), vp_mod(im))
            val = N * v + r
            if best is None or val < best:
                best, bestr, bestv = val, r, v
        pts.append((k, best))
        if best is None:
            units.append(None)
        else:
            re, im = int(arr[k, bestr, 0]), int(arr[k, bestr, 1])
            p = 7 ** bestv
            units.append((re // p) % 7 + 7 * ((im // p) % 7))
    return pts, units

m = 0
while True:
    N = 7 ** m
    t0 = time.time()
    pts, units = pts_units(arr, N)
    segs = segments_from_pts(pts, units, F49)
    desc = ' | '.join(f"L{s['L']} rho={s['rho']} fac={s['factor_degrees']}" for s in segs)
    print(f"{name} m={m}: {desc}  ({time.time()-t0:.1f}s)", flush=True)
    cand = [s for s in segs if s['L'] == 98]
    if not cand or m >= max_m:
        break
    s = cand[0]
    phi, mult = s['factors'][0]
    alpha = F49.neg_t[phi[0]]
    rho = s['rho']; d = rho.denominator; A = rho.numerator
    if d == 1:
        mp = m; beta = alpha
    elif d == 7:
        mp = m + 1; beta = F49.pow(alpha, 7)
    else:
        raise ValueError(d)
    a0 = (beta % 7, beta // 7)
    arr.tofile('tower_in.bin')
    t0 = time.time()
    subprocess.run(['./tower_shift', 'tower_in.bin', 'tower_out.bin',
                    str(ndeg), str(m), str(mp), str(A), str(a0[0]), str(a0[1])],
                   check=True)
    arr = np.fromfile('tower_out.bin', dtype=np.int64).reshape(ndeg + 1, 7 ** mp, 2)
    print(f"{name} shift to m={mp} ({time.time()-t0:.1f}s)", flush=True)
    m = mp
