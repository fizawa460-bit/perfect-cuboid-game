import sys; sys.path.insert(0,'/tmp/g4')
from theta import pts, is_quad, cmul
# graph curves {(P, aP)} and {(aP, P)}, and {(aP, bP)} images of E'; points of A[2] on them with multiplicity
def u2pt(u): return (u[0] % 2, u[1] % 2)
for (a, b) in [((1,0),(1,1)), ((1,1),(1,0)), ((1,0),(2,1)), ((1,1),(1,-1)), ((1,0),(1,0)), ((1,0),(0,1)), ((2,1),(1,2)), ((1,0),(3,0)), ((1,0),(2,0))]:
    # curve Phi(P) = (aP, bP); n1 = |a|^2 = deg phi1, n2 = |b|^2.  Count preimages: Phi(P) in A[2] iff aP,bP in E'[2]
    import itertools
    m = {p: 0 for p in pts}
    # P = w/N in E' = C/Z[i]; enumerate P in E'[N] with N = 2*|a|^2*|b|^2 large enough
    N = 2 * (a[0]**2 + a[1]**2) * (b[0]**2 + b[1]**2)
    for x in range(N):
        for y in range(N):
            w = (x, y)  # P = w/N
            A = cmul(a, w); Bv = cmul(b, w)
            # aP in E'[2] iff 2*A/N in Z[i]
            if (2*A[0]) % N or (2*A[1]) % N or (2*Bv[0]) % N or (2*Bv[1]) % N: continue
            e = u2pt((2*A[0]//N, 2*A[1]//N)) + u2pt((2*Bv[0]//N, 2*Bv[1]//N))
            m[e] += 1
    # the map E' -> curve may be non-injective (gcd); fine for parity of the image only if injective
    n1 = a[0]**2 + a[1]**2; n2 = b[0]**2 + b[1]**2
    f = {p: m[p] % 2 for p in pts}
    print('a', a, 'b', b, 'n1', n1, 'n2', n2, 'odd cells', sum(f.values()), 'h ok', [h for h in [(0,0),(1,0),(0,1),(1,1)] if is_quad(f, h, n1, n2)])
