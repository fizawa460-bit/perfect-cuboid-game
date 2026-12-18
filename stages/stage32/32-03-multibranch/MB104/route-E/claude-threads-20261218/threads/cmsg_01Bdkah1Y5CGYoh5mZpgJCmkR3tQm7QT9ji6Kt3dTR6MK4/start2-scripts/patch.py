"""Sound local-consistency engine for triangulations with vertex degrees 4 (cone, angle pi) and 8 (smooth),
assumed simplicial (links are embedded cycles; same standing assumption as Lemma S).
A partial patch = triangles on names; names may later be identified (union-find).  Every deduction below is forced:
  (L)  link(v) is a cycle of exactly deg(v) distinct vertices; a path of deg(v) names closes; deg+1 names -> ends merge;
       a link cycle of length 4 / 8 fixes the type; any other cycle, or a link vertex of link-degree 3 -> contradiction.
  (F)  a link path of deg-1 names gets one fresh name closing it (the missing link vertex; it may later merge).
  (E)  every edge lies in exactly 2 triangles; a 3rd apex must merge with one of the two (only if exactly one is possible).
  (D)  provably distinct names: different types, adjacent, different slots of a declared link cycle, or in one component of an unbranched link graph of a common vertex
       (a coincidence would close a link cycle shorter than the degree or repeat a link vertex).
  (C)  if every vertex of the patch has a closed link the patch is a closed surface = all of X, so a = #tri/8 (small):
       contradiction for the surfaces of the chain (a ~ 1e11).
Raises Contra on contradiction."""
class Contra(Exception): pass
class Patch:
    def __init__(self):
        self.par = {}; self.typ = {}; self.tris = set(); self.rings = []; self.nfresh = 0
    def add(self, *names):
        for n in names:
            if n not in self.par: self.par[n] = n; self.typ[n] = None
    def f(self, x):
        while self.par[x] != x:
            self.par[x] = self.par[self.par[x]]; x = self.par[x]
        return x
    def settype(self, x, t):
        x = self.f(x)
        if self.typ[x] is None: self.typ[x] = t; return True
        if self.typ[x] != t: raise Contra("type %s" % x)
        return False
    def tri(self, a, b, c):
        self.add(a, b, c); t = frozenset((self.f(a), self.f(b), self.f(c)))
        if len(t) < 3: raise Contra("degenerate")
        if t in self.tris: return False
        self.tris.add(t); return True
    def renorm(self):
        new = set()
        for t in self.tris:
            u = frozenset(self.f(x) for x in t)
            if len(u) < 3: raise Contra("degenerate")
            new.add(u)
        self.tris = new
    def merge(self, x, y):
        x, y = self.f(x), self.f(y)
        if x == y: return False
        if self.distinct(x, y): raise Contra("merge distinct")
        tx, ty = self.typ[x], self.typ[y]
        if tx and ty and tx != ty: raise Contra("merge types")
        self.par[y] = x; self.typ[x] = tx or ty; self.renorm(); return True
    def links(self):
        L = {}
        for t in self.tris:
            a, b, c = tuple(t)
            for v, x, y in ((a, b, c), (b, a, c), (c, a, b)):
                g = L.setdefault(v, {}); g.setdefault(x, set()).add(y); g.setdefault(y, set()).add(x)
        return L
    @staticmethod
    def comps(g):
        seen = set(); out = []
        for s in g:
            if s in seen: continue
            st = [s]; cc = []; seen.add(s)
            while st:
                x = st.pop(); cc.append(x)
                for y in g[x]:
                    if y not in seen: seen.add(y); st.append(y)
            out.append(cc)
        return out
    def distinct(self, x, y):
        x, y = self.f(x), self.f(y)
        if x == y: return False
        if self.typ[x] and self.typ[y] and self.typ[x] != self.typ[y]: return True
        for t in self.tris:
            if x in t and y in t: return True
        for c, cyc in self.rings:                      # different slots of a declared link cycle
            r = [self.f(z) for z in cyc]
            if x in r and y in r: return True
        for v, g in self.links().items():
            if x in g and y in g and all(len(n) <= 2 for n in g.values()):
                for cc in self.comps(g):
                    if x in cc and y in cc: return True
        return False
    def propagate(self):
        changed = True
        while changed:
            changed = False
            L = self.links()
            # (E) edges
            E = {}
            for t in self.tris:
                a, b, c = tuple(t)
                for e, z in ((frozenset((a, b)), c), (frozenset((a, c)), b), (frozenset((b, c)), a)):
                    E.setdefault(e, []).append(z)
            for e, zs in E.items():
                if len(zs) > 2:
                    pairs = [(zs[i], zs[j]) for i in range(len(zs)) for j in range(i + 1, len(zs)) if not self.distinct(zs[i], zs[j])]
                    if not pairs: raise Contra("edge 3 triangles")
                    if len(pairs) == 1: self.merge(*pairs[0]); changed = True; break
            if changed: continue
            # (L) links
            closed_all = True
            for v, g in L.items():
                if any(len(n) > 2 for n in g.values()): raise Contra("link branch at %s" % v)
                cc = self.comps(g); d = {'cone': 4, 'smooth': 8}.get(self.typ[v])
                cyc = [c for c in cc if all(len(g[x]) == 2 for x in c)]
                if cyc:
                    if len(cc) > 1: raise Contra("link cycle plus more at %s" % v)
                    n = len(cyc[0])
                    if n not in (4, 8): raise Contra("link cycle %d at %s" % (n, v))
                    if self.settype(v, 'cone' if n == 4 else 'smooth'): changed = True
                    continue
                closed_all = False
                if d is None:
                    if max(len(c) for c in cc) >= 5:
                        self.settype(v, 'smooth'); changed = True; break
                    continue
                if len(cc) == 1:
                    c = cc[0]; n = len(c); ends = [x for x in c if len(g[x]) == 1]
                    if n > d + 1: raise Contra("link too long at %s" % v)
                    if n == d + 1: self.merge(*ends); changed = True; break
                    if n == d and len(ends) == 2:
                        if self.tri(v, *ends): changed = True
                        break
                    if n == d - 1 and len(ends) == 2 and self.nfresh < 400:      # (F) the one missing link vertex
                        y = "_f%d" % self.nfresh; self.nfresh += 1; self.add(y)
                        self.tri(v, ends[0], y); self.tri(v, y, ends[1]); changed = True; break
                elif sum(len(c) for c in cc) > d and len(cc) == 2 and d == 4:
                    pass
            if changed: continue
            if closed_all and L: raise Contra("closed component")
            # cone with >= 3 cone neighbours (Lemma 1; also follows from the rules, used for speed)
            for v, g in L.items():
                if self.typ[v] == 'cone' and sum(1 for x in g if self.typ[x] == 'cone') >= 3: raise Contra("3 cone nbrs")
        return self
