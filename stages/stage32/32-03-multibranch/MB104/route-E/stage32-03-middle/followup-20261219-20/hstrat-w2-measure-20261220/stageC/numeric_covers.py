#!/usr/bin/env python3
"""Own numeric cover finder, degree 7, prof over B=[0,inf,1,-1,i,-i].

Unknowns: P,Q degree-7 coefficients (16, low->high) and critical points
c_k (12) with prescribed values y_k in B (prof multiplicities).
First 3 critical points fixed (source Mobius normalization), plus a random
linear normalization on coefficients.  Equations: y1*P(c)-y0*Q(c)=0 and
derivative =0 for all k (24), plus normalization (1).  Batched damped
Newton with analytic Jacobian; initial coefficients from smallest singular
vector of the linear system at random critical points.
Then canonical theta: odd points alpha (over i), beta (over -i);
y=(x-alpha)/(x-beta), t=(f-i)/(f+i)=C*y*N1^2/D1^2, scale z=C*y gives
t=z*Nk^2/Dk^2; theta a1 = C^2 * (pairwise sum of N1 roots), a0 = -prod Nk
roots = -(prod N1 roots)*C^3.
"""
import sys
import numpy as np

BP = [(0, 1), (1, 0), (1, 1), (-1, 1), (1j, 1), (-1j, 1)]

def solve_batch(type_digits, nstart, seed=1, iters=60, chunk=2000):
    prof = [int(c) for c in type_digits]
    ys = [y for y in range(6) for _ in range(prof[y])]
    assert len(ys) == 12
    y0 = np.array([BP[y][0] for y in ys], complex)
    y1 = np.array([BP[y][1] for y in ys], complex)
    rng = np.random.default_rng(seed)
    fixed = np.array([0.0, 1.0, -1.0], complex)
    results = []
    for start in range(0, nstart, chunk):
        N = min(chunk, nstart - start)
        L = rng.normal(size=16) + 1j*rng.normal(size=16)
        c = np.empty((N, 12), complex)
        c[:, :3] = fixed
        c[:, 3:] = (rng.normal(size=(N, 9)) + 1j*rng.normal(size=(N, 9))) * 1.5
        m = np.arange(8)
        def mats(c):
            V = c[:, :, None] ** m
            D = np.zeros_like(V); D[:, :, 1:] = m[1:] * c[:, :, None] ** (m[1:] - 1)
            D2 = np.zeros_like(V); D2[:, :, 2:] = m[2:] * (m[2:] - 1) * c[:, :, None] ** (m[2:] - 2)
            return V, D, D2
        V, D, D2 = mats(c)
        A = np.concatenate([np.concatenate([y1[:, None]*V, -y0[:, None]*V], 2),
                            np.concatenate([y1[:, None]*D, -y0[:, None]*D], 2)], 1)
        _, _, vh = np.linalg.svd(A)
        x = vh[:, -1, :].conj()
        x = x / (x @ L)[:, None]
        for it in range(iters):
            V, D, D2 = mats(c)
            p, q = x[:, :8], x[:, 8:]
            F = y1*np.einsum('nkm,nm->nk', V, p) - y0*np.einsum('nkm,nm->nk', V, q)
            Fd = y1*np.einsum('nkm,nm->nk', D, p) - y0*np.einsum('nkm,nm->nk', D, q)
            Fdd = y1*np.einsum('nkm,nm->nk', D2, p) - y0*np.einsum('nkm,nm->nk', D2, q)
            R = np.concatenate([F, Fd, (x @ L - 1)[:, None]], 1)
            J = np.zeros((N, 25, 25), complex)
            J[:, :12, :8] = y1[:, None]*V; J[:, :12, 8:16] = -y0[:, None]*V
            J[:, 12:24, :8] = y1[:, None]*D; J[:, 12:24, 8:16] = -y0[:, None]*D
            J[:, 24, :16] = L
            for k in range(3, 12):
                J[:, k, 16+k-3] = Fd[:, k]
                J[:, 12+k, 16+k-3] = Fdd[:, k]
            try:
                dx = np.linalg.solve(J, R[:, :, None])[:, :, 0]
            except np.linalg.LinAlgError:
                dx = np.array([np.linalg.lstsq(J[i], R[i], rcond=None)[0]
                               for i in range(N)])
            nrm = np.linalg.norm(dx, axis=1)
            step = np.minimum(1, 2/np.maximum(nrm, 1e-300))[:, None]
            x = x - step*dx[:, :16]
            c[:, 3:] = c[:, 3:] - step*dx[:, 16:]
            bad = ~np.isfinite(x).all(1) | ~np.isfinite(c).all(1)
            x[bad] = 1; c[bad, 3:] = 1
        V, D, D2 = mats(c)
        p, q = x[:, :8], x[:, 8:]
        F = y1*np.einsum('nkm,nm->nk', V, p) - y0*np.einsum('nkm,nm->nk', V, q)
        Fd = y1*np.einsum('nkm,nm->nk', D, p) - y0*np.einsum('nkm,nm->nk', D, q)
        res = np.linalg.norm(np.concatenate([F, Fd], 1), axis=1)
        scale = np.abs(x).max(axis=1)
        results.append((x, c, res/np.maximum(scale, 1e-300)))
        print(f'chunk {start}: conv {(res/np.maximum(scale,1e-300) < 1e-11).sum()}/{N}',
              flush=True)
    X = np.concatenate([r[0] for r in results])
    C = np.concatenate([r[1] for r in results])
    res = np.concatenate([r[2] for r in results])
    return X, C, res, ys

