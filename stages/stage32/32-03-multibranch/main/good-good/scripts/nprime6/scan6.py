"""E31 near-symmetry scan (scan_v3) for the degree-6 slack-0 covers made by mono6.py (nprime6 task, 2026-12-29).
O is read from the analysed cover (odd points of every fibre, labels of the pair {0,inf},{+-1},{+-i}), so no root
clustering is needed; as a cross-check the coefficient route of scan_v3 (cone_set_coeffs) is also run and its
BADCOUNT cases are counted.
For every cover: genuine k = 1, 2 hits (scan_v3 test), rejected k = 1, 2 candidates (approximations of exact
symmetries), and the exact symmetries (k = 0) classified as in classify3.py (label mismatch mm, elliptic order).
usage: python3 scan6.py NPROC FILE..."""
import sys, os, pickle, itertools, collections, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan_v3 as S

def kind_of(M):
    M = M / np.sqrt(np.linalg.det(M)); t2 = complex(np.trace(M)) ** 2
    if abs(t2.imag) < 1e-6 and -1e-6 < t2.real < 4 - 1e-6:
        ang = np.arccos(min(1.0, np.sqrt(max(t2.real, 0.0)) / 2))
        return 'ell%.0f' % (np.pi / ang) if ang > 1e-6 else 'id'
    if abs(t2 - 4) < 1e-6: return 'parab'
    return 'lox'

def full_scan(O, L):
    """like scan_v3.scan, but also returns rejected k<=2 candidates and exact (k=0) symmetries"""
    m = len(O)
    if m not in S.IDX: S.IDX[m] = np.array(list(itertools.permutations(range(m), 4)))
    idx = S.IDX[m]
    Dm = np.abs(O[:, None] - O[None, :]); np.fill_diagonal(Dm, 9); sep = Dm.min()
    HT = min(float(os.environ.get("HTMAX", "1e-5")), float(os.environ.get("HTF", "1e-3")) * sep)
    CR = S.cr(O[idx[:, 0]], O[idx[:, 1]], O[idx[:, 2]], O[idx[:, 3]])
    order = np.argsort(CR.real); CRs = CR[order]
    gen = []; rej = []; exact = {}
    for src in itertools.combinations(range(6), 4):
        c0 = S.cr(*O[list(src)]); tol = 1e-6 * (1 + abs(c0))
        lo = np.searchsorted(CRs.real, c0.real - tol); hi = np.searchsorted(CRs.real, c0.real + tol)
        for kk in range(lo, hi):
            if abs(CRs[kk] - c0) > tol: continue
            tgt = idx[order[kk]]
            M = S.mob_from(O[list(src[:3])], O[list(tgt[:3])])
            img = S.apply(M, O)
            if np.max(np.abs(img - O)) < 1e-3: continue
            D = np.abs(img[:, None] - O[None, :]); dm = D.min(1); hit = dm < HT
            HTx = min(1e-6, 0.03 * sep)       # looser tolerance, only to name exact symmetries (task 3)
            if (dm < HTx).all() and len(set(D.argmin(1))) == m:
                mmx = min(sum(1 for i in range(m) if L[i] != pi[L[D[i].argmin()]]) for pi in itertools.permutations(range(3)))
                key = (mmx, kind_of(M)); exact[key] = max(exact.get(key, 0), float(dm.max()))
            k = m - int(hit.sum())
            if k > 2: continue
            tg = D.argmin(1)[hit]
            if len(set(tg)) != len(tg): continue
            mm = min(sum(1 for i in range(m) if hit[i] and L[i] != pi[L[D[i].argmin()]])
                     for pi in itertools.permutations(range(3)))
            if k == 0:
                exact[(mm, kind_of(M))] = max(exact.get((mm, kind_of(M)), 0), float(dm.max()))
                continue
            r = (k, mm, float(dm[hit].max()), float(dm[~hit].min()), float(sep), kind_of(M))
            if dm[~hit].min() < S.GEN * dm[hit].max(): rej.append(r)
            else: gen.append(r)
    return gen, rej, exact, sep

def work(f):
    d = pickle.load(open(f, 'rb')); n = d['n']
    res = []
    for ci, (x, an, au) in enumerate(d['covers']):
        pts = []; lab = []
        for y in range(6):
            for z in an[y][0]:
                pts.append(1 + 0j if z is None else S.mobh(z, 1)); lab.append(S.LAB[y])
        O = np.array(pts); L = np.array(lab)
        assert len(O) == 2 * n + 4
        gen, rej, exact, sep = full_scan(O, L)
        Oc, Lc = S.cone_set_coeffs(np.array(x[:n + 1]), np.array(x[n + 1:]), n)
        bad = len(Oc) != 2 * n + 4
        res.append((ci, au, gen, rej, exact, sep, bad))
        if rej: print('REJCOVER', os.path.basename(f), ci, 'aut', au, 'sep %.2e' % sep, 'exact', sorted(exact), 'max miss/hit ratio %.1f' % max(r[3] / r[2] for r in rej), flush=True)
    return f, d['prof'], d['W'], d['target'], res

if __name__ == '__main__':
    npr = int(sys.argv[1]); files = sys.argv[2:]
    tot = 0; totw = 0.0; ngen = collections.Counter(); nrej = collections.Counter(); nbad = 0
    nau = 0; nau_noex = 0; exstat = collections.Counter(); exres = collections.defaultdict(float); nsym = 0; minsep = 9; seps = []
    with Pool(npr) as pool:
        for f, prof, W, target, res in pool.imap_unordered(work, files):
            print('file', os.path.basename(f), 'prof', prof, 'covers', len(res), 'weighted', W, 'target', target, flush=True)
            totw += W
            for ci, au, gen, rej, exact, sep, bad in res:
                tot += 1; nbad += bad; seps.append(sep)
                for r in gen:
                    ngen[r[0]] += 1; print('GENUINE', os.path.basename(f), ci, *r, flush=True)
                for r in rej:
                    nrej[r[0]] += 1; print('REJECTED', os.path.basename(f), ci, *r, flush=True)
                if exact: nsym += 1
                if au > 1:
                    nau += 1; nau_noex += not any(k[0] == 0 for k in exact)
                for key in exact: exstat[key] += 1; exres[key] = max(exres[key], exact[key])
    seps = np.array(seps)
    print('TOTAL covers', tot, 'weighted', totw)
    print('genuine k=1', ngen[1], 'k=2', ngen[2])
    print('rejected (approximations of exact symmetries) k=1', nrej[1], 'k=2', nrej[2])
    print('coefficient-route BADCOUNT (scan_v3 would skip)', nbad)
    print('min separation of O', seps.min(), '; covers with sep < 1e-4:', int((seps < 1e-4).sum()))
    print('covers with an exact symmetry mu(O)=O, mu != id:', nsym)
    print('covers with |Aut(f)| > 1 by the monodromy tuple:', nau, '; of these without a detected exact mu (mm=0):', nau_noex)
    for k in sorted(exstat): print('  exact (mm, kind)', k, 'covers', exstat[k], 'max residual', exres[k])
