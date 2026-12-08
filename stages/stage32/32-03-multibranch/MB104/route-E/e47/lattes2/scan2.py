"""Step 3: scan of all both-Euclidean combinations (P1,P2) surviving classify.py, a in [lo,hi].
For each pair of legs with the right label sums, maximise the number of matched odd points
(same label) over Mobius identifications: 2 anchors (always-matched branch points of leg 1, or chi' branch
points with both choices of u) -> all label-compatible ordered targets in leg 2 -> the last parameter
(scaling) by clustering log-ratios (two shifted grids, h=1e-9). Clusters >= 2 are re-counted in full precision."""
import sys, time, itertools, pickle, collections
import numpy as np, mpmath as mp
from mixlib import *
from classify import classify, typ
H = 1e-9

def leg_tables(lg):
    with mp.workdps(lg.dps):
        vals = [v for v, _, _ in lg.pts]; N = len(vals)
        Lg = np.zeros((N, N), complex)
        for i in range(N):
            for j in range(N):
                if i == j or vals[i] == INF or vals[j] == INF: continue
                Lg[i, j] = complex(mp.log(vals[i] - vals[j]))
    lab = np.array([LAB[k] for _, k, _ in lg.pts]); br = np.array([b for _, _, b in lg.pts])
    return dict(lg=lg, Lg=Lg, lab=lab, br=br, N=N)

def keys(D, off):
    re = np.floor(D.real/H + off).astype(np.int64)
    im = np.floor(((D.imag + off*np.pi) % (2*np.pi))/H).astype(np.int64)
    return re*np.int64(10**10) + im

def best_scale(t1, t2, A1, B1, A2, B2):
    m1 = np.ones(t1['N'], bool); m1[[A1, B1]] = False
    m2 = np.ones(t2['N'], bool); m2[[A2, B2]] = False
    lv1 = t1['Lg'][:, A1] - t1['Lg'][:, B1]; lv2 = t2['Lg'][:, A2] - t2['Lg'][:, B2]
    best = 0; arg = None
    allD = []
    for l in (0, 1, 2):
        i1 = np.where(m1 & (t1['lab'] == l))[0]; i2 = np.where(m2 & (t2['lab'] == l))[0]
        if len(i1) == 0 or len(i2) == 0: continue
        allD.append((lv2[i2][None, :] - lv1[i1][:, None]).ravel())
    if not allD: return 0, None
    D = np.concatenate(allD)
    for off in (0.0, 0.5):
        k, c = np.unique(keys(D, off), return_counts=True)
        if c.max() > best: best = c.max(); arg = (off, k[c.argmax()])
    return best, (arg, D)

def anchor_schemes(t1, t2):
    lg = t1['lg']; br = np.where(t1['br'])[0]
    nonp = [i for i in br if t1['lab'][i] != 1]; chi = [i for i in br if t1['lab'][i] == 1]
    cnt2 = collections.Counter(t2['lab'].tolist())
    sch = []
    for A1, B1 in itertools.permutations(nonp, 2):
        sch.append((cnt2[t1['lab'][A1]]*cnt2[t1['lab'][B1]], [(A1, B1)]))
    if len(chi) >= 2 and nonp:
        for B1 in nonp:
            sch.append((len(chi)*cnt2[1]*cnt2[t1['lab'][B1]], [(A1, B1) for A1 in chi]))
    if not sch:   # small degrees: any two of the (all-but-one matched) odd points of leg 1
        return list(itertools.permutations(range(t1['N']), 2))
    sch.sort(key=lambda s: s[0])
    return sch[0][1]

