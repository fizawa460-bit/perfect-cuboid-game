# python-flint の nmod_poly の、テストに要る部分だけの手作りの代用（小さい例専用・遅い）
class nmod_poly:
    def __init__(self, c, m):
        self.m = m; c = [int(x) % m for x in (c.c if isinstance(c, nmod_poly) else c)]
        while c and c[-1] == 0: c.pop()
        self.c = c
    def modulus(self): return self.m
    def coeffs(self): return list(self.c)
    def degree(self): return len(self.c) - 1
    def __add__(s, o):
        o = o if isinstance(o, nmod_poly) else nmod_poly([o], s.m); n = max(len(s.c), len(o.c))
        return nmod_poly([(s.c[i] if i < len(s.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)], s.m)
    def __neg__(s): return nmod_poly([-x for x in s.c], s.m)
    def __sub__(s, o): return s + (-(o if isinstance(o, nmod_poly) else nmod_poly([o], s.m)))
    def __mul__(s, o):
        if not isinstance(o, nmod_poly): return nmod_poly([x * o for x in s.c], s.m)
        r = [0] * (len(s.c) + len(o.c))
        for i, x in enumerate(s.c):
            for j, y in enumerate(o.c): r[i + j] += x * y
        return nmod_poly(r, s.m)
    __rmul__ = __mul__
    def divmod_(s, o):
        a = list(s.c); q = [0] * max(1, len(a) - len(o.c) + 1); inv = pow(o.c[-1], -1, s.m)
        while len(a) >= len(o.c) and a:
            k = a[-1] * inv % s.m; d = len(a) - len(o.c); q[d] = k
            for j, y in enumerate(o.c): a[d + j] = (a[d + j] - k * y) % s.m
            while a and a[-1] == 0: a.pop()
        return nmod_poly(q, s.m), nmod_poly(a, s.m)
    def __mod__(s, o): return s.divmod_(o)[1]
    def __floordiv__(s, o): return s.divmod_(o)[0]
    def derivative(s): return nmod_poly([i * s.c[i] for i in range(1, len(s.c))], s.m)
    def monic(s): return s * pow(s.c[-1], -1, s.m) if s.c else s
    def gcd(s, o):
        a, b = s, o
        while b.c: a, b = b, a % b
        return a.monic()
    def xgcd(s, o):
        r0, r1 = s, o; s0, s1 = nmod_poly([1], s.m), nmod_poly([0], s.m)
        while r1.c:
            q, r = r0.divmod_(r1); r0, r1 = r1, r; s0, s1 = s1, s0 - q * s1
        return r0, s0, None
    def __call__(s, x):
        v = 0
        for c in reversed(s.c): v = (v * x + c) % s.m
        return v
    def factor(s):
        m = s.m; out = []; f = s.monic()
        roots = [t for t in range(m) if f(t) == 0]
        for t in roots: out.append((nmod_poly([-t, 1], m), 1)); f = f // nmod_poly([-t, 1], m)
        if f.degree() > 0: out.append((f, 1))   # 残りは既約と仮定（テスト用）
        return s.c[-1], out
