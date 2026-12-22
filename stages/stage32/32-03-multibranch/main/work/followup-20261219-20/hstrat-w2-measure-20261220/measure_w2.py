#!/usr/bin/env python3
"""W2判定不能ブロック前4件の段A測定 (2026-12-20).

対象 (安い順): p=7 030333 (Q=8, 閾値 e>=2), 012333/021333/031233
(Q=168, 閾値 e>70; 半分84). e は Q(i) の素イデアル上の慣性軌道の大きさ
(= 分岐指数) の、ell in {2,3,5,7} の素イデアルについての最大値。

方法 (自作コードのみ。リポ側スクリプトは実行していない):
- 多項式は route-E/e48/deg7/polys/poly7_<型>_w{0,2}.gp を
  ローカルクローン origin/main (adba34e0e) から git show で読む。
  現行 main でも同一 blob であることを GitHub connector で確認済み
  (記録 md 参照)。
- 係数を共通分母で整数化 (全体の定数倍。Newton線分の長さ・傾きと
  残余多項式の根は不変)。
- 各素イデアルで Newton線分と残余多項式 (剰余体 F2/F9/F5/F49 上) の
  因数分解を出す。線分長 L は慣性軌道の上限。残余因子が重複なし
  (multiplicity 1) なら、その根の e は傾きの分母 d で確定。
  重複する1次因子でクラスタが閾値を超える場合は中心へずらして
  (Montes型の繰り返し) 再度線分を見る。ell=7 の98クラスタは
  7^(1/7^m) 拡大のタワーでも段を追う (m<=3)。
- 段B (自宅PC gp factorpadic) には入らない。

再現: このフォルダで python3 measure_w2.py
"""
import hashlib
import re
import subprocess
import time
from fractions import Fraction

from tower import PRIMES, TowerPoly, F49, integerize, ordinary_segments
from explore import explore

REPO = '/home/hatch/workspace/stage32-work'
R = 'stages/stage32/32-03-multibranch/MB104/route-E/e48/deg7/polys/'

BLOCKS = [
    # name, file, degree, threshold (hit iff e > threshold), close_bound
    ('030333', 'poly7_030333_w0.gp', 8, 1, 1),
    ('012333', 'poly7_012333_w2.gp', 168, 70, 70),
    ('021333', 'poly7_021333_w2.gp', 168, 70, 70),
    ('031233', 'poly7_031233_w2.gp', 168, 70, 70),
]

# ゲート: ml_*.log の ell=7 不分岐70の残余因子次数と、98クラスタ中心
ML_GATE = {
    '012333': ([(35, 1), (35, 1)], (1, 0)),
    '021333': ([(21, 1), (49, 1)], (3, 4)),
    '031233': ([(11, 1), (13, 1), (23, 1), (23, 1)], (2, 6)),
}
# ゲート: quotient-remeasure-output.txt (2026-12-18) の線分 (L, rho=-slope)
# ell=5 は素イデアル (2+i) のもの
SEG_GATE = {
    '012333': {2: [(32, 3), (104, 0), (32, -3)],
               3: [(18, 3), (18, 1), (69, 0), (36, -3), (27, -4)],
               5: [(25, 3), (93, 0), (25, Fraction(-14, 5)), (25, -3)],
               7: [(70, 0), (98, -3)]},
    '021333': {2: [(32, 3), (104, 0), (32, -3)],
               3: [(18, 3), (21, 1), (63, 0), (48, -3), (18, -4)],
               5: [(25, 3), (93, 0), (50, -3)],
               7: [(70, 0), (98, -3)]},
    '031233': {2: [(32, 2), (104, 0), (32, -2)],
               3: [(18, 3), (18, 1), (63, 0), (60, -3), (9, -4)],
               5: [(25, 3), (93, 0), (50, -3)],
               7: [(70, 0), (98, -3)]},
}


def parse_poly(s):
    """Parse .gp polynomial text into Gaussian rationals, low->high."""
    s = s.strip()
    terms, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if depth == 0 and ch in '+-' and cur.strip():
            terms.append(cur); cur = ch
        else:
            cur += ch
    if cur.strip():
        terms.append(cur)
    coeffs = {}
    for t in terms:
        t = t.strip().replace(' ', '')
        m = re.search(r'\*x\^(\d+)$', t)
        if m:
            deg = int(m.group(1)); body = t[:m.start()]
        elif t.endswith('*x'):
            deg = 1; body = t[:-2]
        elif t in ('x', '+x'):
            deg = 1; body = '1'
        elif re.search(r'(^|[+-])x\^(\d+)$', t):
            m2 = re.search(r'x\^(\d+)$', t); deg = int(m2.group(1))
            body = t[:m2.start()] or '1'
            if body in ('+', '-'):
                body = body + '1'
        else:
            deg = 0; body = t
        sign = 1
        if body[:1] in ('+', '-') and body[1:2] == '(':
            sign = 1 if body[0] == '+' else -1
            body = body[1:]
        if body.startswith('(') and body.endswith(')'):
            inner = body[1:-1]
            m3 = re.match(r'^([+-]?[\d/]+)([+-])([\d/]+)\*I$', inner)
            assert m3, inner[:80]
            re_part = Fraction(m3.group(1))
            im_part = Fraction(m3.group(3)) * (1 if m3.group(2) == '+' else -1)
        elif body.endswith('*I'):
            re_part = Fraction(0); im_part = Fraction(body[:-2])
        elif body in ('I', '+I'):
            re_part = Fraction(0); im_part = Fraction(1)
        elif body == '-I':
            re_part = Fraction(0); im_part = Fraction(-1)
        else:
            re_part = Fraction(body); im_part = Fraction(0)
        assert deg not in coeffs
        coeffs[deg] = (sign * re_part, sign * im_part)
    n = max(coeffs)
    return [coeffs.get(i, (Fraction(0), Fraction(0))) for i in range(n + 1)]


