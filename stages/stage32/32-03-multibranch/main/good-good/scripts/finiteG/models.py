# Combinatorial ("counting") models for the finite-Gamma case of Lemma Q, rows 5 and 6.
# A model = Gamma-orbits + choice of O1 (union of free H1-orbits), O2 (free H2-orbits), labels,
# and the f_i-labels of the ramification H_i-orbits of g_i, satisfying every counting constraint:
#   |O1|=|O2|=2n+4, |A1|=|A2|=2, h=0, Omega labels (row5: all alpha; row6: chi,chi,psi,psi),
#   labels constant on components, per-leg F-parity (simple points of F over each b = m mod 2, <= m).
import itertools, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from groups import *
from exact_patterns import exact_patterns, edge_connectivity
import os
EXACT = os.environ.get('EXACT', '1') == '1'

def components(orb, P1, P2):
    U1 = set(i for o in P1 for i in o); U2 = set(i for o in P2 for i in o)
    V = U1 | U2
    par = {v: v for v in V}
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for o in list(P1) + list(P2):
        for v in o[1:]: par[f(v)] = f(o[0])
    comps = {}
    for v in V:
        r = f(v); a1, a2, s = comps.get(r, (0, 0, 0))
        if v in U1 and v in U2: s += 1
        elif v in U1: a1 += 1
        else: a2 += 1
        comps[r] = (a1, a2, s)
    return tuple(sorted(comps.values())), len(U1 - U2), len(U2 - U1)

def patterns(orb, K=3):
    """all A-patterns in one Gamma-orbit with |A1|,|A2|<=2 and at least one A point."""
    pats = set()
    F1, F2 = orb.free
    d2 = len(F2[0]) if F2 else 0
    for k1 in range(0, K + 1):
        for P1 in itertools.combinations(F1, k1):
            U1 = set(i for o in P1 for i in o)
            meet = [o for o in F2 if U1 & set(o)]
            extra = [o for o in F2 if not (U1 & set(o))] if d2 <= 2 else []
            for k2 in range(0, min(K, len(meet)) + 1):
                for P2 in itertools.combinations(meet, k2):
                    for ex in [()] + [(o,) for o in extra[:1]]:   # disjoint extras are all alike up to count
                        Q2 = P2 + ex
                        if not P1 and not Q2: continue
                        comps, a1, a2 = components(orb, P1, Q2)
                        if a1 <= 2 and a2 <= 2 and a1 + a2 > 0:
                            pats.add(comps)
    return pats

def leg_ok(n, d, o, r, epsassign):
    if n % d: return False
    m = n // d
    eps = [0, 0, 0]
    for c in epsassign: eps[c] += 1
    for chi in range(3):
        if o[chi] % d: return False
        simple = o[chi] // d + eps[chi]
        if simple % 2 or simple > 2 * m: return False
        if not any((a - m) % 2 == 0 and (simple - a - m) % 2 == 0 and 0 <= simple - a <= m
                   for a in range(0, m + 1)):
            return False
    return True

def leg_feasible(n, d, o, r):
    return [ea for ea in itertools.product(range(3), repeat=r) if leg_ok(n, d, o, r, ea)]

def search(Gr, st, H1, H2, row, nmax=30, K=3):
    d1, d2 = len(H1), len(H2)
    exc = [Orbit(Gr, C, H1, H2, 'exc%d(%d)' % (j, len(Gr.G) // len(C))) for j, C in enumerate(st)]
    gen = Orbit(Gr, frozenset([Gr.e]), H1, H2, 'gen(%d)' % len(Gr.G))
    r1 = 2 if d1 == 2 else 3; r2 = 2 if d2 == 2 else 3
    pat = {o.name: (exact_patterns(o) if EXACT else patterns(o, K)) for o in exc + [gen]}
    # pick A-configurations: up to 4 orbit slots, exceptional at most once
    slots = [(o.name, p) for o in exc + [gen] for p in pat[o.name]]
    found = {}
    def tot(cfg):
        a1 = sum(c[0] for _, p in cfg for c in p); a2 = sum(c[1] for _, p in cfg for c in p)
        return a1, a2
    cfgs = []
    for k in range(1, 5):
        for cfg in itertools.combinations_with_replacement(range(len(slots)), k):
            names = [slots[i][0] for i in cfg]
            if any(names.count(nm) > 1 for nm in set(names) if not nm.startswith('gen')): continue
            c = [slots[i] for i in cfg]
            if tot(c) == (2, 2): cfgs.append(c)
    for cfg in cfgs:
        used = set(nm for nm, _ in cfg)
        comps = [c for _, p in cfg for c in p]
        # label assignments for components
        if row == 5:
            labs = [tuple(0 for _ in comps)]
        else:  # row 6: A labels {0,0,1,1}; each component one label
            labs = []
            for L in itertools.product((0, 1), repeat=len(comps)):
                if sum(c[0] + c[1] for c, l in zip(comps, L) if l == 0) == 2 and \
                   sum(c[0] + c[1] for c, l in zip(comps, L) if l == 1) == 2:
                    labs.append(L)
        free_exc = [o for o in exc if o.allowed and o.name not in used]
        for L in labs:
            base1 = [0, 0, 0]; base2 = [0, 0, 0]
            for c, l in zip(comps, L):
                base1[l] += c[0] + c[2]; base2[l] += c[1] + c[2]
            t = sum(c[2] for c in comps)
            for kex in range(len(free_exc) + 1):
                for exs in itertools.combinations(free_exc, kex):
                    for exl in itertools.product(range(3), repeat=kex):
                        for g in itertools.product(range(nmax // 2 + 2), repeat=3):
                            o1 = base1[:]; o2 = base2[:]
                            for ob, l in zip(exs, exl): o1[l] += ob.size; o2[l] += ob.size
                            for l in range(3): o1[l] += g[l] * gen.size; o2[l] += g[l] * gen.size
                            S = sum(o1)
                            if (S - 4) % 2: continue
                            n = (S - 4) // 2
                            if n < 1 or n > nmax or sum(o2) != S: continue
                            if n in found: continue
                            e1 = leg_feasible(n, d1, o1, r1)
                            if not e1: continue
                            e2 = leg_feasible(n, d2, o2, r2)
                            if not e2: continue
                            found[n] = dict(cfg=[(nm, p) for nm, p in cfg], labels=L,
                                            exc=[(ob.name, l) for ob, l in zip(exs, exl)],
                                            gen_by_label=g, o1=o1, o2=o2, eps1=e1[0], eps2=e2[0])
    return found

if __name__ == '__main__':
    row = int(sys.argv[1]); nmax = int(sys.argv[2]); maxN = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    seen = set()
    for Gr, st in setups(maxN):
        for H1, H2 in pairs(Gr):
            sig = (Gr.name, len(H1), len(H2))
            if sig in seen: continue
            seen.add(sig)
            f = search(Gr, st, H1, H2, row, nmax)
            ns = sorted(f)
            print('row%d' % row, Gr.name, describe(Gr, H1), describe(Gr, H2), 'feasible n<=%d:' % nmax, ns)
            if ns:
                w = f[ns[0]]
                print('   witness n=%d:' % ns[0], w)
            sys.stdout.flush()
