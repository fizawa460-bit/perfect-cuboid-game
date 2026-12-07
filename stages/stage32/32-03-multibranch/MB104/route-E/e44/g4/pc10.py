import os, sys; os.environ['NW']='10'
sys.path.insert(0,'/tmp/g4m'); sys.path.insert(0,'/tmp/g2m')
from match3f import prep, run
from ckload import load_ckpt
from match_g2 import image, D4, mob3, app
import numpy as np
A = load_ckpt('/tmp/g4m/pc_snap.pkl', 10)[:300]
rng = np.random.default_rng(0); B = []
for c in A:
    p, q, cc, ys = image(c, D4[rng.integers(8)])
    # source Mobius mu: t -> (a t + b)/(c t + d); new cover p(mu(t)) has crit points mu^{-1}(cc)
    a_, b_, c_, d_ = 1.0, 0.2+0.1j, -0.15j, 1.0
    n = 10
    def compose(P):
        # P(mu(t)) * (c t + d)^n as ascending coeffs
        out = np.zeros(n+1, complex)
        num = np.array([b_, a_]); den = np.array([d_, c_])
        for k in range(n+1):
            term = np.array([1+0j])
            for _ in range(k): term = np.polynomial.polynomial.polymul(term, num)
            for _ in range(n-k): term = np.polynomial.polynomial.polymul(term, den)
            out[:len(term)] += P[k]*term
        return out
    inv = lambda w: (d_*w - b_)/(-c_*w + a_)
    B.append((compose(p), compose(q), np.array([inv(w) for w in cc]), ys))
PA = prep(A, 10); PB = prep(B, 10)
r = run(PA, PB, 10, 12)
print('usable', PA[3].sum(), PB[3].sum(), 'hits', len(r), 'found covers', len(set(x[1] for x in r)), 'worst best-res', max(min(x[0] for x in r if x[1]==a) for a in set(x[1] for x in r)) if r else None)
