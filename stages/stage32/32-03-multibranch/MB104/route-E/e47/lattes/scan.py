"""scan (a, a+1) on the Lattes line: max number of chi'' points of p1 matched to chi'' points of p2,
over all lattices L1 (index a, up to i), L2 (index a+1), all 32 label-admissible identifications.
Keys: relative grid h in two charts (around 0/inf and around 1); S2 inserted with neighbours (eps),
so the count is an UPPER bound of the true match count (sound for exclusion). Hits >= THR are re-checked
by direct high-precision distance (true count)."""
import sys, pickle, time
import mpmath as mp
from lattes_lib import *

H = mp.mpf('1e-12'); EPS = mp.mpf('1e-20')

def keys_point(w, neighbours):
    out = []
    for c in (0, 1):
        d = w - c
        r = abs(d)
        coords = [mp.log(r), d.real / r, d.imag / r]
        if not neighbours:
            out.append([(c,) + tuple(int(mp.floor(x / H)) for x in coords)])
        else:
            opts = [sorted(set([int(mp.floor((x - EPS) / H)), int(mp.floor((x + EPS) / H))])) for x in coords]
            out.append([(c, i, j, k) for i in opts[0] for j in opts[1] for k in opts[2]])
    return out

def leg_data(L, role):
    lg = Leg(L)
    if not lg.valid: return None
    data = []
    cf = lg.configs()
    if role == 2: cf = cf[::2]   # fix A/B order on curve 2 (A,B) = first ordering
    with mp.workdps(lg.dps):
        for (Ai, Bi, Ci, ui) in cf:
            f = mobius_to_0inf1(lg.tors[Ai][0], lg.tors[Bi][0], lg.tors[Ci][0])
            W = [f(w) for w in lg.S]
            uval = f(lg.tors[ui][0])
            k0 = set(); k1 = set(); dup = False
            for w in W:
                kk = keys_point(w, role == 2)
                if role == 1:
                    if kk[0][0] in k0 or kk[1][0] in k1: dup = True
                    k0.add(kk[0][0]); k1.add(kk[1][0])
                else:
                    k0.update(kk[0]); k1.update(kk[1])
            data.append(dict(cfg=(Ai, Bi, Ci, ui), W=W, u=uval, k0=k0, k1=k1, dup=dup,
                             lab=(lg.tors[Ai][1], lg.tors[Ci][1])))
    return dict(L=L, leg=lg, cf=data)

def true_count(W1, W2, tol):
    c = 0
    for w in W1:
        if min(abs(w - v) / (1 + abs(w)) for v in W2) < tol: c += 1
    return c

def scan(a, THR=2, out=None):
    t0 = time.time()
    L1s = sorted(set(canon_unit(L) for L in hnf_lattices(a)))
    L2s = hnf_lattices(a + 1)
    D1 = [d for d in (leg_data(L, 1) for L in L1s) if d]
    D2 = [d for d in (leg_data(L, 2) for L in L2s) if d]
    best = 0; hist = {}; hits = []; npairs = 0; dups = 0
    for d1 in D1:
        for d2 in D2:
            npairs += 1
            for c1 in d1['cf']:
                if c1['dup']: dups += 1
                for c2 in d2['cf']:
                    ub = min(len(c1['k0'] & c2['k0']), len(c1['k1'] & c2['k1']))
                    if c1['dup']: ub = 2 * a  # be conservative
                    hist[ub] = hist.get(ub, 0) + 1
                    if ub >= THR:
                        with mp.workdps(max(d1['leg'].dps, d2['leg'].dps)):
                            tc = true_count(c1['W'], c2['W'], mp.mpf(10) ** (-(min(d1['leg'].dps, d2['leg'].dps) - 15)))
                        hits.append((ub, tc, d1['L'], c1['cfg'], d2['L'], c2['cfg']))
                    best = max(best, ub)
    res = dict(a=a, nL1=len(D1), nL2=len(D2), pairs=npairs, hist=hist, hits=hits, best_ub=best,
               dups=dups, time=time.time() - t0)
    return res

if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    allres = {}
    for a in range(lo, hi + 1):
        r = scan(a)
        allres[a] = r
        tmax = max([h[1] for h in r['hits']], default=0)
        print(f"a={a} legs1={r['nL1']} legs2={r['nL2']} configs={sum(r['hist'].values())} "
              f"ub_hist={dict(sorted(r['hist'].items()))} true_max={tmax} need={2*a} dups={r['dups']} t={r['time']:.1f}s", flush=True)
        for h in r['hits'][:5]:
            print("   hit", h, flush=True)
    pickle.dump(allres, open(f'scan_{lo}_{hi}.pkl', 'wb'))
