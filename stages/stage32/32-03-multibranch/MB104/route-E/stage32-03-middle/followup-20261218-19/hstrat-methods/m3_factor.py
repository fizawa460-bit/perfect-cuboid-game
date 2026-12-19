#!/usr/bin/env python3
import glob
import sympy as sp

s = sp.symbols('s')
for path in sorted(glob.glob('m3_*.ms.out')):
    txt = open(path).read()
    if '[' not in txt:
        print(path, 'NO OUTPUT', txt[:200])
        continue
    poly = sp.sympify(txt[txt.index('[') + 1:txt.rindex(']')].replace('^', '**'))
    fac = sp.factor_list(poly)
    degs = sorted([(sp.Poly(f, s).degree(), m) for f, m in fac[1]],
                  reverse=True)
    print(path, 'degree', sp.Poly(poly, s).degree(),
          'factor (degree, multiplicity):', degs)
