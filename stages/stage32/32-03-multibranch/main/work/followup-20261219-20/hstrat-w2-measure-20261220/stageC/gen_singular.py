#!/usr/bin/env python3
import sys
from gen_system3 import build

type_digits = sys.argv[1]
vars_, eqs = build(type_digits, 'auxfirst')
names = [str(v) for v in vars_]
print(f'ring R=998244353,({",".join(names)}),dp;')
for i, e in enumerate(eqs):
    s = str(e).replace('**', '^').replace('I', '911660635')
    print(f'poly f{i}={s};')
print('ideal I=' + ','.join(f'f{i}' for i in range(len(eqs))) + ';')
print('option(redSB);')
print('ideal G=std(I);')
print('print("dim "); print(dim(G));')
print('print("deg "); print(deg(G));')
# eliminate all except a1
elim = [n for n in names if n != 'a1']
print('ideal E=eliminate(I,' + '*'.join(elim) + ');')
print('print(E);')
