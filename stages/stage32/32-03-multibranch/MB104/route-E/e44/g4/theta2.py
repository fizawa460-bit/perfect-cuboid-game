"""Robust version: allow ANY cross block C (16), any 2-element label blocks; diagonal blocks n2*w, n1*w."""
import itertools
pts = [(a, b, c, d) for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1)]
def w(u, v): return (u[0]*v[1] + u[1]*v[0]) % 2
def Bf(x, y, n1, n2, C):
    x1, x2, y1, y2 = x[:2], x[2:], y[:2], y[2:]
    cr = sum(x1[i]*C[i][j]*y2[j] + y1[i]*C[i][j]*x2[j] for i in range(2) for j in range(2))
    return (n2*w(x1, y1) + n1*w(x2, y2) + cr) % 2
Cs = [((a, b), (c, d)) for a in (0,1) for b in (0,1) for c in (0,1) for d in (0,1)]
def quad_ok(f, n1, n2):
    f0 = f[(0,0,0,0)]; res = []
    for C in Cs:
        if all((f[tuple((x[k]+y[k]) % 2 for k in range(4))] + f[x] + f[y] + f0) % 2 == Bf(x, y, n1, n2, C) for x in pts for y in pts):
            res.append(C)
    return res
F2 = [(0,0),(0,1),(1,0),(1,1)]
def splits():   # partitions of F2^2 into two 2-element sets (3 ways) -> (S, S^c)
    out = []
    for pair in itertools.combinations(F2, 2):
        S = list(pair); Sc = [p for p in F2 if p not in S]
        if (S, Sc) not in out and (Sc, S) not in out: out.append((S, Sc))
    return out
def Nmats(n1, n2):
    for e in itertools.product(range(3), repeat=4):
        M = [[e[0], e[1]], [e[2], e[3]]]
        if all(sum(M[r]) % 2 == n1 % 2 for r in range(2)) and all((M[0][c] + M[1][c]) % 2 == n2 % 2 for c in range(2)):
            yield M
for n1, n2 in [(9, 10), (10, 9), (10, 10), (11, 11), (1, 2)]:
    # parity patterns only
    pats = set(tuple(tuple(x % 2 for x in r) for r in M) for M in Nmats(n1, n2))
    found = 0; tried = 0
    for P1 in pats:
        for P2 in pats:
            for (S1, S1c) in splits():
                for (S2, S2c) in splits():
                    for swap2 in (0, 1):
                        T2, T2c = (S2, S2c) if not swap2 else (S2c, S2)
                        for o1 in itertools.permutations(S1):
                            for o2 in itertools.permutations(T2):
                                f = {p: 0 for p in pts}
                                for r in range(2):
                                    for c in range(2):
                                        f[o1[r] + o2[c]] = P1[r][c]
                                # chi'' block: other cells, any order (rows S1c, cols T2c)
                                for r in range(2):
                                    for c in range(2):
                                        f[S1c[r] + T2c[c]] = P2[r][c]
                                tried += 1
                                if quad_ok(f, n1, n2): found += 1
    print((n1, n2), 'patterns', len(pats), 'configs tried', tried, 'admissible', found)
