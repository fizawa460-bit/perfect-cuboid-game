"""Explicit branched octahedral cover with a 4-cone 'diamond' cluster (double edge between two smooth vertices).
Build: k copies of the octahedron, each slit along one edge; glue slits in a cycle-free tree (copy i's slit glued crosswise to copy i+1's
slit along an edge whose endpoints are cones).  Surface = combinatorial map of triangles with side gluings (no simplicial assumption)."""
import itertools
OCT = [(0,2,4),(0,4,3),(0,3,5),(0,5,2),(1,4,2),(1,3,4),(1,5,3),(1,2,5)]   # vertices 0/1,2/3,4/5 antipodal
def build(slits):
    """slits: list of (copyA, edgeA, copyB, edgeB): cut both edges, glue A-side1 to B-side2 and A-side2 to B-side1 (vertices matched)."""
    n = 1 + max(max(a, b) for a, _, b, _ in slits)
    tris = [(c, t) for c in range(n) for t in range(8)]
    side = {}   # (copy, tri, side index) -> (copy, tri, side index)
    def sides_of(c, e):
        out = []
        for t, T in enumerate(OCT):
            for i in range(3):
                if {T[i], T[(i + 1) % 3]} == set(e): out.append((c, t, i))
        return out
    cut = set()
    for a, ea, b, eb in slits:
        sa, sb = sides_of(a, ea), sides_of(b, eb)
        side[sa[0]] = sb[1]; side[sb[1]] = sa[0]; side[sa[1]] = sb[0]; side[sb[0]] = sa[1]
        cut |= {(a, frozenset(ea)), (b, frozenset(eb))}
    for c in range(n):
        for t, T in enumerate(OCT):
            for i in range(3):
                e = frozenset((T[i], T[(i + 1) % 3]))
                if (c, e) in cut: continue
                for t2, T2 in enumerate(OCT):
                    if t2 == t: continue
                    for j in range(3):
                        if frozenset((T2[j], T2[(j + 1) % 3])) == e: side[(c, t, i)] = (c, t2, j)
    # vertex classes: corners (c,t,i) identified across glued sides
    par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    def U(x, y): par[f(x)] = f(y)
    for (c, t, i), (c2, t2, j) in side.items():
        T, T2 = OCT[t], OCT[t2]
        a, b = T[i], T[(i + 1) % 3]; a2, b2 = T2[j], T2[(j + 1) % 3]
        assert {a, b} == {a2, b2}            # octahedral labels match -> branched cover of the octahedron
        for v in (a, b):
            U((c, t, T.index(v)), (c2, t2, T2.index(v)))
    corners = [(c, t, i) for c in range(n) for t in range(8) for i in range(3)]
    V = {}
    for x in corners: V.setdefault(f(x), []).append(x)
    val = {k: len(v) for k, v in V.items()}
    E = len(side) // 2; F = 8 * n
    chi = len(V) - E + F
    # adjacency via triangle sides
    adj = {}
    for (c, t, i) in side:
        T = OCT[t]; u = f((c, t, i)); w = f((c, t, (i + 1) % 3))
        adj.setdefault(u, set()).add(w); adj.setdefault(w, set()).add(u)
    mult = {}
    for (c, t, i), y in side.items():
        if (c, t, i) < y:
            u = f((c, t, i)); w = f((c, t, (i + 1) % 3)); mult[frozenset((u, w))] = mult.get(frozenset((u, w)), 0) + 1
    cones = {k for k, v in val.items() if v == 4}
    seen = set(); clus = []
    for s0 in cones:
        if s0 in seen: continue
        st = [s0]; cc = set([s0]); seen.add(s0)
        while st:
            x = st.pop()
            for y in adj[x]:
                if y in cones and y not in seen: seen.add(y); cc.add(y); st.append(y)
        clus.append(cc)
    deg = {x: len([y for y in adj[x] if y in cones]) for x in cones}
    return dict(a=n, chi=chi, valences=sorted(set(val.values())), ncones=len(cones), nsmooth=len(V) - len(cones),
                clusters=sorted(sorted(deg[x] for x in cc) for cc in clus), double_edges=sum(1 for m in mult.values() if m > 1))
if __name__ == '__main__':
    # copy0 slit along edge (0,2) [adjacent vertices]; copy1 slit along (0,2); copy1 also slit along (1,3) glued to copy2 (1,3), etc.
    print(build([(0, (0, 2), 1, (0, 2))]))
    print(build([(0, (0, 2), 1, (0, 2)), (1, (1, 3), 2, (1, 3))]))
    print(build([(0, (0, 2), 1, (0, 2)), (1, (1, 3), 2, (1, 3)), (2, (0, 5), 3, (0, 5)), (3, (1, 4), 4, (1, 4))]))
