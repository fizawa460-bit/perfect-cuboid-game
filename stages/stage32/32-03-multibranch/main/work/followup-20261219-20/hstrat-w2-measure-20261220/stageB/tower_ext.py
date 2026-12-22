#!/usr/bin/env python3
"""Extend ell=7 tower levels beyond m=3 for 012333/021333 (stage B aid).
Usage: python3 tower_ext.py <name> <max_m>   (poly7_<name>_w2.gp in cwd,
tower.py/ff.py/measure_w2.py parse helpers in cwd or parent)."""
import sys, time
sys.path.insert(0, '.')
sys.path.insert(0, '..')
from tower import TowerPoly, F49, integerize
from measure_w2 import parse_poly

name = sys.argv[1]; max_m = int(sys.argv[2])
text = open(f'poly7_{name}_w2.gp').read()
coeffs_q = parse_poly(text)
coeffs, D = integerize(coeffs_q)
print(name, 'degree', len(coeffs_q) - 1, flush=True)
tp = TowerPoly.from_ordinary(coeffs)
while True:
    t0 = time.time()
    segs = tp.segments()
    desc = ' | '.join(f"L{s['L']} rho={s['rho']} fac={s['factor_degrees']}"
                      for s in segs)
    print(f"{name} m={tp.m}: {desc}  ({time.time()-t0:.1f}s)", flush=True)
    cand = [s for s in segs if s['L'] == 98]
    if not cand or tp.m >= max_m:
        break
    s = cand[0]
    phi, mult = s['factors'][0]
    alpha = F49.neg_t[phi[0]]
    t0 = time.time()
    tp = tp.shift(s, alpha)
    print(f"{name} shift to m={tp.m} ({time.time()-t0:.1f}s)", flush=True)
