"""Lemma K' : cluster/kite lower bound with (i) competitor patterns restricted to those that survive the sound local
propagation of patch.py, (ii) kites of non-P cluster members (cone star, model = H^2 star of a lift, halved).
g(s) = min over cluster types, surviving free-ring type assignments, and P-subsets S of the cluster of the average receipt."""
import math, itertools, copy, functools, sys, pickle, os
import kite, clus, patch
pi = math.pi
@functools.lru_cache(maxsize=None)
def sh(Pset, s, n):
    return kite.shares(list(Pset), s, n)
def survivors(mk):
    P0, q, nb, fr = mk(); P0.propagate()
    unk = sorted(set(P0.f(x) for x in list(P0.par) if P0.typ[P0.f(x)] is None and not x.startswith('_f')))
    out = []
    for bits in itertools.product(('cone', 'smooth'), repeat=len(unk)):
        P = copy.deepcopy(P0)
        try:
            for x, t in zip(unk, bits): P.settype(x, t)
            P.propagate()
        except patch.Contra:
            continue
        rings = {u: [P.f(x) for x in cyc] for u, cyc in nb.items()}
        types = {u: [P.typ[x] for x in r] for u, r in rings.items()}
        mem = [P.f(x) for x in q]
        L = P.links(); mlinks = []
        for x in mem:                      # cyclic link of each member (complete 4-cycle)
            g = L[x]; start = next(iter(g)); cyc = [start]; prev = None
            while len(cyc) < len(g):
                nxt = [y for y in g[cyc[-1]] if y != prev and y not in cyc][0]; prev = cyc[-1]; cyc.append(nxt)
            mlinks.append(cyc)
        out.append((rings, types, mem, mlinks))
    return unk, out
def receipt(conf, S, s, n):
    rings, types, mem, mlinks = conf
    Sset = set(mem[i] for i in S); tot = len(S) * pi / 3
    for u, r in rings.items():
        Pset = tuple(k for k in range(8) if r[k] in Sset or (types[u][k] != 'smooth' and r[k] not in mem))
        d = sh(Pset, s, n)
        tot += sum(d[k] for k in range(8) if r[k] in Sset)
    for i, x in enumerate(mem):           # non-P member kites: H^2 star of a lift, positions k and k+4, halved
        if i in S: continue
        lk = mlinks[i]; Pset = tuple(sorted([k for k in range(4) if lk[k] in Sset] + [k + 4 for k in range(4) if lk[k] in Sset]))
        if not Pset: continue
        d = sh(Pset, s, n); tot += sum(d.values()) / 2
    return tot / len(S)
CL = [('chain3', lambda: patch.chain(3)), ('chain4', lambda: patch.chain(4)), ('chain5', lambda: patch.chain(5)), ('triangle', patch.triangle)]
def load():
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'survivors.pkl')
    if os.path.exists(fn): return pickle.load(open(fn, 'rb'))
    D = {}
    for name, mk in CL:
        unk, out = survivors(mk); D[name] = out
        print("%s: %d unknown free roots, %d of %d assignments survive" % (name, len(unk), len(out), 2 ** len(unk)), flush=True)
    pickle.dump(D, open(fn, 'wb')); return D
def g(s, n=150, D=None):
    D = D or load(); best = (1e9, None)
    for name, confs in D.items():
        m = len(confs[0][2])
        for ci, conf in enumerate(confs):
            for k in range(1, m + 1):
                for S in itertools.combinations(range(m), k):
                    v = receipt(conf, S, s, n)
                    if v < best[0]: best = (v, (name, ci, S))
    # chain1, chain2: unrefined (full competitors) -- not binding, kept for completeness
    for name, m, us in clus.clusters():
        if name in ('chain1', 'chain2'):
            for k in range(1, m + 1):
                for S in itertools.combinations(range(m), k):
                    v = clus.receipt(m, us, S, s, n)
                    if v < best[0]: best = (v, (name, -1, S))
    return best
if __name__ == '__main__':
    D = load()
    for s in [float(x) for x in sys.argv[1:]] or [1.4, 1.6, 1.8, 2.0]:
        v, w = g(s, 120, D)
        print("s=%.3f g=%.4f (/pi %.3f) worst=%s F=%.4f" % (s, v, v / pi, w, (1 - v / pi) * math.exp(clus.c * (s - clus.r1))), flush=True)
