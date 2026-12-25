import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polylib import *
F28 = parse_gp(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'quot28.gp')).read())
# gate: (x-1)(x-2)(x^2+1) -> 2 real roots
print('gate', real_roots_int([2, -3, 3, -3, 1]), 'expect 2')
for name, f in [('Q16', F16), ('Q21', F21), ('Q28', F28)]:
    print(name, 'real roots of quotient polynomial =', real_roots_int(f))
