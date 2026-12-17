#!/usr/bin/env python3
"""消去多項式 P(T) を F_ell 上で無平方か確かめ、因数分解して因子の次数の多重集合を出す（python-flint）。
X147 の簡易版（F_ell 有理な脚の数 = 1 次因子の数、F_ell^2 有理 = 1 次＋2 次因子の根）も出す。
使い方: python3 factor_degrees.py elim_p11_l13.json --save-factors fac_p11_l13.json
必要: pip install python-flint
"""
import json, sys, time, argparse
from collections import Counter
from fakeflint import nmod_poly

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('elim'); ap.add_argument('--save-factors')
    a = ap.parse_args()
    d = json.load(open(a.elim)); ell = d['ell']; P = nmod_poly(d['elim'], ell)
    print('ell=%d deg P=%d' % (ell, P.degree()))
    t = time.time()
    g = P.gcd(P.derivative())
    print('gcd(P,P\') の次数 =', g.degree(), '（0 なら無平方。0 でなければこの ell は使えないので別の ell へ）')
    if g.degree() > 0: sys.exit(1)
    lead, facs = P.factor()
    degs = sorted(f.degree() for f, e in facs)
    print('因数分解 %.1f 秒、因子 %d 個' % (time.time() - t, len(facs)))
    c = Counter(degs)
    print('次数の多重集合（次数: 個数）:', dict(sorted(c.items())))
    print('X147 簡易: F_ell 有理な根の数 =', c.get(1, 0), ' F_ell^2 で新しく有理になる根の数 =', 2 * c.get(2, 0))
    out = {'ell': ell, 'deg': P.degree(), 'degrees': degs}
    if a.save_factors:
        out['factors'] = [[int(x) for x in f.coeffs()] for f, e in facs]
    json.dump(out, open((a.save_factors or ('degs_l%d.json' % ell)), 'w'))
    print('保存:', a.save_factors or ('degs_l%d.json' % ell))

if __name__ == '__main__':
    main()