def fetch(fn):
    return subprocess.check_output(
        ['git', '-C', REPO, 'show', 'origin/main:' + R + fn], text=True)


def main():
    print('W2 stage A measurement 2026-12-20')
    print('e = max inertia orbit size over prime ideals above ell=2,3,5,7 in Q(i)')
    for name, fn, deg_expected, threshold, close_bound in BLOCKS:
        t0 = time.time()
        text = fetch(fn)
        coeffs_q = parse_poly(text)
        coeffs, D = integerize(coeffs_q)
        print(f"\n== p=7 {name}  file={fn} bytes={len(text.encode())} "
              f"sha256={hashlib.sha256(text.encode()).hexdigest()[:16]}")
        print(f"   degree={len(coeffs_q)-1} (expected {deg_expected}) "
              f"leading={coeffs_q[-1]} threshold: hit iff e>{threshold}")
        assert len(coeffs_q) - 1 == deg_expected
        assert coeffs_q[-1] == (1, 0)

        block_lower = 1
        block_upper = 1
        for prime in PRIMES:
            ell, label = prime[0], prime[1]
            # gate: segment lengths/rho vs prior output
            if name in SEG_GATE and not (ell == 5 and label == '(2-i)'):
                segs = ordinary_segments(coeffs, prime)
                got = [(s['L'], s['rho']) for s in segs]
                exp = [(L, Fraction(r)) for L, r in SEG_GATE[name][ell]]
                assert got == exp, (name, ell, got, exp)
            if name in ML_GATE and ell == 7:
                segs = ordinary_segments(coeffs, prime)
                seg70 = [s for s in segs if s['L'] == 70][0]
                assert seg70['factor_degrees'] == ML_GATE[name][0], seg70
                seg98 = [s for s in segs if s['L'] == 98][0]
                phi, mult = seg98['factors'][0]
                alpha = F49.neg_t[phi[0]]
                center = (alpha % 7, alpha // 7)
                assert center == ML_GATE[name][1], (center, ML_GATE[name][1])
                print(f"   gate ell=7: unram70 residual factors {seg70['factor_degrees']} "
                      f"and ram98 center {center} match ml_{name}.log")
            log = []
            res = explore(coeffs, prime, close_bound, log=log)
            total = sum(r['count'] for r in res)
            assert total == deg_expected, (name, ell, total)
            upper = max(r['e_upper'] for r in res)
            lower = max(r['e_exact'] if r['e_exact'] is not None else r['e_multiple']
                        for r in res)
            block_lower = max(block_lower, lower)
            block_upper = max(block_upper, upper)
            print(f" ell={ell} prime{label} residue F{prime[3].q}: "
                  f"e in [{lower}, {upper}]")
            for line in log:
                print(f"    {line}")
            for r in res:
                e_str = f"e={r['e_exact']}" if r['e_exact'] is not None else \
                    f"e<={r['e_upper']}, {r['e_multiple']}|e"
                print(f"    -> count={r['count']} {e_str}  ({r['info'].strip()})")

        if name in ML_GATE:
            # ell=7 98-cluster: tower levels m=1..3
            print(" ell=7 98-cluster tower (pi_m^(7^m)=7, shift by residual root):")
            tp = TowerPoly.from_ordinary(coeffs)
            for _ in range(5):
                segs = tp.segments()
                desc = " | ".join(
                    f"L{s['L']} rho={s['rho']} fac={s['factor_degrees']}" for s in segs)
                print(f"    m={tp.m}: {desc}")
                cand = [s for s in segs if s['L'] == 98]
                if not cand or tp.m >= 3:
                    break
                s = cand[0]
                phi, mult = s['factors'][0]
                alpha = F49.neg_t[phi[0]]
                tp = tp.shift(s, alpha)
            print("    -> residual stays (1,14) at m=1,2,3; e multiple of 7, "
                  "7<=e<=98 unresolved in stage A")

        if block_lower > threshold:
            verdict = 'HIT (atari)'
        elif block_upper <= threshold:
            verdict = 'MISS (hazure)'
        else:
            verdict = 'INDETERMINATE'
        print(f" == {name}: e in [{block_lower}, {block_upper}], "
              f"threshold e>{threshold}: {verdict}  ({time.time()-t0:.1f}s)")


if __name__ == '__main__':
    main()
