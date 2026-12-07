"""Mumford parity (symmetric divisor on A = E'xE', E' j=1728): m_x mod 2 = Q(x)+c, Q quadratic with form
B = e^L_2 = Im(u^* H v) mod 2, H = [[n2, h],[conj h, n1]].  W points sit in the 8 'same-label' cells.
Test which (row, g', N_chi', N_chi'') patterns admit some h mod 2 (and block placement sw)."""
import itertools, numpy as np
# E'[2] coords: point u/2, u=a+bi -> (a,b).  x=1 ->(0,0) origin, x=-1 ->(1,1), x=i ->(1,0), x=-i ->(0,1)
X = {1: (0, 0), -1: (1, 1), 1j: (1, 0), -1j: (0, 1)}
def cmul(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def conj(a): return (a[0], -a[1])
def Eform(u, v, h, n1, n2):
    # u=(u1,u2), v=(v1,v2) in Z[i]^2 (as pairs); E = Im(u^* H v), H=[[n2,h],[h~,n1]]
    t = (0, 0)
    for (ui, vj, Hij) in [(u[0], v[0], (n2, 0)), (u[0], v[1], h), (u[1], v[0], conj(h)), (u[1], v[1], (n1, 0))]:
        p = cmul(cmul(conj(ui), Hij), vj); t = (t[0] + p[0], t[1] + p[1])
    return t[1] % 2
pts = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)]
def B(x, y, h, n1, n2): return Eform(((x[0], x[1]), (x[2], x[3])), ((y[0], y[1]), (y[2], y[3])), h, n1, n2)
def is_quad(f, h, n1, n2):
    f0 = f[(0, 0, 0, 0)]
    for x in pts:
        for y in pts:
            s = tuple((x[k] + y[k]) % 2 for k in range(4))
            if (f[s] + f[x] + f[y] + f0) % 2 != B(x, y, h, n1, n2): return False
    return True
def check(n1, n2, Np, Npp, sw):
    # chi' cells: x1 in {1,-1}, x2 in {1,-1} (sw=0) or {i,-i} (sw=1); chi'' cells the complement labels
    L1p, L1pp = [1, -1], [1j, -1j]
    L2p, L2pp = ([1, -1], [1j, -1j]) if sw == 0 else ([1j, -1j], [1, -1])
    f = {p: 0 for p in pts}
    for (blk, A1, A2) in ((Np, L1p, L2p), (Npp, L1pp, L2pp)):
        for r in range(2):
            for c in range(2):
                f[X[A1[r]] + X[A2[c]]] = blk[r][c] % 2
    return [h for h in [(0, 0), (1, 0), (0, 1), (1, 1)] if is_quad(f, h, n1, n2)]
def Nmats(n1, n2):
    for e in itertools.product(range(3), repeat=4):
        M = [[e[0], e[1]], [e[2], e[3]]]
        if all(sum(M[r]) % 2 == n1 % 2 for r in range(2)) and all((M[0][c] + M[1][c]) % 2 == n2 % 2 for c in range(2)):
            yield M
rows = [(10,10),(11,11),(12,12),(13,13),(14,14),(9,10),(10,11),(11,12),(12,13)]
for n1, n2 in rows:
    out = {}
    for Np in Nmats(n1, n2):
        for Npp in Nmats(n1, n2):
            tot = sum(map(sum, Np)) + sum(map(sum, Npp)); gp = tot // 2 - 1
            if tot % 2: continue
            ok = [(sw, check(n1, n2, Np, Npp, sw)) for sw in (0, 1)]
            k = (gp,)
            out.setdefault(gp, [0, 0])
            out[gp][0] += 1; out[gp][1] += any(o for _, o in ok)
    print((n1, n2), {g: f'{v[1]}/{v[0]}' for g, v in sorted(out.items())})
print('--- (a,a): allowed h mod 2 per parity pattern')
import collections
for n1 in (10, 11):
    seen = collections.defaultdict(set)
    for Np in Nmats(n1, n1):
        for Npp in Nmats(n1, n1):
            key = (tuple(tuple(x % 2 for x in r) for r in Np), tuple(tuple(x % 2 for x in r) for r in Npp))
            for sw in (0, 1):
                for h in check(n1, n1, Np, Npp, sw): seen[key].add((sw, h))
    for k, v in sorted(seen.items()): print(n1, k, sorted(v))
