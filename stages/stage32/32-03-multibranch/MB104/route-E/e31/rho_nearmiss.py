"""E31 section 19: for near-miss maps (many hits, jet ratio close to but not exactly 1), look at the divisor of
rho = mu^* eta / eta: zeros (O - mu^{-1}O) + (mu^{-1}V - V), poles (mu^{-1}O - O) + (V - mu^{-1}V).
Also checks rho(c) = r_c at the hits using the explicit product formula.
usage: python3 -I rho_nearmiss.py MINHITS THRESH MAXCOV FILE...
"""
import sys, pickle, itertools, numpy as np
exec(open(__file__.replace('rho_nearmiss.py', 'scale_gap.py')).read().split("if __name__")[0])
hm = open(__file__.replace('rho_nearmiss.py', 'hidden_maps.py')).read()
exec(hm[hm.index("def branch"):hm.index("stats = {}")])
ph = open(__file__.replace('rho_nearmiss.py', 'multi_hit_gap_phase.py')).read()
exec(ph[ph.index("SIG = "):ph.index("res = {}")])
minhits, thresh, maxcov = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
for fn in sys.argv[4:]:
    d = pickle.load(open(fn, 'rb')); n = d['n']
    for ci, (x, aut) in enumerate(d['covers'][:maxcov]):
        p, q = np.array(x[:n + 1], dtype=complex), np.array(x[n + 1:], dtype=complex)
        O, K = cone(p, q, n); V = branch(p, q, n)
        if len(O) != 2 * n + 4 or len(V) != 2 * n - 2: continue
        S = np.abs(O[:, None] - O[None, :]); np.fill_diagonal(S, 9)
        if S.min() < 1e-3: continue
        Dc = np.array([cder(p, q, t, k) for t, k in zip(O, K)])
        m = len(O); tg = np.array(list(itertools.permutations(range(m), 3))); seen = set()
        for src in itertools.combinations(range(5), 3):
            M = mob_many(O[list(src)], O[tg])
            for i in range(len(tg)):
                Mi = M[i]; ap = lambda z: (Mi[0, 0] * z + Mi[0, 1]) / (Mi[1, 0] * z + Mi[1, 1])
                img = ap(O); Dd = np.abs(img[:, None] - O[None, :]); hit = Dd.min(1) < 1e-7; j = Dd.argmin(1)
                k = hit.sum()
                if k < minhits or k == m: continue
                det = Mi[0, 0] * Mi[1, 1] - Mi[0, 1] * Mi[1, 0]
                der = det / (Mi[1, 0] * O + Mi[1, 1]) ** 2
                r = (Dc[j] * der / Dc) ** 4
                lr = np.abs(np.log(r[hit])).max() / 4
                if not (1e-8 < lr < thresh): continue
                key = tuple(np.round(img, 6))
                if key in seen: continue
                seen.add(key)
                # mu^{-1}: inverse matrix
                Mv = np.linalg.inv(Mi); inv = lambda z: (Mv[0, 0] * z + Mv[0, 1]) / (Mv[1, 0] * z + Mv[1, 1])
                miO, miV = inv(O), inv(V)
                isin = lambda a, B: np.abs(a[:, None] - B[None, :]).min(1) < 1e-6 if len(B) else np.zeros(len(a), bool)
                zeros = np.concatenate([O[~isin(O, miO)], miV[~isin(miV, V)]])
                poles = np.concatenate([miO[~isin(miO, O)], V[~isin(V, miV)]])
                Dzp = np.abs(zeros[:, None] - poles[None, :])
                pairs = np.sort(Dzp.min(1))
                print('%s #%d hits=%d max|log r|/4=%.2e deg rho=%d  zero-pole distances (sorted): %s  | min dist among O∪V %.2e'
                      % (fn.split('/')[-1], ci, k, lr, len(zeros), np.array2string(pairs, precision=2), 
                         np.sort(np.abs(np.concatenate([O, V])[:, None] - np.concatenate([O, V])[None, :]) + 9 * np.eye(len(O) + len(V)), axis=None)[0]), flush=True)
