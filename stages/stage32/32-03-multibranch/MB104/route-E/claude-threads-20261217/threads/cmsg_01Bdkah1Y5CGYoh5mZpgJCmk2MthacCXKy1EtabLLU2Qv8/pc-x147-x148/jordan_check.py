#!/usr/bin/env python3
"""X152 の判定: 対称 Σ（ι・neg・その積）で割った集合 Ω の上で、Frobenius の巡回型を出し、
ジョルダンの定理の条件（Ω の大きさ n、素数 q で n/2 < q <= n-3 の q 巡回）を探す。
  推移的（subset_sums.py を Ω の巡回型に使う）＋ q 巡回（q > n/2 の素数）⇒ 原始的 ⇒ ジョルダンで像 ⊇ 交代群 A_n。
  すると「ガロア像の自己同型は Σ 由来だけ」（X152 の条件）が、この層について成り立つ（証明、計算が正しい限り）。
使い方:
  python3 jordan_check.py elim.json degs.json --p 11 --sym iota,neg --n-omega 21516 --out omega_l13.json
  --sym: 使う対称（iota: n0 -> d0^(p-2)/n0^(p-1)、neg: n0 -> -n0（m 奇数のときだけ））。型を保つものだけを並べる。
  --n-omega: 判定したい層の Ω の大きさ（p=11 の (1,1,4,4) 大きい層なら 86064/4 = 21516）。
出力 omega_*.json は subset_sums.py にそのまま渡せる（Ω の巡回の長さを 'degrees' に入れる）。
"""
import json, argparse, sys
from sigma_check import nmod_poly, inv_mod, powmod, compose_mod, param

def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def iszero(h):
    return h.degree() < 0 or all(int(x) == 0 for x in h.coeffs())

def key(g):
    g = g * pow(int(g.coeffs()[-1]), -1, g.modulus())
    return tuple(int(x) for x in g.coeffs())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('elim'); ap.add_argument('degs'); ap.add_argument('--p', type=int, required=True)
    ap.add_argument('--sym', default='iota,neg'); ap.add_argument('--n-omega', type=int, required=True); ap.add_argument('--out')
    a = ap.parse_args()
    d = json.load(open(a.elim)); ell = d['ell']; P = nmod_poly(d['elim'], ell); names = d['names']
    if len(d['params']) != len(names) - 1:
        print('分離変数が n0 でない。sigma_check.py の注意を参照。'); sys.exit(2)
    T = nmod_poly([0, 1], ell); m = (a.p - 1) // 2
    maps = {}
    syms = [s for s in a.sym.split(',') if s]
    if 'iota' in syms:
        ok = None
        for sign in (-1, 1):
            for den in ([nmod_poly(d['den'], ell)] if d.get('den') else []) + [P.derivative(), nmod_poly([1], ell)]:
                try:
                    d0 = param(d, names.index('d0'), P, sign, den)
                    R = (powmod(d0, a.p - 2, P) * inv_mod(powmod(T, a.p - 1, P), P)) % P
                except Exception:
                    continue
                if iszero(compose_mod(P, R, P)): ok = R; break
            if ok is not None: break
        if ok is None: print('ι の自己検査に失敗'); sys.exit(1)
        maps['iota'] = ok
    if 'neg' in syms:
        if m % 2 == 0: print('m が偶数なので neg は n0 を動かさない。neg を外して実行すること。'); sys.exit(1)
        R = (T * (-1)) % P
        if not iszero(compose_mod(P, R, P)): print('neg の自己検査に失敗'); sys.exit(1)
        maps['neg'] = R
    if 'iota' in maps and 'neg' in maps:
        maps['iota*neg'] = compose_mod(maps['iota'], maps['neg'], P)
    print('対称:', list(maps), ' 群の位数', len(maps) + 1)
    F = json.load(open(a.degs)); facs = [nmod_poly(f, ell) for f in F['factors']]
    idx = {key(g): i for i, g in enumerate(facs)}
    img = {}
    for name, R in maps.items():
        img[name] = []
        for g in facs:
            h = P.gcd(compose_mod(g, R, P))     # σ^{-1}(g の根)
            img[name].append(idx[key(h)])
    # Σ 軌道（因子の）
    seen = [False] * len(facs); cycles = []
    for i, g in enumerate(facs):
        if seen[i]: continue
        orb = {i}
        stab = 1 + sum(1 for nm in maps if img[nm][i] == i)
        for nm in maps: orb.add(img[nm][i])
        for j in orb: seen[j] = True
        cycles.append(g.degree() // stab)
    n = sum(cycles)
    print('Ω の大きさ（全層の合計）=', n, ' Ω の巡回の数 =', len(cycles))
    big = sorted(cycles, reverse=True)[:10]
    print('長い巡回（上位 10）:', big)
    N = a.n_omega
    hits = [q for q in set(cycles) if is_prime(q) and N / 2 < q <= N - 3 and cycles.count(q) == 1]
    print('ジョルダンの条件を満たす q（素数、%d < q <= %d）: %s' % (N // 2, N - 3, hits if hits else 'なし（別の ell で）'))
    if hits:
        print('  → Ω のこの層が推移的なら（subset_sums.py で確認）、像は交代群を含む。q 巡回は大きすぎて小さい層には入らないので、この層の中にある。')
    out = a.out or ('omega_l%d.json' % ell)
    json.dump({'ell': ell, 'deg': n, 'degrees': sorted(cycles), 'jordan_q': hits}, open(out, 'w'))
    print('保存:', out)

if __name__ == '__main__':
    main()