def ring(P, centre, seq, free_prefix, deg=8):
    """give `centre` the link seq + fresh names closing the cycle to length deg; return the full cyclic name list"""
    k = deg - len(seq); fr = ["%s%d" % (free_prefix, i) for i in range(k)]
    cyc = list(seq) + fr
    for i in range(deg):
        P.tri(centre, cyc[i], cyc[(i + 1) % deg])
    P.rings.append((centre, cyc))
    return cyc, fr
def chain(m):
    P = Patch(); q = ["q%d" % i for i in range(m)]
    P.add(*q, 'v', 'w', 'z1', 'zm')
    for x in q: P.settype(x, 'cone')
    for x in ('v', 'w', 'z1', 'zm'): P.settype(x, 'smooth')
    nb = {}
    nb['v'], fv = ring(P, 'v', ['z1'] + q + ['zm'], 'v_')
    nb['w'], fw = ring(P, 'w', ['z1'] + q + ['zm'], 'w_')
    nb['z1'], f1 = ring(P, 'z1', ['v', q[0], 'w'], 'a_')
    nb['zm'], f2 = ring(P, 'zm', ['v', q[-1], 'w'], 'b_')
    return P, q, nb, fv + fw + f1 + f2
def triangle():
    P = Patch(); q = ['p1', 'p2', 'p3']
    P.add(*q, 'a', 'b', 'c')
    for x in q: P.settype(x, 'cone')
    for x in 'abc': P.settype(x, 'smooth')
    for t in [('p1', 'p2', 'p3'), ('p1', 'p3', 'a'), ('p1', 'a', 'b'), ('p1', 'b', 'p2'), ('p2', 'b', 'c'), ('p2', 'c', 'p3'), ('p3', 'c', 'a')]:
        P.tri(*t)
    nb = {}
    nb['a'], fa = ring(P, 'a', ['b', 'p1', 'p3', 'c'], 'A_')
    nb['b'], fb = ring(P, 'b', ['c', 'p2', 'p1', 'a'], 'B_')
    nb['c'], fc = ring(P, 'c', ['a', 'p3', 'p2', 'b'], 'C_')
    return P, q, nb, fa + fb + fc
if __name__ == '__main__':
    import copy
    for name, mk in [('chain%d' % m, (lambda m=m: chain(m))) for m in range(1, 6)] + [('triangle', triangle)]:
        P, q, nb, fr = mk(); P.propagate()
        roots = sorted(set(P.f(x) for x in fr if P.typ[P.f(x)] is None))
        print(name, "free names", len(fr), "-> unknown roots", len(roots), "tris", len(P.tris))
    # sanity: 3 consecutive cone neighbours -> contradiction ; chain of 6 -> contradiction
    for m in (6,):
        try:
            P, q, nb, fr = chain(m); P.propagate(); print("chain6 not refuted")
        except Contra as e: print("chain6 refuted:", e)
    P = Patch(); P.add('p', 'n1', 'n2', 'n3', 'x')
    for x in ('p', 'n1', 'n2', 'n3'): P.settype(x, 'cone')
    for t in [('p', 'n1', 'n2'), ('p', 'n2', 'n3'), ('p', 'n3', 'x'), ('p', 'x', 'n1')]: P.tri(*t)
    try: P.propagate(); print("3 cone nbrs not refuted (without speed rule?)")
    except Contra as e: print("3 cone nbrs refuted:", e)
