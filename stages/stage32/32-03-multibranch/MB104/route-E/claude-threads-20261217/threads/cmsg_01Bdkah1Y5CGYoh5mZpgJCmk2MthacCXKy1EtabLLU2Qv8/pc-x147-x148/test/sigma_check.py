#!/usr/bin/env python3
"""対称（ι と neg）が、因数分解で出た「かたまり」を保つか入れ替えるかを F_ell 上で調べる（X148 の後半）。
使う場面: subset_sums.py の結果に 43032（= 86064/2）のような半分の大きさが残ったとき。
  Q(i) 上で大きい層が O ⊔ c(O) に割れていても、c∘f = ι(f) なので ι が O と c(O) を入れ替えれば
  ⟨Gal, Σ⟩ では 1 軌道（補題 R により W には十分）。
対称の n0 への作用（m=(p-1)/2）:
  neg: n0 -> -n0（m が奇数のとき。m が偶数なら n0 -> n0 で役に立たない）
  iota: n0 -> d0^(p-2) / n0^(p-1)
最初に自己検査: 対称が消去多項式 P の根全体を P の根全体へ移すか（gcd(P(R), P) = P）。通らなければパラメータの読み方か式が違う。
使い方: python3 sigma_check.py elim.json degs.json --p 11 --piece 43032
  --piece: 調べるかたまりの大きさ。その大きさになる因子の組を degs.json の因子から 1 つ探して使う（無ければ全因子を個別に調べる）。
必要: python-flint（この環境では未テスト。下の selftest は手作りの小さな例でだけ確かめた）
"""
import json, argparse, sys
try:
    from flint import nmod_poly
except ImportError:
    from fakeflint import nmod_poly   # テスト用

def inv_mod(a, P):
    g, s, t = a.xgcd(P)
    if g.degree() != 0: raise ValueError('逆元なし（gcd の次数 %d）' % g.degree())
    return s * pow(int(g.coeffs()[0]), -1, P.modulus())

def powmod(a, e, P):
    r = nmod_poly([1], P.modulus()); b = a % P
    while e:
        if e & 1: r = (r * b) % P
        b = (b * b) % P; e >>= 1
    return r

def compose_mod(g, R, P):
    if hasattr(g, 'compose_mod'):
        try: return g.compose_mod(R, P)
        except Exception: pass
    acc = nmod_poly([0], P.modulus())
    for c in reversed([int(x) for x in g.coeffs()]):
        acc = (acc * R + nmod_poly([c], P.modulus())) % P
    return acc

def param(d, idx, P, sign, den):
    num, c = d['params'][idx]
    ell = P.modulus()
    v = nmod_poly(num, ell)
    w = den * c
    return (v * inv_mod(w, P) * sign) % P

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('elim'); ap.add_argument('degs'); ap.add_argument('--p', type=int, required=True)
    ap.add_argument('--piece', type=int); a = ap.parse_args()
    d = json.load(open(a.elim)); ell = d['ell']; P = nmod_poly(d['elim'], ell); m = (a.p - 1) // 2
    names = d['names']; T = nmod_poly([0, 1], ell)
    cands = []
    for sign in (-1, 1):
        for den in ([nmod_poly(d['den'], ell)] if d.get('den') else []) + [P.derivative(), nmod_poly([1], ell)]:
            try:
                if len(d['params']) == len(names) - 1: n0 = T
                else: n0 = param(d, len(names) - 1, P, sign, den)
                d0 = param(d, names.index('d0'), P, sign, den)
                cands.append((sign, den, n0, d0))
            except Exception as e:
                pass
    ok = None
    for sign, den, n0, d0 in cands:
        Riota = (powmod(d0, a.p - 2, P) * inv_mod(powmod(n0, a.p - 1, P), P)) % P
        # 自己検査: ι(n0) が P の根の n0 座標になっているか。n0 が分離変数でない場合は n0 の最小多項式で調べる必要があるので、ここでは n0 = T の場合だけ厳密。
        if len(d['params']) != len(names) - 1:
            print('注意: 分離変数が n0 でない。msolve を n0 が最後の変数・線形形式 = n0 になるよう再実行するのが簡単（変数順はすでに n0 が最後）。'); sys.exit(2)
        test = compose_mod(P, Riota, P)
        if test.degree() < 0 or all(int(x) == 0 for x in test.coeffs()):
            ok = (sign, den, Riota); break
    if ok is None:
        print('自己検査に失敗: ι の式かパラメータの読み方が合っていない。out.txt の先頭 2000 文字を添えて報告してほしい。'); sys.exit(1)
    print('自己検査 OK: ι は脚全体を脚全体へ移す')
    Rneg = (T * (-1)) % P if m % 2 == 1 else None
    if Rneg is not None:
        print('neg 自己検査:', 'OK' if all(int(x) == 0 for x in compose_mod(P, Rneg, P).coeffs()) else '失敗')
    F = json.load(open(a.degs)); facs = [nmod_poly(f, ell) for f in F['factors']]
    def image_piece(g, R):
        h = compose_mod(g, R, P) % g      # g の根 t のうち R(t) も g の根になるもの
        if h.degree() < 0 or all(int(x) == 0 for x in h.coeffs()): return g.degree()
        return g.gcd(h).degree()
    pieces = []
    if a.piece:
        # 次数の部分和でちょうど a.piece になる因子の組を 1 つ探す（動的計画法、因子番号を復元）
        degs = [f.degree() for f in facs]; reach = {0: []}
        for i, dg in enumerate(degs):
            for s0, lst in list(reach.items()):
                s1 = s0 + dg
                if s1 <= a.piece and s1 not in reach: reach[s1] = lst + [i]
        if a.piece in reach:
            g = nmod_poly([1], ell)
            for i in reach[a.piece]: g = g * facs[i]
            pieces = [('かたまり%d' % a.piece, g)]
    if not pieces: pieces = [('因子%d(次数%d)' % (i, f.degree()), f) for i, f in enumerate(facs)]
    for name, g in pieces:
        k = g.degree()
        r = image_piece(g, ok[2])
        print('%s: ι で自分へ移る根の数 = %d / %d（%d なら保つ、0 なら入れ替え）' % (name, r, k, k))
        if Rneg is not None:
            print('    neg で自分へ移る根の数 = %d / %d' % (image_piece(g, Rneg), k))

if __name__ == '__main__':
    main()