def canonical_theta(p, q):
    """p,q low->high degree 7. Return (a1,a0,b1,b0,a2,b2) canonical or None."""
    # fibre over i: P-iQ roots, cluster double roots
    def fibre(zeta):
        f = (p - zeta*q)[::-1]
        f = np.trim_zeros(np.where(np.abs(f) < 1e-10*np.abs(f).max(), 0, f), 'f')
        r = list(np.roots(f)) if len(f) > 1 else []
        # add roots at infinity
        r += [None]*(7-len(r))
        # cluster pairs
        used = [False]*len(r); dbl = []; odd = []
        for i in range(len(r)):
            if used[i]:
                continue
            if r[i] is None:
                # pair infinities
                j = next((j for j in range(len(r)) if j != i and not used[j]
                          and r[j] is None), None)
                if j is not None:
                    used[i] = used[j] = True; dbl.append(None)
                else:
                    used[i] = True; odd.append(None)
                continue
            near = [j for j in range(len(r)) if j != i and not used[j]
                    and r[j] is not None and abs(r[i]-r[j]) < 1e-4*(1+abs(r[i]))]
            if near:
                j = near[0]; used[i] = used[j] = True
                dbl.append((r[i]+r[j])/2)
            else:
                used[i] = True; odd.append(r[i])
        return odd, dbl
    odd_i, dbl_i = fibre(1j)
    odd_mi, dbl_mi = fibre(-1j)
    if len(odd_i) != 1 or len(dbl_i) != 3 or len(odd_mi) != 1 or len(dbl_mi) != 3:
        return None
    alpha, beta = odd_i[0], odd_mi[0]
    # y=(x-alpha)/(x-beta); images of dbl points
    def img(z):
        if z is None:
            return 1+0j
        if beta is None:
            return z - alpha
        if alpha is None:
            return 1/(z-beta) if z is not None else 0j
        return (z-alpha)/(z-beta)
    # alpha/beta None cases: adjust formula via homogeneous Mobius
    def mob(z):
        # send alpha->0, beta->inf
        a = (1+0j, 0j) if alpha is None else (alpha, 1+0j)
        b = (1+0j, 0j) if beta is None else (beta, 1+0j)
        zz = (1+0j, 0j) if z is None else (z, 1+0j)
        num = zz[0]*a[1] - zz[1]*a[0]
        den = zz[0]*b[1] - zz[1]*b[0]
        return num/den if den != 0 else None
    Nr = [mob(z) for z in dbl_i]
    Dr = [mob(z) for z in dbl_mi]
    if any(v is None for v in Nr+Dr):
        return None
    # C: t=(f-i)/(f+i), y as above; evaluate at generic x
    for xv in [0.37+0.21j, -0.53+0.11j, 0.91-0.37j]:
        pv = np.polyval(p[::-1], xv); qv = np.polyval(q[::-1], xv)
        if abs(qv) < 1e-8:
            continue
        f = pv/qv
        t = (f-1j)/(f+1j)
        yv = mob(xv)
        N1 = np.prod([yv-r for r in Nr]); D1 = np.prod([yv-r for r in Dr])
        if abs(yv) < 1e-8 or abs(D1) < 1e-12:
            continue
        C = t/(yv*N1**2/D1**2)
        break
    else:
        return None
    # Nk roots = Nr/C? z=C*y, y=root => z=C*root. Wait earlier: scale z=C*y,
    # t = C*y*N1(y)^2/D1(y)^2; y=z/C, N1(z/C)=C^-3 prod(z-C*r)
    # t = z * prod(z-C*r)^2/prod(z-C*s)^2.  Nk roots = C*Nr.
    Nk = [C*r for r in Nr]; Dk = [C*r for r in Dr]
    def coeffs(roots):
        # monic cubic x^3+c2 x^2+c1 x+c0
        c2 = -sum(roots)
        c1 = roots[0]*roots[1] + roots[0]*roots[2] + roots[1]*roots[2]
        c0 = -roots[0]*roots[1]*roots[2]
        return c2, c1, c0
    a2, a1, a0 = coeffs(Nk)
    b2, b1, b0 = coeffs(Dk)
    return a2, a1, a0, b2, b1, b0

def analyse_all(X, C, res, type_digits):
    prof = [int(c) for c in type_digits]
    ok = res < 1e-11
    print(f'converged {ok.sum()}/{len(res)}')
    legs = []
    for x in X[ok]:
        p, q = x[:8], x[8:]
        if abs(p[7]) + abs(q[7]) < 1e-8*np.abs(x).max():
            continue
        th = canonical_theta(p, q)
        if th is None:
            continue
        a2, a1, a0, b2, b1, b0 = th
        if min(abs(a0), abs(b0)) < 1e-6:
            continue
        legs.append(th)
    print(f'canonical legs {len(legs)}')
    return np.array(legs)

def dedup_theta(legs, idx=1, tol=1e-6):
    if len(legs) == 0:
        return legs
    th = legs[:, idx]
    kept = []
    for i in range(len(legs)):
        if all(abs(th[i]-th[k]) > tol for k in kept):
            kept.append(i)
    print(f'distinct theta idx{idx}: {len(kept)}')
    return legs[kept]

if __name__ == '__main__':
    type_digits, nstart, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    X, C, res, ys = solve_batch(type_digits, nstart, seed)
    legs = analyse_all(X, C, res, type_digits)
    np.save(f'covers_{type_digits}_seed{seed}.npy', legs)
    for idx in [1, 2]:
        d = dedup_theta(legs, idx)
        print('sample', d[:4, idx])
