#!/usr/bin/env python3
"""K08 merged-ratio gate (saved 2026-12-21).

The original 75-example check behind k08-generalp-20261221.md left no
script in the record, so this is a fresh, reproducible sample of the
same claim, not the identical 75 cases: for r=5,6 types with
s=a1+ar<=p-2, the two smallest-exponent points placed at 0 and t
(t->0 merging), the other finite points F_p-rational, and
det_merged^p(0)!=0, one has

    lead(det^p) / det_merged^p(0) = (-1)^ar * C(s, a1) / u(0)  (mod p),

where lead is the coefficient of t^(p-1-s) and
u(x)=prod_{other finite points}(x-x_i)^(a_i).  This is the F_p-rational
reduction of c=(-1)^ar C(s,a1) u(0)^(p-2)/u1(0)^(p-1).
Cases with det_merged^p(0)=0 are skipped (the ratio is undefined
there) and counted in the output; every counted case is asserted,
including vanishing of det^p below t^(p-1-s).

Sampling: seed 4, 15 counted cases for each p in {7,11,13,17,19},
75 total.  Expected output ends 'merged ratio gate ok 75 / 75'.
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from k08_series import const_pt, detp, t_pt

random.seed(4)
ok = 0
for p in [7, 11, 13, 17, 19]:
    cnt = 0
    skipped_merged0 = 0
    trials = 0
    while cnt < 15:
        trials += 1
        assert trials <= 10000, (p, cnt)
        r = random.choice([5, 6])
        while True:
            cuts = sorted(random.sample(range(1, 2 * p - 2), r - 1))
            parts = [cuts[0]] + [cuts[i + 1] - cuts[i] for i in range(r - 2)] + [2 * p - 2 - cuts[-1]]
            if max(parts) <= p - 1:
                break
        a_fin = parts[1:]  # finite exponents; a_fin[0] at 0, a_fin[-1] at t
        if a_fin[0] + a_fin[-1] > p - 2:
            continue
        others = random.sample(range(2, p), r - 4)
        pts = [const_pt(0), const_pt(1)] + [const_pt(x) for x in others] + [t_pt]
        d, _M = detp(p, a_fin, pts)
        a_merged = [a_fin[0] + a_fin[-1]] + a_fin[1:-1]
        dm, _Mm = detp(p, a_merged, [const_pt(0), const_pt(1)] + [const_pt(x) for x in others])
        dmv = int(dm[0]) % p
        if dmv == 0:
            skipped_merged0 += 1
            continue
        v = p - 1 - (a_fin[0] + a_fin[-1])
        assert not d[:v].any(), (p, a_fin, others, d[:v + 2])
        lead = int(d[v]) % p
        u0 = 1
        for x, a in zip([1] + others, a_fin[1:-1]):
            u0 = u0 * pow((-x) % p, a, p) % p
        pred = ((-1) ** a_fin[-1]) * math.comb(a_fin[0] + a_fin[-1], a_fin[0]) * pow(u0, -1, p) % p
        ratio = lead * pow(dmv, -1, p) % p
        assert ratio == pred, (p, a_fin, others, lead, dmv, ratio, pred)
        cnt += 1
        ok += 1
    print(f"p={p} ok {cnt} / 15 (skipped det_merged=0: {skipped_merged0}, trials {trials})")
print("merged ratio gate ok", ok, "/ 75")
