"""Recover m missing roots of P(T) = prod(T - b4) from the integrality of its top coefficients (LLL).

P = Q*R: Q = product over the known roots, R monic of degree m (unknown).
c_k = sum_j q_{k-j} r_j  (coefficient of T^{n-k} in P) lies in (1/D_k) Z[i]; D_k has only the primes 2,3,5,7,11.
Unknown Gaussian integers z_j = D_j c_j (j=1..m) fix r_1..r_m; the next K coefficients must also be
in (1/D_k) Z[i], which is a closest-vector problem solved by LLL with a Kannan embedding.
The answer is only a candidate: poly_build.py then checks that ALL coefficients of L*P are Gaussian integers.

usage (library): sols = recover(known_roots_as_acb, m)  -> list of acb roots of R (or None)"""
import math
from flint import acb, arb, acb_poly, fmpz, fmpz_mat, ctx

PR = [2, 3, 5, 7, 11]
EXPO = (0.8, 5.3, 2.3, 2.3, 2.3)   # per-k exponent guess, generous (p=11 1100 layers: about 0.5, 4.85, 2, 2, 2)


def Dk(k):
    d = fmpz(1)
    for p, e in zip(PR, EXPO):
        d *= fmpz(p) ** int(math.ceil(e * k + 3))
    return d


def ri(x):  # nearest integer of an arb, as fmpz
    return (x.mid() + arb(0.5)).floor().mid().unique_fmpz()


def recover(roots, m, K=None, R=45.0, verbose=True, gm=25):
    K = K or (m + 8)
    Q = acb_poly.from_roots(roots)
    n = Q.degree()
    q = [Q[n - k].mid() for k in range(m + K + 1)]
    D = [Dk(k) for k in range(m + K + 1)]
    # r_j = z_j/D_j - sum_{i<j} q_{j-i} r_i : affine in z (complex coefficient vector, constant)
    rv = [([acb(0)] * m, acb(1))]
    for j in range(1, m + 1):
        co = [acb(0)] * m
        co[j - 1] = acb(1) / acb(D[j])
        cst = acb(0)
        for i in range(0, j):
            ci, ki = rv[i]
            co = [a - q[j - i] * b for a, b in zip(co, ci)]
            cst = cst - q[j - i] * ki
        rv.append((co, cst))
    conds = []
    for k in range(m + 1, m + K + 1):
        co = [acb(0)] * m
        cst = acb(0)
        for j in range(0, m + 1):
            cj, kj = rv[j]
            co = [a + q[k - j] * b for a, b in zip(co, cj)]
            cst = cst + q[k - j] * kj
        conds.append(([a * D[k] for a in co], cst * D[k]))
    # bounds on |z_l|
    zb = []
    for l in range(1, m + 1):
        cb = sum(float(abs(q[l - j]).mid()) * math.comb(m, j) * R ** j for j in range(0, min(l, m) + 1))
        zb.append(int(cb * 2 + 2) * D[l])
    Tz = max(zb)
    lgZ = sum(2 * math.log10(int(z)) for z in zb)
    G = int(lgZ / (2 * K)) + gm
    S = Tz * fmpz(10) ** G
    need = G + max(math.log10(int(D[k])) for k in range(m + 1, m + K + 1)) + 60
    if verbose:
        print(f'  complete_m: m={m} K={K} lattice dim {2*m+2*K+1}, needs about {need:.0f} digits (have {ctx.prec/3.33:.0f})', flush=True)
    nz, nc = 2 * m, 2 * K
    dim = nz + nc + 1
    M = fmpz_mat(dim, dim)
    Sa = arb(S)
    for t in range(nz):
        l = t // 2
        M[t, t] = Tz // zb[l]
        for c, (co, cst) in enumerate(conds):
            v = co[l] if t % 2 == 0 else co[l] * acb(0, 1)
            M[t, nz + 2 * c] = ri(v.real * Sa)
            M[t, nz + 2 * c + 1] = ri(v.imag * Sa)
    for c in range(nc):
        M[nz + c, nz + c] = S
    t = dim - 1
    for c, (co, cst) in enumerate(conds):
        M[t, nz + 2 * c] = ri(cst.real * Sa)
        M[t, nz + 2 * c + 1] = ri(cst.imag * Sa)
    M[t, t] = Tz
    L = M.lll()
    out = []
    for i in range(dim):
        last = L[i, dim - 1]
        if abs(last) != Tz:
            continue
        sg = 1 if last > 0 else -1
        z = []
        ok = True
        for tt in range(nz):
            w = M[tt, tt]
            x = sg * L[i, tt]
            if x % w:
                ok = False
                break
            z.append(x // w)
        if not ok:
            continue
        zc = [acb(int(z[2 * j]), int(z[2 * j + 1])) for j in range(m)]
        r = [acb(1)]
        for j in range(1, m + 1):
            co, cst = rv[j]
            r.append(sum((a * b for a, b in zip(co, zc)), acb(0)) + cst)
        # use midpoints: the radii carried through the recursion are much larger than the real error and made
        # roots() give up for m >= 19; the candidate is checked afterwards anyway (all coefficients of L*P)
        Rp = acb_poly([r[m - k].mid() for k in range(m + 1)])
        rts = None
        for loss in (200, 2000, ctx.prec // 3):
            try:
                rts = [x.mid() for x in Rp.roots(tol=arb(2) ** (-(ctx.prec - loss)), maxprec=4 * ctx.prec)]
                break
            except Exception:
                continue
        if rts is None:
            if verbose: print('  complete_m: root isolation failed for a candidate', flush=True)
            continue
        if all(float(abs(x).mid()) < R * 2 for x in rts):
            out.append(rts)
    if verbose:
        print(f'  complete_m: {len(out)} candidate(s)', flush=True)
    return out[0] if len(out) == 1 else None
