"""sub-label7 sec.3: single/partial coset counts with MISMATCHED good components.
Covers = pulled-back octahedral triangulations (covers_lib, copied from audit-cpp/global_test2.py).
For coset sets H (S3-types), N_H = #places of sigma in the union of the H-cosets of K4 by the C'-rules.
Loss_H := (8h+2)a + 2 - N_H.  Test: Loss_H <= sum_bad beta_H(v) + T_out/4 + kappa * (#bad), where
T_out = #triangles with >= 1 corner in a good component of type not in H, beta_H(v) = max_{t in H} credit_{H,t}(v).
Prints the worst kappa (per bad vertex) and the worst residual."""
import random, itertools
from covers_lib import *
from fractions import Fraction as Fr
TYPES = ['id', 't0', 't1', 't2']
rep = {}
for g in G:
    rep.setdefault(typ(g), g)
def cos(t): return [g for g in G if typ(g) == t]
def credit(sig_list, t_elem, v, lab, m):  # per-vertex credit table entry (edge 1/2, face 1/3 shares, vertex m)
    tot = Fr(0)
    for s in sig_list:
        r = comp(inv(s), t_elem)
        if key(r) == key(ID): tot += 1; continue
        x = lab[v]; mv = m[v]
        if r[x] == x: tot += mv
        for y in V6:
            if y[0] != x[0] and fixes_edge(r, x, y): tot += Fr(mv, 2)
        for f in faces:
            if x in f and fixes_face(r, list(f)): tot += Fr(mv, 3)
    return tot
Hs = {'{id}': ['id'], '{t0}': ['t0'], '{id,t0}': ['id', 't0'], '{t0,t1}': ['t0', 't1'],
      '{id,t0,t1}': ['id', 't0', 't1'], '{t0,t1,t2}': ['t0', 't1', 't2'], 'all4': TYPES}
import sys; TR = int(sys.argv[1]) if len(sys.argv) > 1 else 150
random.seed(7)
DATA = {h: [] for h in Hs}
worst = {h: (-1e9, None) for h in Hs}; worstr = {h: -1e9 for h in Hs}
for (n, lab, val, tris, edges) in found:
    Vs = list(lab); m = {v: val[v] // 4 for v in Vs}
    nbr = {v: set() for v in Vs}
    for (_, u, w, _, _) in edges: nbr[u].add(w); nbr[w].add(u)
    for trial in range(TR):
        pb = random.choice([0.03, 0.08, 0.15, 0.3])
        bad = {v for v in Vs if random.random() < pb}
        if not bad: continue
        cls = {}; cid = {}
        for v in Vs:
            if v in bad or v in cls: continue
            tau = random.choice(G); st = [v]; cls[v] = tau; c0 = len(set(cid.values())); cid[v] = c0
            while st:
                u = st.pop()
                for w in nbr[u]:
                    if w not in bad and w not in cls: cls[w] = tau; cid[w] = c0; st.append(w)
        good = {v for v in cls if typ(cls[v]) != 'c'}
        badall = [v for v in Vs if v not in good]
        for hname, H in Hs.items():
            sig = [g for t in H for g in cos(t)]; h = len(H)
            N = 0
            for s in sig:
                si = inv(s)
                for v in good:
                    r = comp(si, cls[v])
                    if key(r) == key(ID): N += 1
                    elif r[lab[v]] == lab[v]: N += m[v]
                for (_, u, w, x, y) in edges:
                    gg = [z for z in (u, w) if z in good]
                    if gg and fixes_edge(comp(si, cls[gg[0]]), x, y): N += 1
                for (_, cs) in tris:
                    gg = [v for v, x in cs if v in good]
                    if gg and fixes_face(comp(si, cls[gg[0]]), [x for _, x in cs]): N += 1
            loss = (8 * h + 2) * n + 2 - N
            beta = sum(max(credit(sig, rep[t], v, lab, m) for t in H) for v in badall)
            Tout = sum(1 for (_, cs) in tris if any(v in good and typ(cls[v]) not in H for v, x in cs))
            r = loss - beta - Fr(Tout, 4)
            mis = {v for v in good if typ(cls[v]) not in H}
            ncomp = len({cid[v] for v in mis})
            badadj = sum(1 for v in badall if nbr[v] & mis)
            DATA[hname].append((float(r), ncomp, badadj, len(badall), n))
            k = r / len(badall)
            if k > worst[hname][0]: worst[hname] = (k, (n, len(badall), Tout, float(r)))
            worstr[hname] = max(worstr[hname], r)
import json; json.dump(DATA, open('mix_data.json','w'))
for h in Hs: print("%-12s worst kappa/bad %.3f  worst residual %.2f  (n,#bad,Tout,r)=%s" % (h, float(worst[h][0]), float(worstr[h]), worst[h][1]))
# sanity: credit tables (smooth m=2, cone m=1) for vertex of label (0,1)
lab0 = {0: (0, 1)}
for hname, H in Hs.items():
    sig = [g for t in H for g in cos(t)]
    print(hname, {t: (str(credit(sig, rep[t], 0, lab0, {0: 2})), str(credit(sig, rep[t], 0, lab0, {0: 1}))) for t in TYPES})
