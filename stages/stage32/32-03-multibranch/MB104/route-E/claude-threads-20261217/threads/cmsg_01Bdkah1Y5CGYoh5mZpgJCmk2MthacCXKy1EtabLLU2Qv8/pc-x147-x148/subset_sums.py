#!/usr/bin/env python3
"""部分和の判定（X148 の手順 5）。各素数の因子の次数の多重集合から、作れる部分和の集合を出し、全素数で共通の部分和を出す。
Q(i) 上のガロア軌道の大きさは、どの素数でもその素数の部分和になる（Frobenius の巡回は軌道の中に収まる）。
使い方: python3 subset_sums.py degs_l13.json degs_l17.json ... [--known 220]
  --known: すでに 1 軌道と分かっている部分の大きさ（p=11 の小さい層 220 など）。表示の参考にするだけ。
"""
import json, sys, argparse

def sums(degs, N):
    b = 1
    mask = (1 << (N + 1)) - 1
    for d in degs: b = (b | (b << d)) & mask
    return b

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('files', nargs='+'); ap.add_argument('--known', type=int, nargs='*', default=[])
    a = ap.parse_args()
    common = None; N = None
    for f in a.files:
        d = json.load(open(f)); n = sum(d['degrees'])
        if N is None: N = n
        assert n == N, '次数の合計が素数ごとに違う'
        s = sums(d['degrees'], N)
        cnt = bin(s).count('1')
        print('ell=%d: 部分和の数 %d' % (d['ell'], cnt))
        common = s if common is None else common & s
        vals = [k for k in range(N + 1) if common >> k & 1]
        show = vals if len(vals) <= 40 else vals[:20] + ['...'] + vals[-20:]
        print('   ここまでの共通の部分和 (%d 個): %s' % (len(vals), show))
    vals = [k for k in range(N + 1) if common >> k & 1]
    print('\n最終: 共通の部分和 =', vals if len(vals) <= 60 else str(len(vals)) + ' 個')
    print('読み方: {0, N} だけ → 全体が Q(i) 上 1 軌道。{0, 220, N-220, N} だけ → 小さい層 220 と大きい層がそれぞれ 1 軌道（p=11 で期待）。')
    print('        N/2 付近（例 43032）が残る → Q(i) 上で 2 つに割れている可能性（複素共役で入れ替わる型、32巡目の見込み）。この場合 sigma_check.py へ。')

if __name__ == '__main__':
    main()
