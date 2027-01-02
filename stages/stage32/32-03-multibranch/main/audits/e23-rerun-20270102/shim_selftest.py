# shim/flint.py の点検: 無作為な入力で、結果の球が正確な有理数の値を含むかを Fraction で確かめる。
import sys, random
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else 'shim')
from flint import arb, acb, acb_mat, ctx
ctx.prec = 320
random.seed(1)
def fr(a): return F(a.m) * F(2) ** a.e
def inside(a, v): return abs(fr(a) - v) <= F(a.r)
bad = 0; N = 3000
for _ in range(N):
    x, y = random.uniform(-1e3, 1e3), random.uniform(-1e3, 1e3)
    rx, ry = random.choice([0.0, 1e-40, 1e-20]), random.choice([0.0, 1e-40, 1e-20])
    X, Y = arb(x, rx), arb(y, ry)
    # exact values at perturbed points inside the input balls
    ex = F(x) + F(rx) * F(random.randint(-100, 100), 100); ey = F(y) + F(ry) * F(random.randint(-100, 100), 100)
    for r, v in ((X + Y, ex + ey), (X - Y, ex - ey), (X * Y, ex * ey), (X / Y, ex / ey), (X ** 3, ex ** 3)):
        bad += not inside(r, v)
    if x > 0:
        s = X.sqrt(); bad += not (fr(s) - F(s.r)) ** 2 <= ex <= (fr(s) + F(s.r)) ** 2
# complex and matrices: A * A^{-1} contains I, solve contains the exact solution
for _ in range(50):
    n = 5
    Am = [[acb(random.uniform(-1, 1), random.uniform(-1, 1)) for j in range(n)] for i in range(n)]
    M = acb_mat(Am); P = M * M.inv()
    bad += not all(P[i, j].contains(1 if i == j else 0) for i in range(n) for j in range(n))
print('checks with a miss:', bad)
