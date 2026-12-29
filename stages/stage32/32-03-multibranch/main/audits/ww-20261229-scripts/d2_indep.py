#!/usr/bin/env python3
"""W-WW-NP2 の D2（行2・n=p+2・主どうし・脇どうし (I)）の独立な照合。
#1985 の phi2_char0b.py / phi2_char0c.py / phi2.c とは別に書いた。

phi = [P:Q]、P, Q は (z,w) の2次形式（係数6個、射影的）。
条件（W-WW-NP2 §D2 の3つの場合）:
  m=1 : phi(b0)=beta（beta は b0 と同じラベル）、b0 は臨界点でない、
        臨界値2つとも B∖{beta}、残り5点のうち4点以上でラベルを保って B へ（臨界点でない）。
  m=2 : phi(b0)=beta で b0 は臨界点、もう1つの臨界値は B∖{beta}、残り5点全部でラベルを保つ（臨界点でない）。
  none: B の5点以上でラベルを保つ（臨界点でない）、臨界値2つとも B。
「4点以上」は4点の部分集合を全部試す（5点のものはどれかの4点の組に入る）。

方法:
 (1) 標数0（Q(i) の厳密計算）: 各線形系を解く。解空間が1次元なら phi を出し、
     条件の判定に使う量（disc_b、Res、W(x)、5x5 小行列式の gcd）を Z[i] で出して、
     例外になりうる素数を「それらのノルムの素因数」に絞る。
 (2) その素数の一つ一つ（と、小さい素数全部）で F_{p^2} 上で同じ系を直接解いて条件を確かめる。
出力: 条件を満たす phi が存在する素数の一覧。
"""
import sys, itertools
from fractions import Fraction as Fr
from math import gcd

