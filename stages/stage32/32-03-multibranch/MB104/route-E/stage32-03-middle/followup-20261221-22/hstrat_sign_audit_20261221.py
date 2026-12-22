#!/usr/bin/env python3
"""続き9符号障害の監査用計算 (2026-12-21).

増強データ = 重みつき極集合 {(a_j,e_j)} (a_j相異, sum e_j=p) で
モーメント m_k=sum e_j a_j^k が k=1..c-2 で0, m_{c-1}=kappa=1,
平行移動で割ったもの (c=サイクル数, b=c-1).  tau=(c-1)!/prod n_e!.
s=|Aut_w| は中心化 (sum a_j=0) した代表元のスケール安定化群の位数
(Aut_w -> mu_b 単射は続き10).  障害あり <=> v2(s)<v2(b).
O = 障害のある増強データの個数, R = tau-O/2 = 固定した補助データ
(成分/omega, lambda, P) の下で実現する増強データ数 (alphaモデル前提).

ゲート: p=7 C=(2,2,1,1,1) tau=2 s=2 / p=13 C=(2^6,1) tau=1 s=6 を再現.
列挙は a1=0 と固定したラベルつき解 (個数 (c-1)! がそろえば完備) を
F_{p^n} で数える.  c=7 (b=6, v2=1) は中心対称な増強データ数 F2 を
公式で数える: 中心の重み f を除いて重みが対になる場合のみ存在し,
対の重み w (3対), x_i=a_i^2 の方程式 sum w_i x_i^k=0 (k=1,2),
sum w_i x_i^3=1/2 はラベルつきでちょうど 3!=6 解 (Bezout, 無限遠に
解なし: 合体した原子の重みは部分和 <p/2 で0にならない).
よって F2=6/prod(対の重みの重複度)!, O=tau-F2.
"""
import itertools
import math
from collections import Counter