def true_count(t1, t2, A1, B1, A2, B2, Dkey, off):
    """full-precision recount for the scale defined by the cluster"""
    l1, l2 = t1['lg'], t2['lg']; dps = max(l1.dps, l2.dps)
    with mp.workdps(dps):
        def norm(lg, A, Bq):
            vA, vB = lg.pts[A][0], lg.pts[Bq][0]
            out = []
            for v, k, _ in lg.pts:
                if v == INF: w = mp.mpc(1) if (vA != INF and vB != INF) else (INF if vB == INF else mp.mpc(0))
                else:
                    num = (v - vA) if vA != INF else 1; den = (v - vB) if vB != INF else 1
                    w = num/den if den != 0 else INF
                out.append((w, LAB[k]))
            return out
        V1 = norm(l1, A1, B1); V2 = norm(l2, A2, B2)
        tol = mp.mpf(10)**(-(min(l1.dps, l2.dps) - 15)); best = 2
        cands = set()
        for i, (w1, la) in enumerate(V1):
            if i in (A1, B1) or w1 in (0, INF) or w1 == 0: continue
            for j, (w2, lb) in enumerate(V2):
                if j in (A2, B2) or la != lb or w2 == INF or w2 == 0: continue
                d = complex(mp.log(w2/w1))
                if keys(np.array([d]), off)[0] == Dkey: cands.add((i, j))
        for (i, j) in list(cands)[:20]:
            k = V2[j][0]/V1[i][0]; c = 2
            for i2, (w1, la) in enumerate(V1):
                if i2 in (A1, B1) or w1 == INF: continue
                if any(lb == la and w2 != INF and abs(k*w1 - w2) < tol*mp.sqrt((1 + abs(w2)**2)*(1 + abs(k*w1)**2)) for j2, (w2, lb) in enumerate(V2) if j2 not in (A2, B2)):
                    c += 1
            best = max(best, c)
    return best

def scan_a(a, fams=None, tgcache={}):
    combos = classify(a)
    out = collections.defaultdict(lambda: dict(pairs=0, hist=collections.Counter(), hits=[], true=0))
    legcache = {}
    def legs(P, n):
        key = (P, n)
        if key not in legcache:
            if P not in tgcache: tgcache[P] = Target(P)
            tg = tgcache[P]; Ts = [0] if n % 2 else [0, 1, 2, 3]
            legcache[key] = [(L, Ti, Leg(tg, L, Ti)) for L in hnf_lattices(n) for Ti in Ts]
        return legcache[key]
    tabcache = {}
    def tab(P, n, idx):
        k = (P, n, idx)
        if k not in tabcache: tabcache[k] = leg_tables(legs(P, n)[idx][2])
        return tabcache[k]
    for (P1, P2, o1, o2) in combos:
        fam = typ(P1) + '/' + typ(P2)
        if fams and fam not in fams: continue
        L1 = [i for i, (_, _, lg) in enumerate(legs(P1, a)) if tuple(lg.o) == o1]
        L2 = [i for i, (_, _, lg) in enumerate(legs(P2, a + 1)) if tuple(lg.o) == o2]
        for i1 in L1:
            t1 = tab(P1, a, i1)
            for i2 in L2:
                t2 = tab(P2, a + 1, i2); R = out[fam]; R['pairs'] += 1; bestp = 0
                for (A1, B1) in anchor_schemes(t1, t2):
                    for A2 in np.where(t2['lab'] == t1['lab'][A1])[0]:
                        for B2 in np.where(t2['lab'] == t1['lab'][B1])[0]:
                            if A2 == B2: continue
                            c, info = best_scale(t1, t2, A1, B1, A2, B2)
                            bestp = max(bestp, c)
                            if c >= 2:
                                (off, key), D = info
                                tc = true_count(t1, t2, A1, B1, A2, B2, key, off)
                                R['true'] = max(R['true'], tc)
                                if len(R['hits']) < 5: R['hits'].append((c + 2, tc, legs(P1, a)[i1][:2], legs(P2, a + 1)[i2][:2], P1, P2))
                R['hist'][bestp + 2] += 1
    return out

if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); fams = sys.argv[3].split(',') if len(sys.argv) > 3 else None
    allr = {}
    for a in range(lo, hi + 1):
        t0 = time.time(); r = scan_a(a, fams); allr[a] = {k: dict(v) for k, v in r.items()}
        for fam, R in sorted(r.items()):
            tmax = max([h[1] for h in R['hits']], default=0)
            print(f"a={a} {fam:8s} pairs={R['pairs']:6d} float_max_hist={dict(sorted(R['hist'].items()))} "
                  f"true_max={max(R['true'], 3) if R['pairs'] else '-'} need={2*a+3}", flush=True)
            for h in R['hits'][:2]: print("     hit", h, flush=True)
        print(f"   (a={a} time {time.time()-t0:.1f}s)", flush=True)
    pickle.dump(allr, open(f'scan2_{lo}_{hi}.pkl', 'wb'))
