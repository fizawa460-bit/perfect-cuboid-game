#!/usr/bin/env python3
"""
X147/X148 用: 層の脚の連立方程式を有限体 F_ell 上の msolve 入力として作る（自己完結、標準ライブラリだけ）。

脚: f(x) = x*N(x)^2 / D(x)^2,  N, D はモニックで次数 m = (p-1)/2。
臨界値は B = {0, inf, 1, -1, i, -i}。値 v ごとの二重点の数を k_v とする（型 = (k_1, k_-1, k_i, k_-i)、和 = 2m）。
条件: x*N^2 - v*D^2 = Q_v^2 * R_v（Q_v はモニック次数 k_v）  <=>  (x*N^2 - v*D^2) mod Q_v^2 = 0（2*k_v 本の式）。
リーマン・フルヴィッツにより gcd(x*N, D) = 1 なら型はちょうどこの通り（余分な分岐は出ない）。
退化（gcd(xN,D) != 1）を除くため Bezout の変数 A, B（次数 < m）で A*N + B*D = 1、さらに e*d0 = 1 を加える。

使い方:
  python3 make_system.py --p 11 --type 1,1,4,4 --ell 13 > sys_p11_l13.ms
  ell は ell ≡ 1 mod 4 の素数（i が F_ell に入るため）。msolve は ell < 2^31 を扱う。
変数の順番: 最後の変数を n0（= N(0)）にしてある。msolve は最後の変数で分けられればそれを使う。
"""
import argparse, sys

def parse_args():
    ap = argparse.ArgumentParser()
    ap.add_argument('--p', type=int, required=True)
    ap.add_argument('--type', type=str, required=True, help='k_1,k_-1,k_i,k_-i  例 1,1,4,4')
    ap.add_argument('--ell', type=int, required=True)
    ap.add_argument('--no-bezout', action='store_true', help='退化の除去を省く（検証用）')
    ap.add_argument('--format', choices=['msolve', 'wolfram'], default='msolve')
    return ap.parse_args()

def sqrt_m1(ell):
    for a in range(2, ell):
        r = pow(a, (ell - 1) // 4, ell)
        if r * r % ell == ell - 1:
            return r
    raise ValueError('ell must be 1 mod 4')

# 多変数多項式: dict {指数タプル: 係数 mod q}
class Ring:
    def __init__(self, names, q):
        self.names = names; self.n = len(names); self.q = q
    def var(self, name):
        e = [0] * self.n; e[self.names.index(name)] = 1
        return {tuple(e): 1}
    def const(self, c):
        c %= self.q
        return {tuple([0] * self.n): c} if c else {}
    def add(self, a, b, s=1):
        r = dict(a)
        for k, v in b.items():
            r[k] = (r.get(k, 0) + s * v) % self.q
            if r[k] == 0: del r[k]
        return r
    def mul(self, a, b):
        r = {}
        for k1, v1 in a.items():
            for k2, v2 in b.items():
                k = tuple(x + y for x, y in zip(k1, k2))
                r[k] = (r.get(k, 0) + v1 * v2) % self.q
        return {k: v for k, v in r.items() if v}
    def scal(self, a, c):
        c %= self.q
        return {k: v * c % self.q for k, v in a.items()} if c else {}
    def tostr(self, a):
        if not a: return '0'
        terms = []
        for k, v in sorted(a.items(), reverse=True):
            mon = '*'.join(self.names[i] + ('^%d' % e if e > 1 else '') for i, e in enumerate(k) if e)
            terms.append(str(v) + ('*' + mon if mon else ''))
        return '+'.join(terms)

# x の多項式（係数は Ring の元）: リスト、添字 = 次数
def pmul(R, A, B):
    C = [{} for _ in range(len(A) + len(B) - 1)]
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if b: C[i + j] = R.add(C[i + j], R.mul(a, b))
    return C

def prem_monic(R, A, M):
    """A mod M（M はモニック）。"""
    A = [dict(a) for a in A]; dm = len(M) - 1
    for d in range(len(A) - 1, dm - 1, -1):
        lead = A[d]
        if not lead: continue
        for j in range(dm + 1):
            A[d - dm + j] = R.add(A[d - dm + j], R.mul(lead, M[j]), -1)
    return A[:dm]

def main():
    a = parse_args()
    p, ell = a.p, a.ell
    ks = [int(t) for t in a.type.split(',')]
    m = (p - 1) // 2
    assert len(ks) == 4 and sum(ks) == 2 * m, '型の和は 2m = p-1'
    I = sqrt_m1(ell)
    vals = [1, ell - 1, I, ell - I]  # 1, -1, i, -i
    names = []
    Nn = ['n%d' % j for j in range(m - 1, 0, -1)]   # n0 は最後に置く
    Dn = ['d%d' % j for j in range(m)]
    Qn = [['q%d_%d' % (vi, j) for j in range(k)] for vi, k in enumerate(ks)]
    names += Dn
    for qs in Qn: names += qs
    if not a.no_bezout:
        names += ['a%d' % j for j in range(m)] + ['b%d' % j for j in range(m)] + ['e']
    names += Nn + ['n0']
    R = Ring(names, ell)
    N = [R.var('n%d' % j) for j in range(m)] + [R.const(1)]
    D = [R.var('d%d' % j) for j in range(m)] + [R.const(1)]
    xN2 = [{}] + pmul(R, N, N)           # x*N^2, 次数 p
    D2 = pmul(R, D, D)                   # 次数 p-1
    eqs = []
    for vi, k in enumerate(ks):
        if k == 0: continue
        F = [R.add(xN2[d], R.scal(D2[d], vals[vi]) if d < len(D2) else {}, -1) for d in range(p + 1)]
        Q = [R.var('q%d_%d' % (vi, j)) for j in range(k)] + [R.const(1)]
        M = pmul(R, Q, Q)
        eqs += prem_monic(R, F, M)
    if not a.no_bezout:
        A_ = [R.var('a%d' % j) for j in range(m)]
        B_ = [R.var('b%d' % j) for j in range(m)]
        S = pmul(R, A_, N); T = pmul(R, B_, D)
        for d in range(2 * m):
            c = R.add(S[d] if d < len(S) else {}, T[d] if d < len(T) else {})
            if d == 0: c = R.add(c, R.const(1), -1)
            eqs.append(c)
        eqs.append(R.add(R.mul(R.var('e'), R.var('d0')), R.const(1), -1))
    nv, ne = len(names), len(eqs)
    sys.stderr.write('vars=%d eqs=%d ell=%d i=%d\n' % (nv, ne, ell, I))
    assert nv == ne
    if a.format == 'msolve':
        print(','.join(names)); print(ell)
        print(',\n'.join(R.tostr(e) for e in eqs))
    else:
        print('vars={' + ','.join(names) + '};')
        print('eqs={' + ',\n'.join(R.tostr(e) for e in eqs) + '};')

if __name__ == '__main__':
    main()