def find_irred(p, n):
    def deg(a):
        d = len(a) - 1
        while d > 0 and a[d] % p == 0:
            d -= 1
        return d

    def modpoly(a, b):
        a = [x % p for x in a]
        db = deg(b)
        inv = pow(b[db], -1, p)
        while deg(a) >= db and any(a):
            d = deg(a)
            coeff = a[d] * inv % p
            shift = d - db
            for i in range(db + 1):
                a[shift + i] = (a[shift + i] - coeff * b[i]) % p
        return a[:db]

    for coeffs in itertools.product(range(p), repeat=n):
        f = list(coeffs) + [1]
        ok = True
        for d in range(1, n // 2 + 1):
            for c2 in itertools.product(range(p), repeat=d):
                g = list(c2) + [1]
                if all(x == 0 for x in modpoly(f, g)):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return f
    raise Exception("no irreducible polynomial")


class GF:
    def __init__(self, p, n):
        self.p, self.n, self.q = p, n, p ** n
        self.irred = find_irred(p, n) if n > 1 else [0, 1]
        digits = [[(x // p ** i) % p for i in range(n)] for x in range(self.q)]
        self.add = [[0] * self.q for _ in range(self.q)]
        self.mul = [[0] * self.q for _ in range(self.q)]
        for x in range(self.q):
            for y in range(self.q):
                self.add[x][y] = sum(
                    ((digits[x][i] + digits[y][i]) % p) * p ** i for i in range(n))
                prod = [0] * (2 * n)
                for i in range(n):
                    for j in range(n):
                        prod[i + j] = (prod[i + j] + digits[x][i] * digits[y][j]) % p
                for d in range(2 * n - 2, n - 1, -1):
                    coeff = prod[d] % p
                    if coeff:
                        for i in range(n):
                            prod[d - n + i] = (prod[d - n + i]
                                               - coeff * self.irred[i]) % p
                        prod[d] = 0
                self.mul[x][y] = sum((prod[i] % p) * p ** i for i in range(n))
        self.neg = [sum(((-digits[x][i]) % p) * p ** i for i in range(n))
                    for x in range(self.q)]
        self.inv = [None] * self.q
        for x in range(1, self.q):
            for y in range(1, self.q):
                if self.mul[x][y] == 1:
                    self.inv[x] = y
                    break

    def pow(self, x, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul[r][x]
            x = self.mul[x][x]
            e >>= 1
        return r


_GF = {}


def get_gf(p, n):
    if (p, n) not in _GF:
        _GF[(p, n)] = GF(p, n)
    return _GF[(p, n)]


def v2(v):
    r = 0
    while v % 2 == 0:
        v //= 2
        r += 1
    return r


def tau_of(e):
    t = math.factorial(len(e) - 1)
    for cnt in Counter(e).values():
        t //= math.factorial(cnt)
    return t


def enum_type(p, e, n):
    """F_{p^n} 上のラベルつき解を数え, 増強データと s 分布を返す."""
    F = get_gf(p, n)
    c, b, q = len(e), len(e) - 1, F.q
    ADD, MUL, NEG = F.add, F.mul, F.neg
    POW = [[F.pow(x, k) for k in range(c)] for x in range(q)]
    econ = [x % p for x in e]
    sols, chosen, used = [], [0], [False] * q
    used[0] = True
    partial = [0] * c  # モーメント m_1..m_{c-1} の部分和 (a1=0)

    def rec(idx):
        if idx == c - 1:
            ac = MUL[NEG[partial[1]]][F.inv[econ[c - 1]]]
            if used[ac]:
                return
            for k in range(2, c):
                mk = ADD[partial[k]][MUL[econ[c - 1]][POW[ac][k]]]
                if k < c - 1 and mk != 0:
                    return
                if k == c - 1 and mk != 1:
                    return
            sols.append(tuple(chosen + [ac]))
            return
        for x in range(1, q):
            if used[x]:
                continue
            used[x] = True
            chosen.append(x)
            saved = partial[:]
            for k in range(1, c):
                partial[k] = ADD[partial[k]][MUL[econ[idx]][POW[x][k]]]
            rec(idx + 1)
            partial[:] = saved
            chosen.pop()
            used[x] = False

    rec(1)
    enh = {}
    cinv = F.inv[c % p]
    for a in sols:
        s = 0
        for x in a:
            s = ADD[s][x]
        t = NEG[MUL[s][cinv]]
        centered = frozenset((ADD[a[j]][t], e[j]) for j in range(c))
        enh[centered] = enh.get(centered, 0) + 1
    mus = [x for x in range(1, q) if POW[x][b] == 1]
    sdist = Counter()
    for centered in enh:
        s = sum(1 for u in mus
                if frozenset((MUL[u][x], ee) for x, ee in centered) == centered)
        sdist[s] += 1
    g = math.gcd(b, p - 1)
    obs = sum(cnt for s, cnt in sdist.items() if v2(s) < v2(b))
    return dict(p=p, e=e, n=n, labeled=len(sols), exp=math.factorial(b),
                enh=len(enh), tau=tau_of(e), sdist=dict(sorted(sdist.items())),
                h=b // g, m=(p - 1) // g,
                complete=len(sols) == math.factorial(b), obs_found=obs)


def partitions(p, c, maxv=None):
    if c == 1:
        if maxv is None or p <= maxv:
            yield (p,)
        return
    if maxv is None:
        maxv = p - c + 1
    for first in range(min(maxv, p - c + 1), 0, -1):
        for rest in partitions(p - first, c - 1, first):
            yield (first,) + rest


def sym_count_v2eq1(p, e):
    """v2(b)=1 のとき中心対称 (s偶) な増強データ数 F2 (公式).

    対の個数 qq=(c-1)/2, ラベルつき解 qq! 個 (Bezout; 本文メモ参照),
    対の重みの重複で割る.  中心の重み f は奇数回現れる重みが
    ちょうど1種類のときのみ存在する.
    """
    c = len(e)
    qq = (c - 1) // 2
    cnt = Counter(e)
    odd = [val for val, k in cnt.items() if k % 2]
    if len(odd) != 1:
        return 0
    rem = cnt.copy()
    rem[odd[0]] -= 1
    w = []
    for val in sorted(rem, reverse=True):
        w += [val] * (rem[val] // 2)
    assert len(w) == qq
    f2 = math.factorial(qq)
    for k in Counter(w).values():
        f2 //= math.factorial(k)
    return f2


def main():
    # ゲート: 既知2例
    g1 = enum_type(7, (2, 2, 1, 1, 1), 2)
    assert g1["complete"] and g1["tau"] == 2 and g1["sdist"] == {2: 2}, g1
    g2 = enum_type(13, (2, 2, 2, 2, 2, 2, 1), 1)
    assert g2["complete"] and g2["tau"] == 1 and g2["sdist"] == {6: 1}, g2
    print("gate OK:", g1)
    print("gate OK:", g2)

    print("\n== c=3 (b=2) 全型, F_{p^2} で完備列挙 ==")
    for p in [5, 7, 11, 13]:
        for e in partitions(p, 3):
            r = enum_type(p, e, 2)
            assert r["complete"] and r["enh"] == r["tau"]
            print(f"p={p} e={e} tau={r['tau']} sdist={r['sdist']} "
                  f"O={r['obs_found']} R={r['tau'] - r['obs_found'] // 2}")

    print("\n== c=5 (b=4) 完備列挙できた型 (代表) ==")
    cases = [(7, (3, 1, 1, 1, 1)), (7, (2, 2, 1, 1, 1)),
             (11, (7, 1, 1, 1, 1)), (11, (5, 2, 2, 1, 1)),
             (11, (3, 3, 2, 2, 1)), (11, (3, 2, 2, 2, 2)),
             (13, (9, 1, 1, 1, 1)), (13, (6, 4, 1, 1, 1))]
    for p, e in cases:
        r = enum_type(p, e, 2)
        assert r["complete"] and r["enh"] == r["tau"], r
        print(f"p={p} e={e} tau={r['tau']} sdist={r['sdist']} "
              f"O={r['obs_found']} R={r['tau'] - r['obs_found'] // 2}")

    print("\n== c=7 (b=6, v2=1) 全型: F2=中心対称数, O=tau-F2, R=tau-O/2 ==")
    for p in [11, 13]:
        for e in partitions(p, 7):
            tau = tau_of(e)
            f2 = sym_count_v2eq1(p, e)
            obs = tau - f2
            assert obs % 2 == 0 and 0 <= f2 <= tau
            print(f"p={p} e={e} tau={tau} F2={f2} O={obs} R={tau - obs // 2}")

    print("\n== c=9 (b=8) p=11,13 / c=11 (b=10) p=13 ==")
    for p, c in [(11, 9), (13, 9)]:
        for e in partitions(p, c):
            tau = tau_of(e)
            # s が8の倍数 <=> mu_8 対称 <=> 型 (a^8,f) <=> tau=1
            obs = 0 if tau == 1 else tau
            print(f"p={p} e={e} tau={tau} O={obs} R={tau - obs // 2}")
    for e in partitions(13, 11):
        tau = tau_of(e)
        f2 = sym_count_v2eq1(13, e)
        obs = tau - f2
        assert obs % 2 == 0
        print(f"p=13 e={e} tau={tau} F2={f2} O={obs} R={tau - obs // 2}")


if __name__ == "__main__":
    main()
