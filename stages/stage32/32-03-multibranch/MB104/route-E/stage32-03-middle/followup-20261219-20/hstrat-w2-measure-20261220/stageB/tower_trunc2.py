#!/usr/bin/env python3
"""Floating 7-adic truncated tower: entry = 7^v * unit (unit mod 7^18).
Shift via C program tower_shift2. Gate m<=5, then m=6,7.
Usage: python3 tower_trunc2.py <name> <max_m>"""
import sys, subprocess, time
sys.path.insert(0, '.')
sys.path.insert(0, '..')
import numpy as np
from tower import F49, segments_from_pts
from measure_w2 import parse_poly

MOD = 7**18
VINF = 1000000000
DT = np.dtype([('v', '<i4'), ('pad', '<i4'), ('re', '<i8'), ('im', '<i8')])
name = sys.argv[1]; max_m = int(sys.argv[2])
coeffs_q = parse_poly(open(f'poly7_{name}_w2.gp').read())
ndeg = len(coeffs_q) - 1

def rat_mod(fr):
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

arr = np.zeros((ndeg + 1, 1), dtype=DT)
for k, (a, b) in enumerate(coeffs_q):
    ua, va = rat_mod(a); ub, vb = rat_mod(b)
    v = min(va, vb)
    if v >= 99:
        arr[k, 0] = (VINF, 0, 0, 0)
    else:
        re = ua * pow(7, va - v, MOD) % MOD if va - v < 18 else 0
        im = ub * pow(7, vb - v, MOD) % MOD if vb - v < 18 else 0
        arr[k, 0] = (v, 0, re, im)
print(name, 'degree', ndeg, flush=True)

def pts_units(arr, N):
    pts, units = [], []
    vs = arr['v'].astype(np.int64)
    for k in range(arr.shape[0]):
        vals = N * vs[k] + np.arange(N)
        r = int(np.argmin(vals))
        if vs[k, r] >= VINF:
            pts.append((k, None)); units.append(None)
        else:
            pts.append((k, int(vals[r])))
            units.append(int(arr[k, r]['re']) % 7 + 7 * (int(arr[k, r]['im']) % 7))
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
    subprocess.run(['./tower_shift2', 'tower_in.bin', 'tower_out.bin',
                    str(ndeg), str(m), str(mp), str(A), str(a0[0]), str(a0[1])],
                   check=True)
    arr = np.fromfile('tower_out.bin', dtype=DT).reshape(ndeg + 1, 7 ** mp)
    print(f"{name} shift to m={mp} ({time.time()-t0:.1f}s)", flush=True)
    m = mp
