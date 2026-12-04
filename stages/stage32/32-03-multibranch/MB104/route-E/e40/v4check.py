"""E40: for same-cover pairs whose persistent set has 4 points, check that it is a Klein-four relabelling:
p2 = p1 o mu; map the 4 matched y's back by mu^{-1} to points of p1; test that {x} = {mu^{-1} y} as sets and the
permutation x_k -> mu^{-1} y_k is a double transposition (then a Mobius map realising it exists for any 4 points).
usage: python3 v4check.py ALLPKL NEARPKL JACPKL"""
import sys, os, pickle, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ALL, NEAR, JAC = sys.argv[1:4]
sys.argv = ['pair_jac.py', ALL, NEAR, '/dev/null', '1', '1', '40']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pair_jac.py')).read().split('res = []')[0])
import collections
rows = [r for r in pickle.load(open(JAC, 'rb')) if 'err' not in r]
tally = collections.Counter()
for r in rows:
    (f1, S1), (f2, S2) = r['fam']
    if min(f1, f2) != 4 or not r['same_cover']:
        continue
    S = S1 if f1 <= f2 else S2
    fi, qi, M, om, j, h, ii, jj = near[r['e']]
    c1, c2 = get(0, fi), get(1, qi)
    lab = [0, 0, 1, 1, 2, 2]
    same = [lab[c1.cone[a][0]] == lab[c2.cone[b][0]] for a, b in zip(ii, jj)]
    order = [k for k in range(len(ii)) if same[k]] + [k for k in range(len(ii)) if not same[k]]
    I = [ii[k] for k in order]; Jx = [jj[k] for k in order]
    X = c1.cone; Y = c2.cone
    # all mu with p2 = p1 o mu^{-1} ... find Mobius g: cone points of c2 -> cone points of c1, base preserved
    found = None
    t = (0, 1, 2)
    for u in itertools.permutations(range(len(X)), 3):
        if any(X[u[i]][0] != Y[t[i]][0] for i in range(3)):
            continue
        g = mob3([Y[i][1] for i in t], [X[i][1] for i in u])
        img = {}
        okk = True
        for iy, (k, z) in enumerate(Y):
            w = g(z) if iy not in t else X[u[t.index(iy)]][1]
            cand_ = [ix for ix, (kk, x) in enumerate(X) if kk == k and abs(w - x) < TOL * (1 + abs(x))]
            if len(cand_) != 1:
                okk = False; break
            img[iy] = cand_[0]
        if okk:
            perm = {I[k]: img[Jx[k]] for k in S}
            setx = set(I[k] for k in S); sety = set(perm.values())
            if setx == sety:
                cyc = []
                seen = set()
                for a in setx:
                    if a in seen: continue
                    L = 0; b = a
                    while b not in seen:
                        seen.add(b); b = perm[b]; L += 1
                    cyc.append(L)
                kind = 'V4' if sorted(cyc) == [2, 2] else 'id' if sorted(cyc) == [1, 1, 1, 1] else 'perm' + str(sorted(cyc))
            else:
                kind = 'different sets'
            found = kind if found is None or found != 'V4' else found
            if found == 'V4':
                break
    tally[(r['j'], found)] += 1
print(dict(tally))
