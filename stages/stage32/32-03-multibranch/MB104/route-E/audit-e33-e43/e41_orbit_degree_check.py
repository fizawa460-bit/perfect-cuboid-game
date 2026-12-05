"""Audit 2026-12-05: independent check of E41/E35 degree-4 Galois orbit sizes from the stored invariants K (420 digits).
For each cover, find the smallest d <= DMAX with an integer relation  sum_{k<=d} (a_k + i b_k) K^k = 0  (Gaussian-integer
coefficients) by PSLQ on the real vector built from Re/Im parts (no use of E35's product polynomials / factoring).
d = Q(i)-degree of K = Galois orbit size (K separates covers, E35 sec.1).  Compare with the stored orbit.
usage: python3 -I e41_orbit_degree_check.py DATA_DIR DMAX [LOG10_MAXCOEFF=40] [ONLY_STORED_ORBIT]"""
import sys, pickle, glob, collections
import mpmath as mp
D, DMAX = sys.argv[1], int(sys.argv[2])
MAXC = 10 ** (int(sys.argv[3]) if len(sys.argv) > 3 else 40)
ONLY = int(sys.argv[4]) if len(sys.argv) > 4 else None
mp.mp.dps = 420
K = {}
for f in sorted(glob.glob(D + '/K4_all_s*.pkl')): K.update(pickle.load(open(f, 'rb')))
orb = pickle.load(open(D + '/orb4_full.pkl', 'rb'))
s = mp.sqrt(2)
def mindeg(z):
    for d in range(1, DMAX + 1):
        pw = [z ** k for k in range(d + 1)]
        vec = [p.real + s * p.imag for p in pw] + [-p.imag + s * p.real for p in pw]
        rel = mp.pslq(vec, maxcoeff=MAXC, maxsteps=10 ** 5)
        if rel and max(abs(r) for r in rel) < MAXC:
            ak, bk = rel[:d + 1], rel[d + 1:]
            res = sum((a + 1j * 0) * 0 for a in ak)
            tot = sum(mp.mpc(a, b) * p for a, b, p in zip(ak, bk, pw))
            if abs(tot) < mp.mpf(10) ** -300 and (ak[d] != 0 or bk[d] != 0):
                return d
    return None
res = collections.Counter(); bad = []
for i, (t, re, im, r) in sorted(K.items()):
    if re is None: continue
    o = orb.get(i)
    if ONLY is not None and o != ONLY: continue
    z = mp.mpc(mp.mpf(re), mp.mpf(im)); d = mindeg(z)
    res[(o, d)] += 1
    if d is not None and o is not None and d != o: bad.append((i, o, d))
print('(stored orbit, my degree) counts:', dict(sorted(res.items(), key=str)))
print('disagreements where I found a relation:', bad)
