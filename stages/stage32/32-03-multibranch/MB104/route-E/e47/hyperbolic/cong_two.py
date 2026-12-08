# 2-adic congruence images of Gamma0 inside SL2(R_m)/{+-1}, R_m = (Z/2^m)[t]/(t^4-4t^2+2)  (= Z[lam]/lam^{4m}).
import sys, itertools
m = int(sys.argv[1]) if len(sys.argv) > 1 else 1
M = 2**m
def rmul(u, v):
    r = [0]*7
    for i in range(4):
        if u[i]:
            for j in range(4):
                r[i+j] += u[i]*v[j]
    for d in range(6, 3, -1):   # t^4 = 4t^2 - 2
        c = r[d]; r[d] = 0
        r[d-2] += 4*c; r[d-4] -= 2*c
    return tuple(x % M for x in r[:4])
def radd(u, v): return tuple((x+y) % M for x,y in zip(u, v))
def rneg(u): return tuple((-x) % M for x in u)
ONE = (1,0,0,0); ZERO = (0,0,0,0); LAM = (0,1,0,0)
def mm(A, B):
    return (radd(rmul(A[0],B[0]), rmul(A[1],B[2])), radd(rmul(A[0],B[1]), rmul(A[1],B[3])),
            radd(rmul(A[2],B[0]), rmul(A[3],B[2])), radd(rmul(A[2],B[1]), rmul(A[3],B[3])))
def canon(A):
    B = tuple(rneg(x) for x in A)
    return min(A, B)
def minv(A):  # det 1
    return canon((A[3], rneg(A[1]), rneg(A[2]), A[0]))
# solve a - a^2 - b^2 - b*lam = 1
def elems(mod):
    return list(itertools.product(range(mod), repeat=4))
sol = None
cands = [(a, b) for a in elems(2) for b in elems(2)]
for lev in range(1, m+1):
    MM = 2**lev
    new = []
    for (a, b) in cands:
        for da in (elems(2) if lev > 1 else [ZERO]):
            for db in (elems(2) if lev > 1 else [ZERO]):
                A = tuple((x + (MM//2)*y) % MM for x, y in zip(a, da)) if lev > 1 else a
                B = tuple((x + (MM//2)*y) % MM for x, y in zip(b, db)) if lev > 1 else b
                global_M = MM
                # compute mod MM
                def mul_(u, v):
                    r = [0]*7
                    for i in range(4):
                        for j in range(4):
                            r[i+j] += u[i]*v[j]
                    for d in range(6, 3, -1):
                        c = r[d]; r[d] = 0; r[d-2] += 4*c; r[d-4] -= 2*c
                    return tuple(x % MM for x in r[:4])
                lhs = [(A[i] - mul_(A, A)[i] - mul_(B, B)[i] - mul_(B, LAM)[i]) % MM for i in range(4)]
                if tuple(lhs) == (1 % MM, 0, 0, 0):
                    new.append((A, B))
                    if len(new) > 50: break
            if len(new) > 50: break
        if len(new) > 50: break
    cands = new
    print("level", lev, "solutions found", len(cands))
    if not cands: sys.exit()
a, b = cands[0]
c = radd(b, LAM); d = radd(ONE, rneg(a))
X = canon((ZERO, ONE, rneg(ONE), ZERO)); Y = canon((a, b, c, d))
from sympy.combinatorics import Permutation
s4x = Permutation([1,0,2,3]); s4y = Permutation([0,2,3,1])
I = canon((ONE, ZERO, ZERO, ONE))
seen = {(I, (0,1,2,3))}
fr = [(I, Permutation([0,1,2,3]))]
while fr:
    nf = []
    for (A, P) in fr:
        for (G, S) in ((X, s4x), (Y, s4y)):
            B = canon(mm(A, G)); T = P*S
            k = (B, tuple(T.array_form))
            if k not in seen:
                seen.add(k); nf.append((B, T))
    fr = nf
K = sorted({A for (A, p) in seen if p == (0,1,2,3)})
imgD = {A for (A, p) in seen}
print("m=%d |img Delta x S4|=%d |img Delta|=%d |img Gamma0|=%d" % (m, len(seen), len(imgD), len(K)))
Z = canon(mm(X, Y)); Z2 = canon(mm(Z, Z)); Z4 = canon(mm(Z2, Z2))
zP = s4x*s4y; zpow = [zP**i for i in range(4)]
cos = {}
for (A, pa) in seen:
    P = Permutation(list(pa))
    key = frozenset(tuple((P*z).array_form) for z in zpow)
    if key not in cos: cos[key] = A
es = [canon(mm(mm(A, Z4), minv(A))) for A in cos.values()]
Kset = set(K)
assert len(es) == 6 and all(e in Kset for e in es)
import pickle
pickle.dump(dict(K=K, es=es, m=m), open(f"two_m{m}.pkl", "wb"))
print("e_b distinct:", len(set(es)))