# ---------- Gaussian rationals ----------
class G:
    __slots__ = ("r", "i")
    def __init__(s, r=0, i=0):
        s.r = Fr(r); s.i = Fr(i)
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __neg__(s): return G(-s.r, -s.i)
    def __sub__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r - o.r, s.i - o.i)
    def __rsub__(s, o): return G(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    __rmul__ = __mul__
    def norm(s): return s.r * s.r + s.i * s.i
    def inv(s):
        n = s.norm(); return G(s.r / n, -s.i / n)
    def __truediv__(s, o): o = o if isinstance(o, G) else G(o); return s * o.inv()
    def iszero(s): return s.r == 0 and s.i == 0
    def __repr__(s): return f"({s.r}+{s.i}i)"

I = G(0, 1)
# B の点（同次座標）とラベル
PTS = {"0": (G(0), G(1)), "inf": (G(1), G(0)), "1": (G(1), G(1)), "-1": (G(-1), G(1)),
       "i": (I, G(1)), "-i": (-I, G(1))}
NAMES = ["0", "inf", "1", "-1", "i", "-i"]
LABEL = {"0": 0, "inf": 0, "1": 1, "-1": 1, "i": 2, "-i": 2}
PARTNER = {"0": "inf", "inf": "0", "1": "-1", "-1": "1", "i": "-i", "-i": "i"}

def mono(x):  # (z^2, zw, w^2) at x
    z, w = x
    return [z * z, z * w, w * w]

def row_value(x, y):
    """y2*P(x) - y1*Q(x) = 0 ; unknowns (a0,a1,a2,b0,b1,b2)."""
    m = mono(x); y1, y2 = y
    return [y2 * m[0], y2 * m[1], y2 * m[2], -y1 * m[0], -y1 * m[1], -y1 * m[2]]

def rows_double(x, y):
    """R = y2 P - y1 Q has a double root at x : R_z(x)=R_w(x)=0."""
    z, w = x; y1, y2 = y
    # R = A z^2 + B zw + C w^2 ; R_z = 2Az + Bw ; R_w = Bz + 2Cw
    rz = [2 * z, w, G(0)]
    rw = [G(0), z, 2 * w]
    return [[y2 * c for c in rz] + [-y1 * c for c in rz],
            [y2 * c for c in rw] + [-y1 * c for c in rw]]

# ---------- generic field ops via callbacks ----------
def nullspace(rows, F):
    """rows: list of lists over field F (F has zero(), iszero, add, sub, mul, inv)."""
    M = [list(r) for r in rows]
    n = 6
    piv = []
    r = 0
    for c in range(n):
        pr = None
        for k in range(r, len(M)):
            if not F.isz(M[k][c]):
                pr = k; break
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]
        iv = F.inv(M[r][c])
        M[r] = [F.mul(iv, a) for a in M[r]]
        for k in range(len(M)):
            if k != r and not F.isz(M[k][c]):
                f = M[k][c]
                M[k] = [F.sub(a, F.mul(f, b)) for a, b in zip(M[k], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [F.zero()] * n
        v[fc] = F.one()
        for i, pc in enumerate(piv):
            v[pc] = F.neg(M[i][fc])
        basis.append(v)
    return basis

class QiF:
    zero = staticmethod(lambda: G(0)); one = staticmethod(lambda: G(1))
    isz = staticmethod(lambda a: a.iszero())
    inv = staticmethod(lambda a: a.inv())
    mul = staticmethod(lambda a, b: a * b)
    sub = staticmethod(lambda a, b: a - b)
    add = staticmethod(lambda a, b: a + b)
    neg = staticmethod(lambda a: -a)

# ---------- quantities of phi ----------
def quantities(v, F, pts):
    """v = (a0,a1,a2,b0,b1,b2) over F; pts: dict name -> (z,w) over F."""
    a0, a1, a2, b0, b1, b2 = v
    mul, sub, add = F.mul, F.sub, F.add
    def form_at(c, x):
        z, w = x
        return add(add(mul(c[0], mul(z, z)), mul(c[1], mul(z, w))), mul(c[2], mul(w, w)))
    P = (a0, a1, a2); Q = (b0, b1, b2)
    # resultant of binary quadratics
    # Res = (a0 b2 - a2 b0)^2 - (a0 b1 - a1 b0)(a1 b2 - a2 b1)
    t1 = sub(mul(a0, b2), mul(a2, b0)); t2 = sub(mul(a0, b1), mul(a1, b0)); t3 = sub(mul(a1, b2), mul(a2, b1))
    res = sub(mul(t1, t1), mul(t2, t3))
    # Wronskian W = P_z Q_w - P_w Q_z = (2a0 z + a1 w)(b1 z + 2 b2 w) - (a1 z + 2 a2 w)(2 b0 z + b1 w)
    two = add(F.one(), F.one())
    W = (sub(mul(mul(two, a0), b1), mul(a1, mul(two, b0))),                     # z^2
         sub(add(mul(mul(two, a0), mul(two, b2)), mul(a1, b1)), add(mul(a1, b1), mul(mul(two, a2), mul(two, b0)))),  # zw
         sub(mul(a1, mul(two, b2)), mul(mul(two, a2), b1)))                     # w^2
    disc = {}
    for nm, (y1, y2) in pts.items():
        R = [sub(mul(y2, P[k]), mul(y1, Q[k])) for k in range(3)]
        four = add(two, two)
        disc[nm] = sub(mul(R[1], R[1]), mul(four, mul(R[0], R[2])))
    Wx = {nm: form_at(W, x) for nm, x in pts.items()}
    return res, disc, Wx

# ---------- systems ----------
def systems():
    """yield (kind, rows-spec, check-spec). rows-spec: list of ('val', x, y) / ('dbl', x, y)."""
    out = []
    for b0 in NAMES:
        for beta in (b0, PARTNER[b0]):
            rest = [x for x in NAMES if x != b0]
            # m=1
            for four in itertools.combinations(rest, 4):
                for ys in itertools.product(*[(x, PARTNER[x]) for x in four]):
                    spec = [("val", b0, beta)] + [("val", x, y) for x, y in zip(four, ys)]
                    out.append(("m1", b0, beta, spec, list(zip(four, ys))))
            # m=2
            for ys in itertools.product(*[(x, PARTNER[x]) for x in rest]):
                spec = [("dbl", b0, beta)] + [("val", x, y) for x, y in zip(rest, ys)]
                out.append(("m2", b0, beta, spec, list(zip(rest, ys))))
    for five in itertools.combinations(NAMES, 5):
        for ys in itertools.product(*[(x, PARTNER[x]) for x in five]):
            spec = [("val", x, y) for x, y in zip(five, ys)]
            out.append(("none", None, None, spec, list(zip(five, ys))))
    return out

def build_rows(spec, pts, F, row_value_f, rows_double_f):
    rows = []
    for t, x, y in spec:
        if t == "val": rows.append(row_value_f(pts[x], pts[y]))
        else: rows.extend(rows_double_f(pts[x], pts[y]))
    return rows

def valid(kind, b0, beta, assigned, v, F, pts):
    res, disc, Wx = quantities(v, F, pts)
    if F.isz(res): return False
    for x, y in assigned:
        if F.isz(Wx[x]): return False
    zero_disc = [nm for nm in NAMES if F.isz(disc[nm])]
    if kind == "m1":
        if F.isz(Wx[b0]): return False
        cv = [nm for nm in zero_disc if nm != beta]
        if beta in zero_disc: return False   # beta が臨界値なら b0 の fiber は臨界点だけ → b0 が臨界点
        return len(cv) == 2
    if kind == "m2":
        if not F.isz(Wx[b0]): return False
        cv = [nm for nm in zero_disc if nm != beta]
        return len(cv) == 1
    return len(zero_disc) == 2

# ---------- F_{p^2} ----------
class Fp2:
    def __init__(s, p):
        s.p = p
        if p % 4 == 3:
            s.nr = p - 1   # i^2 = -1 non-residue: F_p[t]/(t^2+1), i = t
            s.i = (0, 1)
        else:
            # find non-residue r, represent F_p[t]/(t^2 - r); i is in F_p
            r = 2
            while pow(r, (p - 1) // 2, p) != p - 1: r += 1
            s.nr = r
            # sqrt(-1) in F_p
            for g in range(2, p):
                if pow(g, (p - 1) // 2, p) == p - 1:
                    s.i = (pow(g, (p - 1) // 4, p), 0); break
    def zero(s): return (0, 0)
    def one(s): return (1, 0)
    def isz(s, a): return a[0] % s.p == 0 and a[1] % s.p == 0
    def add(s, a, b): return ((a[0] + b[0]) % s.p, (a[1] + b[1]) % s.p)
    def sub(s, a, b): return ((a[0] - b[0]) % s.p, (a[1] - b[1]) % s.p)
    def neg(s, a): return ((-a[0]) % s.p, (-a[1]) % s.p)
    def mul(s, a, b):
        p = s.p
        return ((a[0] * b[0] + s.nr * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)
    def inv(s, a):
        p = s.p
        n = (a[0] * a[0] - s.nr * a[1] * a[1]) % p
        ni = pow(n, p - 2, p)
        return ((a[0] * ni) % p, (-a[1] * ni) % p)
    def pts(s):
        one = s.one(); zero = s.zero(); i = s.i
        return {"0": (zero, one), "inf": (one, zero), "1": (one, one), "-1": (s.neg(one), one),
                "i": (i, one), "-i": (s.neg(i), one)}

def run_fp(p, syslist):
    F = Fp2(p); pts = F.pts()
    def rv(x, y):
        m = [F.mul(x[0], x[0]), F.mul(x[0], x[1]), F.mul(x[1], x[1])]
        y1, y2 = y
        return [F.mul(y2, c) for c in m] + [F.neg(F.mul(y1, c)) for c in m]
    def rd(x, y):
        z, w = x; y1, y2 = y; two = F.add(F.one(), F.one())
        rz = [F.mul(two, z), w, F.zero()]; rw = [F.zero(), z, F.mul(two, w)]
        return [[F.mul(y2, c) for c in rz] + [F.neg(F.mul(y1, c)) for c in rz],
                [F.mul(y2, c) for c in rw] + [F.neg(F.mul(y1, c)) for c in rw]]
    hits = []; bigdim = []
    for idx, (kind, b0, beta, spec, assigned) in enumerate(syslist):
        rows = build_rows(spec, pts, F, rv, rd)
        ns = nullspace(rows, F)
        if len(ns) == 0: continue
        if len(ns) == 1:
            if valid(kind, b0, beta, assigned, ns[0], F, pts): hits.append(idx)
        else:
            # 2次元以上: 全部が退化（Res≡0）か、を F_{p^2} の元で直接は判定しきれないので、記録して別に扱う
            bigdim.append((idx, len(ns)))
            # 有限体の点だけは全部試す（2次元なら p^2+1 本）
            if len(ns) == 2:
                cands = [ns[0]] + [[F.add(F.mul(t, a), b) for a, b in zip(ns[0], ns[1])]
                                   for t in [(u, v) for u in range(p) for v in range(p)]]
                for vv in cands:
                    if valid(kind, b0, beta, assigned, vv, F, pts):
                        hits.append(idx); break
    return hits, bigdim

# ---------- char 0 ----------
def to_gauss_int(v):
    """scale a Q(i) vector to Z[i] (primitive up to units is not needed)."""
    den = 1
    for a in v:
        den = den * a.r.denominator // gcd(den, a.r.denominator)
        den = den * a.i.denominator // gcd(den, a.i.denominator)
    return [a * den for a in v]

def norm_int(a):
    n = a.norm(); assert n.denominator == 1; return int(n)

def small_factor(n, bound=10**6):
    fs = set(); n = abs(n); d = 2
    while d * d <= n and d < bound:
        while n % d == 0: fs.add(d); n //= d
        d += 1
    if n > 1: fs.add(n)   # 残りは素数か大きい合成数（どちらでも F_{p^2} の確認対象にする）
    return fs

def char0(syslist):
    pts = PTS
    report = {"dim": {}, "valid0": [], "primes": set(), "degenerate_pencils": 0, "nondeg_pencils": []}
    for idx, (kind, b0, beta, spec, assigned) in enumerate(syslist):
        rows = build_rows(spec, pts, QiF, row_value, rows_double)
        ns = nullspace(rows, QiF)
        d = len(ns)
        report["dim"][d] = report["dim"].get(d, 0) + 1
        if d == 0:
            # rank 6: 例外の素数 = 6x6 小行列式が全部消える素数。ここでは代わりに、
            # 行の部分集合6本の行列式のノルムの gcd の素因数を集める
            g = 0
            for sub in itertools.combinations(range(len(rows)), 6):
                det = det_g([rows[k] for k in sub])
                if not det.iszero():
                    dd = to_gauss_int([det])[0]
                    g = gcd(g, norm_int(dd))
            report["primes"] |= small_factor(g)
            continue
        if d == 1:
            v = to_gauss_int(ns[0])
            if valid(kind, b0, beta, assigned, v, QiF, pts):
                report["valid0"].append(idx)
            res, disc, Wx = quantities(v, QiF, pts)
            qs = [res] + list(disc.values()) + list(Wx.values())
            for q in qs:
                if not q.iszero():
                    report["primes"] |= small_factor(norm_int(q))
            # 内容（係数の gcd）: 係数がすべて p で割り切れる素数
            g = 0
            for a in v: g = gcd(g, norm_int(a))
            report["primes"] |= small_factor(g)
            # 階数が落ちる素数: 5 本の行の 5x5 小行列式の gcd
            g = 0
            nr = len(rows)
            for sub in itertools.combinations(range(nr), 5):
                for cols in itertools.combinations(range(6), 5):
                    det = det_g([[rows[k][c] for c in cols] for k in sub])
                    if not det.iszero():
                        g = gcd(g, norm_int(to_gauss_int([det])[0]))
            report["primes"] |= small_factor(g)
        else:
            # 2次元: Res(ns0 + t ns1) は t の4次以下。t=0..4 と t=∞ で全部 0 なら恒等的に 0（厳密）
            assert d == 2
            deg_all = True
            for t in range(5):
                v = [ns[0][k] + G(t) * ns[1][k] for k in range(6)]
                if not quantities(v, QiF, pts)[0].iszero(): deg_all = False
            if not quantities(ns[1], QiF, pts)[0].iszero(): deg_all = False
            # 階数がさらに落ちる素数: 4x4 小行列式の gcd
            g = 0
            for sub in itertools.combinations(range(len(rows)), 4):
                for cols in itertools.combinations(range(6), 4):
                    det = det_g([[rows[k][c] for c in cols] for k in sub])
                    if not det.iszero():
                        g = gcd(g, norm_int(to_gauss_int([det])[0]))
            report["primes"] |= small_factor(g)
            if deg_all: report["degenerate_pencils"] += 1
            else: report["nondeg_pencils"].append((idx, d))
    return report

def det_g(M):
    M = [list(r) for r in M]; n = len(M); det = G(1)
    for c in range(n):
        pr = None
        for k in range(c, n):
            if not M[k][c].iszero(): pr = k; break
        if pr is None: return G(0)
        if pr != c: M[c], M[pr] = M[pr], M[c]; det = -det
        det = det * M[c][c]
        iv = M[c][c].inv()
        for k in range(c + 1, n):
            if not M[k][c].iszero():
                f = M[k][c] * iv
                M[k] = [a - f * b for a, b in zip(M[k], M[c])]
    return det

if __name__ == "__main__":
    syslist = systems()
    print("systems:", len(syslist), {k: sum(1 for s in syslist if s[0] == k) for k in ("m1", "m2", "none")})
    mode = sys.argv[1] if len(sys.argv) > 1 else "fp"
    if mode == "char0":
        rep = char0(syslist)
        print("nullspace dims:", rep["dim"])
        print("valid in char 0:", len(rep["valid0"]))
        print("degenerate pencils (Res identically 0):", rep["degenerate_pencils"])
        print("non-degenerate pencils:", rep["nondeg_pencils"][:10], len(rep["nondeg_pencils"]))
        pr = sorted(rep["primes"])
        print("candidate exceptional primes (count %d): max %s" % (len(pr), pr[-1] if pr else None))
        print("candidates:", pr if len(pr) < 400 else pr[:400])
    else:
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
        for p in range(lo, hi + 1):
            if p == 2 or not isprime(p): continue
            hits, bigdim = run_fp(p, syslist)
            print(p, "hits", len(hits), "bigdim", len(bigdim), flush=True)
