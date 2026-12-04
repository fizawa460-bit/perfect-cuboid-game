"""E40: for pairs whose coincidences survive along a bigger sub-family than a dimension count predicts (kernel.py),
find a point delta* on the survival locus at finite distance (~0.03) and test whether it is a symmetric base
configuration (delta* in Z_pi for some pi in Aut(B)).

usage: python3 locus.py ALLPKL NEARPKL JACPKL OUT.pkl [max_pairs] [seed]
"""
import sys, os, pickle, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import mpmath as mp
mp.mp.dps = 40
sys.argv_saved = list(sys.argv)
ALL, NEAR, JAC, OUT = sys.argv[1:5]
MAXP = int(sys.argv[5]) if len(sys.argv) > 5 else 200
SEED = int(sys.argv[6]) if len(sys.argv) > 6 else 1
# reuse the cover set-up of pair_jac.py without running its main loop
sys.argv = ['pair_jac.py', ALL, NEAR, '/dev/null', '1', '1', '40']
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pair_jac.py')).read().split('res = []')[0]
exec(src)
OUT = sys.argv_saved[4]
from symdirs import SYMS, perms

PIS = [pi for pi in perms() if pi != tuple(range(6))]


def hom(z):
    return (mp.mpc(1), mp.mpc(0)) if z is None else (mp.mpc(z), mp.mpc(1))


def cond_mp(pi, d):
    b = [hom(z) for z in base(d)]
    def frame(p):
        Mt = mp.matrix([[p[0][0], p[1][0]], [p[0][1], p[1][1]]])
        lm = mp.lu_solve(Mt, mp.matrix([p[2][0], p[2][1]]))
        return mp.matrix([[Mt[0, 0] * lm[0], Mt[0, 1] * lm[1]], [Mt[1, 0] * lm[0], Mt[1, 1] * lm[1]]])
    T = frame([b[pi[0]], b[pi[1]], b[pi[2]]]) * mp.inverse(frame([b[0], b[1], b[2]]))
    out = mp.mpf(0)
    for k in (3, 4, 5):
        w0 = T[0, 0] * b[k][0] + T[0, 1] * b[k][1]; w1 = T[1, 0] * b[k][0] + T[1, 1] * b[k][1]
        v = b[pi[k]]
        out = max(out, abs(w0 * v[1] - w1 * v[0]) / (mp.sqrt(abs(w0) ** 2 + abs(w1) ** 2) * mp.sqrt(abs(v[0]) ** 2 + abs(v[1]) ** 2)))
    return out


def resid_at(c1, c2, I, Jx, d):
    X = [z for _, z in c1.follow(d, steps=4)[3]]; Y = [z for _, z in c2.follow(d, steps=4)[3]]
    return resid([X[i] for i in I], [Y[i] for i in Jx])


def jac_at(c1, c2, I, Jx, d, h=mp.mpf(10) ** -12):
    cols = []
    for l in range(3):
        dp = list(d); dm = list(d); dp[l] += h; dm[l] -= h
        rp = resid_at(c1, c2, I, Jx, dp); rm = resid_at(c1, c2, I, Jx, dm)
        cols.append([(a - b) / (2 * h) for a, b in zip(rp, rm)])
    return mp.matrix([[cols[l][k] for l in range(3)] for k in range(len(cols[0]))])


rows = [r for r in pickle.load(open(JAC, 'rb')) if 'err' not in r]
cand = []
for r in rows:
    m = r['j'] + r['h']
    (f1, S1), (f2, S2) = r['fam']; f = min(f1, f2)
    rank = int((r['sv'] > 1e-8 * max(1, r['sv'].max() if r['sv'].size else 1)).sum())
    if min(m - f, 3) - rank > 0 and r['mind'] >= 1e-2:
        cand.append(r)
random.Random(SEED).shuffle(cand)
grp = {}
for r in cand:          # stratified: at most MAXP pairs per (j, h, f, rank)
    (f1, S1), (f2, S2) = r['fam']
    rank = int((r['sv'] > 1e-8 * max(1, r['sv'].max())).sum())
    grp.setdefault((r['j'], r['h'], min(f1, f2), rank), []).append(r)
cand = [r for g in sorted(grp) for r in grp[g][:MAXP]]
if os.environ.get('PAIRS'):          # explicit pair indices override the stratified sample
    want = [int(x) for x in os.environ['PAIRS'].split(',')]
    byE = {r['e']: r for r in rows}
    cand = [byE[e] for e in want]
print('groups', {g: len(v) for g, v in grp.items()}, 'taken', len(cand), flush=True)
out = []
for cnt, r in enumerate(cand):
    fi, qi, M, om, j, h, ii, jj = near[r['e']]
    c1, c2 = get(0, fi), get(1, qi)
    lab = [0, 0, 1, 1, 2, 2]
    same = [lab[c1.cone[a][0]] == lab[c2.cone[b][0]] for a, b in zip(ii, jj)]
    order = [k for k in range(len(ii)) if same[k]] + [k for k in range(len(ii)) if not same[k]]
    I = [ii[k] for k in order]; Jx = [jj[k] for k in order]
    u, s, vh = np.linalg.svd(r['J'])
    rank = int((s > 1e-8 * max(1, s.max())).sum())
    K = vh[rank:].conj()
    res = []
    for v in K[:2]:
        d = [mp.mpc(complex(x)) * mp.mpf('0.03') / mp.mpf(float(np.linalg.norm(v))) for x in v]
        okn = False
        try:
            for it in range(12):
                R = resid_at(c1, c2, I, Jx, d)
                nr = max(abs(x) for x in R)
                if nr < mp.mpf(10) ** -30:
                    okn = True; break
                Jm = jac_at(c1, c2, I, Jx, d)
                # min-norm least-squares step
                JH = Jm.H
                AA = JH * Jm + mp.eye(3) * mp.mpf(10) ** -60
                step = mp.lu_solve(AA, JH * mp.matrix(R))
                d = [d[l] - step[l] for l in range(3)]
        except Exception as ex:
            res.append(dict(err=repr(ex))); continue
        dist = max(abs(x) for x in d)
        syms = sorted([(float(cond_mp(pi, d)), pi) for pi in PIS])[:2]
        res.append(dict(conv=okn, resid=float(nr), dist=float(dist), best_sym=syms))
    out.append(dict(e=r['e'], j=r['j'], h=r['h'], rank=rank, res=res))
    print(cnt, r['j'], r['h'], rank, [(x.get('conv'), '%.1e' % x.get('resid', -1), '%.3f' % x.get('dist', -1),
                                       '%.1e' % x['best_sym'][0][0] if 'best_sym' in x else x.get('err')) for x in res], flush=True)
    pickle.dump(out, open(OUT, 'wb'))
print('done', len(out))
