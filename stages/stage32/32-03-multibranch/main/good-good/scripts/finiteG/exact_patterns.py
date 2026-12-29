# Exact enumeration of A-patterns in a Gamma-orbit X via the coset graph:
#   nodes = H1-orbits and H2-orbits on X, edges = points of X (a point joins its H1-orbit and its H2-orbit).
#   O1∩X = union of chosen free H1-nodes, O2∩X = union of chosen free H2-nodes (node set N).
#   A-points of X = edges with exactly one end in N; S-points = edges with both ends in N.
# Every pattern with |A∩X| <= 4 is found: remove the A-edges, N is a union of components of the rest.
import itertools, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from groups import *

def coset_graph(orb):
    node = {}
    nodes = []
    for k in range(2):
        for j, o in enumerate(orb.horb[k]):
            nid = len(nodes); nodes.append((k, j, len(o) == (len(orb.free[k][0]) if orb.free[k] else -1) and o in orb.free[k]))
            for p in o: node[(k, p)] = nid
    edges = [(node[(0, p)], node[(1, p)]) for p in range(orb.size)]
    allowed_node = [o in orb.free[k] for (k, j, _) , o in zip(nodes, [orb.horb[k][j] for (k, j, _) in nodes])]
    return nodes, edges, allowed_node

class UF:
    def __init__(s, n): s.p = list(range(n))
    def f(s, x):
        while s.p[x] != x: s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def u(s, a, b): s.p[s.f(a)] = s.f(b)

def exact_patterns(orb, maxA=4, max1=2, max2=2):
    nodes, edges, ok = coset_graph(orb)
    nn = len(nodes); E = len(edges)
    pats = set()
    for k in range(1, maxA + 1):
        for A in itertools.combinations(range(E), k):
            Aset = set(A)
            uf = UF(nn)
            for i, (a, b) in enumerate(edges):
                if i not in Aset: uf.u(a, b)
            comps = sorted(set(uf.f(x) for x in range(nn)))
            # components touching A
            touch = sorted(set(uf.f(x) for i in A for x in edges[i]))
            if len(touch) != len(comps):  # some component untouched => it would be all of X or disconnected (cannot be in N partially)
                pass
            for r in range(1, len(touch) + 1):
                for Nc in itertools.combinations(touch, r):
                    Ns = set(Nc)
                    inN = [uf.f(x) in Ns for x in range(nn)]
                    if not all(ok[x] for x in range(nn) if inN[x]): continue
                    if not all(inN[edges[i][0]] != inN[edges[i][1]] for i in A): continue
                    # also edges not in A must not cross (true by construction)
                    # components of G[N]
                    uf2 = UF(nn)
                    for i, (a, b) in enumerate(edges):
                        if inN[a] and inN[b]: uf2.u(a, b)
                    cnt = {}
                    for i, (a, b) in enumerate(edges):
                        if inN[a] and inN[b]:
                            c = uf2.f(a); t = cnt.get(c, [0, 0, 0]); t[2] += 1; cnt[c] = t
                        elif inN[a]:
                            c = uf2.f(a); t = cnt.get(c, [0, 0, 0]); t[0] += 1; cnt[c] = t
                        elif inN[b]:
                            c = uf2.f(b); t = cnt.get(c, [0, 0, 0]); t[1] += 1; cnt[c] = t
                    pat = tuple(sorted(tuple(v) for v in cnt.values()))
                    a1 = sum(v[0] for v in pat); a2 = sum(v[1] for v in pat)
                    if a1 <= max1 and a2 <= max2:
                        pats.add(pat)
    return pats

def edge_connectivity(orb):
    """min number of edges crossing a cut separating two nonempty node sets, among cuts
    with all nodes allowed (brute force over small cut sizes, up to 4)."""
    nodes, edges, ok = coset_graph(orb)
    nn = len(nodes)
    for k in range(1, 5):
        for A in itertools.combinations(range(len(edges)), k):
            uf = UF(nn); Aset = set(A)
            for i, (a, b) in enumerate(edges):
                if i not in Aset: uf.u(a, b)
            if len(set(uf.f(x) for x in range(nn))) > 1: return k
    return '>4'

if __name__ == '__main__':
    seen = set()
    for Gr, st in setups(8):
        for H1, H2 in pairs(Gr):
            sig = (Gr.name, len(H1), len(H2))
            if sig in seen: continue
            seen.add(sig)
            orbs = [Orbit(Gr, C, H1, H2, 'exc%d(%d)' % (j, len(Gr.G) // len(C))) for j, C in enumerate(st)] + \
                   [Orbit(Gr, frozenset([Gr.e]), H1, H2, 'gen(%d)' % len(Gr.G))]
            out = []
            for o in orbs:
                lam = edge_connectivity(o) if o.allowed else ('?' if o.allowed else 'n/a')
                out.append((o.name, 'allowed' if o.allowed else 'not', 'lambda=%s' % lam))
            print(Gr.name, describe(Gr, H1), describe(Gr, H2), out); sys.stdout.flush()
