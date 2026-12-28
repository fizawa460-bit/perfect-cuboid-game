# restrict a linear-prover instance (.txt) to one off-wall cell: append the cell's region rows a.y <= b to DOM
import sys, pickle, math
from fractions import Fraction as Fr
txt, cellpkl, out = sys.argv[1:4]
terms, reg = pickle.load(open(cellpkl, 'rb'))
L = open(txt).read().split('\n')
assert L[1].startswith('DOM')
nd = int(L[1].split()[1])
rows = []
for a, b in reg:
    v = [Fr(x) for x in a] + [Fr(b)]
    den = 1
    for x in v: den = den * x.denominator // math.gcd(den, x.denominator)
    rows.append('1 ' + ' '.join(str(int(x * den)) for x in v))
L = L[:1] + [f'DOM {nd + len(rows)}'] + L[2:2 + nd] + rows + L[2 + nd:]
open(out, 'w').write('\n'.join(L))
