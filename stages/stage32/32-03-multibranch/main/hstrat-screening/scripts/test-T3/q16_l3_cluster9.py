"""Q16, l=3: the 9-root cluster at centre 1 (v(x-1)=1/3).  Check whether it is one
3-adic factor with e=9 (record: wild inertia transitive on 9 points).
Method: t = (x-1)^3, G(t) = norm of f(1+z) from Q(z) to Q(z^3) (cube-root norm form),
then Y = t/3 and local analysis of G(3Y) at 3."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polylib import *

def imul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r
def iadd(*ps):
    n = max(len(p) for p in ps); return [sum(p[i] if i < len(p) else 0 for p in ps) for i in range(n)]
def iscale(a, c): return [c * x for x in a]
def shiftt(a, k): return [0] * k + a

g = taylor_shift(F16, 1)            # f(1+z)
A = g[0::3]; B = g[1::3]; C = g[2::3]
G = iadd(imul(imul(A, A), A), shiftt(imul(imul(B, B), B), 1), shiftt(imul(imul(C, C), C), 2), iscale(shiftt(imul(imul(A, B), C), 1), -3))
G = trim(G)
print('deg G =', len(G) - 1)
# G(3Y)
H = [c * 3 ** i for i, c in enumerate(G)]
from math import gcd
cont = 0
for c in H: cont = gcd(cont, c)
H = [c // cont for c in H]
pts = [(i, vp(c, 3)) for i, c in enumerate(H) if c]
print('3-adic hull of G(3Y):', lower_hull(pts))
pcs = local_pieces(H, 3)
ex, cl = summarize(pcs)
print('pieces of Y=(x-1)^3/3 values: exact', ex, 'clusters', [(c[1], c[2], c[3], c[4]) for c in cl])
