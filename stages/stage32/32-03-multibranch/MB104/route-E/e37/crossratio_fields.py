"""E37 W02-M01: are the cross ratios of matched 4-tuples (near-candidates) in a small field over Q(i)?
For sampled near pairs: refine both covers to DPS digits, take matched cone points, and find the degree over Q(i)
of the cross ratio lambda of matched 4-subsets (PSLQ, Gaussian coefficients, residual check). Baseline: random
4-subsets of cone points of the same covers (not matched).
usage: python3 -I crossratio_fields.py all_n.pkl near.pkl NSAMPLE DPS MAXDEG seed [orbits.pkl]"""
import sys, pickle, random, itertools, collections, mpmath as mp
here = __file__.rsplit('/', 1)[0]
allf, nearf, NS, DPS, MAXDEG, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
ORB = pickle.load(open(sys.argv[7], 'rb')) if len(sys.argv) > 7 else None
sys.argv = ['x', allf, str(DPS), str(MAXDEG)]
exec(open(here + '/../e32/s3_fielddeg.py').read().split('for ix in idxs:')[0])
bir = pickle.load(open(nearf, 'rb')); random.seed(seed); S = random.sample(range(len(bir)), min(NS, len(bir)))
w_ = lambda u, v: u[0] * v[1] - u[1] * v[0]
def lam(a, b, c, d): return (w_(a, c) * w_(b, d)) / (w_(a, d) * w_(b, c))
def gdeg(x):
    s2 = mp.sqrt(2); pw = [mp.mpc(1)]
    for _ in range(MAXDEG): pw.append(pw[-1] * x)
    for d in range(1, MAXDEG + 1):
        v = [pw[k].real + s2 * pw[k].imag for k in range(d + 1)] + [-pw[k].imag + s2 * pw[k].real for k in range(d + 1)]
        rel = mp.pslq(v, maxcoeff=10 ** (DPS // (2 * d + 3)), maxsteps=10 ** 5)
        if rel:
            c = [mp.mpc(rel[k], rel[d + 1 + k]) for k in range(d + 1)]
            if abs(sum(c[k] * pw[k] for k in range(d + 1))) < mp.mpf(10) ** (-(DPS * 2) // 3) * max(1, abs(x)) ** d: return d
    return '>%d' % MAXDEG
cache = {}
def get(key, cov):
    if key not in cache:
        P, Q, res, it = refine(cov[0], cov[1], cov[2]); cache[key] = (cones(P, Q, cov[2]), res)
    return cache[key]
stat = collections.Counter(); rows = []
def orb(fi, qi):
    if ORB is None: return None
    return ORB.get(qi)   # table side only (query reps use another normalization)
def real(x): return 'real' if abs(x.imag) < mp.mpf(10) ** (-DPS // 2) * (1 + abs(x)) else 'nonreal'
for s in S:
    fi, qi, M, om, j, h, ii, jj = bir[s]
    try:
        c1, r1 = get(('r', fi), D['reps'][fi]); c2, r2 = get(('a', qi), D['all'][qi])
    except AssertionError:
        stat['skip(inf double pt)'] += 1; continue
    m = list(zip(ii.tolist(), jj.tolist()))
    quads = list(itertools.combinations(range(len(m)), 4)); random.shuffle(quads)
    for qd in quads[:2]:
        A = [c1[m[k][0]] for k in qd]; Bq = [c2[m[k][1]] for k in qd]
        l1, l2 = lam(*A), lam(*Bq)
        ok = abs(l1 - l2) < mp.mpf(10) ** (-DPS // 2) * (1 + abs(l1))
        d = gdeg(l1); stat[('matched', j, d, real(l1), 'orbits', orb(fi, qi), 'consistent' if ok else 'MISMATCH')] += 1
    for _ in range(2):
        qd = random.sample(range(len(c1)), 4); l0 = lam(*[c1[k] for k in qd]); d = gdeg(l0); stat[('random of p1', d, real(l0))] += 1
    rows.append((s, fi, qi, j, float(r1), float(r2)))
print('pairs sampled', len(S), 'covers refined', len(cache))
for k in sorted(stat, key=str): print(' ', k, stat[k])
