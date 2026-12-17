#!/usr/bin/env python3
"""msolve -P 1 の出力（Maple 風のリスト）から、消去多項式（1 変数、F_ell 上）と各変数のパラメータ表示を取り出す。
出力の細かい形は msolve の版で違うことがあるので、形を推測して取り出し、要約を表示する。
使い方: python3 parse_msolve.py out_p11_l13.txt --vars sys_p11_l13.ms --json elim_p11_l13.json
"""
import ast, json, re, sys, argparse

def load(path):
    s = open(path).read().strip()
    s = s.rstrip(':').strip()
    s = re.sub(r'(?<=[0-9])\s*\n\s*(?=[0-9])', '', s)  # 改行で折れた長い整数
    return ast.literal_eval(s)

def is_intlist(x):
    return isinstance(x, list) and len(x) > 0 and all(isinstance(t, int) for t in x)

def walk(x, depth=0, out=None):
    if out is None: out = []
    if isinstance(x, list):
        out.append((depth, x))
        for y in x: walk(y, depth + 1, out)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out'); ap.add_argument('--vars', required=True); ap.add_argument('--json', required=True)
    a = ap.parse_args()
    names = open(a.vars).readline().strip().split(',')
    ell = int(open(a.vars).readlines()[1])
    data = load(a.out)
    nodes = walk(data)
    # 変数名のリスト
    names_node = [x for d, x in nodes if isinstance(x, list) and x and all(isinstance(t, str) for t in x)]
    # 整数リストのうち最長のもの = 消去多項式の係数（低次→高次）と仮定
    ints = [x for d, x in nodes if is_intlist(x)]
    ints.sort(key=len, reverse=True)
    elim = ints[0]
    deg = len(elim) - 1
    print('ell =', ell, ' 消去多項式の次数 =', deg, ' 変数名ノード:', names_node[:1])
    # 線形形式（変数の数と同じ長さの整数リスト）
    lin = [x for x in ints if len(x) == len(names)]
    print('線形形式の候補:', lin[:1])
    # パラメータ表示: [[係数...], 分母] の形を探す（次数 < deg の整数リスト＋整数）
    params = []
    for d, x in nodes:
        if isinstance(x, list) and len(x) == 2 and is_intlist(x[0]) and isinstance(x[1], int) and len(x[0]) <= deg:
            params.append(x)
    print('パラメータ表示の候補の数:', len(params), '（変数の数 - 1 =', len(names) - 1, 'なら変数の順に対応）')
    dens = [x for x in ints if len(x) == deg]   # 次数 deg-1 の候補（msolve の分母 = P' のことが多い）
    json.dump({'ell': ell, 'names': names, 'elim': elim, 'linear_form': lin[0] if lin else None,
               'den': dens[0] if dens else None, 'params': params}, open(a.json, 'w'))
    print('保存:', a.json)
    print('注意: 最後の変数 n0 で分けられた場合、線形形式は [0,...,0,1] になり、消去多項式の変数は n0 そのもの。')

if __name__ == '__main__':
    main()
