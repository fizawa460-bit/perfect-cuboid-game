#!/usr/bin/env python3
"""Own numeric solver: canonical leg system f=x*N^2/D^2, N,D monic cubic.

Unknowns a2,a1,a0,b2,b1,b0 and critical points w_j grouped by canonical
critical value zeta in {1,-1,-i,i} with prof from type digits
(prof over B=[0,inf,1,-1,i,-i]; canonical values: 1<-inf, -1<-0,
-i<-1, i<--1).  Equations P_zeta(w)=0, P_zeta'(w)=0, P_zeta=x*N^2-zeta*D^2.
Batched damped Newton from random starts (numpy), analytic Jacobian.
Dedup by theta=a1 (w2 coordinate) or a0 (w0).
"""
import sys
import numpy as np

def groups(type_digits):
    p0, pinf, p1, pm1, pi, pmi = [int(c) for c in type_digits]
    assert pi == 3 and pmi == 3
    out = []
    for zeta, prof in [(1+0j, pinf), (-1+0j, p0), (-1j, p1), (1j, pm1)]:
        out += [zeta] * prof
    assert len(out) == 6
    return out

def solve_batch(type_digits, nstart, seed=1, iters=160, scale=1.0):
    rng = np.random.default_rng(seed)
    zetas = np.array(groups(type_digits))
    # X: (N,12) a2 a1 a0 b2 b1 b0 w0..w5
    X = (rng.normal(size=(nstart, 12)) + 1j*rng.normal(size=(nstart, 12))) * scale
    for it in range(iters):
        a2, a1, a0, b2, b1, b0 = [X[:, k] for k in range(6)]
        w = X[:, 6:]                      # (N,6)
        z = zetas[None, :]
        N = w**3 + a2[:, None]*w**2 + a1[:, None]*w + a0[:, None]
        D = w**3 + b2[:, None]*w**2 + b1[:, None]*w + b0[:, None]
        Np = 3*w**2 + 2*a2[:, None]*w + a1[:, None]
        Dp = 3*w**2 + 2*b2[:, None]*w + b1[:, None]
        F1 = w*N**2 - z*D**2
        F2 = N**2 + 2*w*N*Np - 2*z*D*Dp
        F = np.concatenate([F1, F2], axis=1)          # (N,12)
        res = np.linalg.norm(F, axis=1)
        if it % 20 == 0 or it == iters-1:
            print(f'iter {it} median res {np.median(res):.3e} '
                  f'conv {(res < 1e-10).sum()}/{nstart}', flush=True)
        # Jacobian (N,12,12): rows F1_j, F2_j; cols a2,a1,a0,b2,b1,b0,w_k
        Nn = X.shape[0]
        J = np.zeros((Nn, 12, 12), complex)
        # dN/da = [w^2,w,1], dD/db=[w^2,w,1], dNp/da=[2w,1,0], dDp/db=[2w,1,0]
        dN = np.stack([w**2, w, np.ones_like(w)], axis=2)      # (N,6,3)
        dNp = np.stack([2*w, np.ones_like(w), np.zeros_like(w)], axis=2)
        # F1: d/da = 2wN dN ; d/db = -2zD dD(=dN shape)
        J[:, :6, :3] = (2*w*N)[:, :, None] * dN
        J[:, :6, 3:6] = (-2*z*D)[:, :, None] * dN
        # F2: d/da = 2N dN + 2w(dN*Np + N*dNp); d/db = -2z(dD*Dp + D*dDp)
        J[:, 6:, :3] = 2*N[:, :, None]*dN + 2*w[:, :, None]*(dN*Np[:, :, None] + N[:, :, None]*dNp)
        J[:, 6:, 3:6] = -2*z[:, :, None]*(dN*Dp[:, :, None] + D[:, :, None]*dNp)
        # d/dw_k diagonal
        dF1dw = N**2 + 2*w*N*Np - 2*z*D*Dp
        Npp = 6*w + 2*a2[:, None]
        Dpp = 6*w + 2*b2[:, None]
        dF2dw = (2*N*Np + 2*N*Np + 2*w*(Np**2 + N*Npp)
                 - 2*z*(Dp**2 + D*Dpp))
        idx = np.arange(6)
        J[:, idx, 6+idx] = dF1dw
        J[:, 6+idx, 6+idx] = dF2dw
        try:
            dx = np.linalg.solve(J, F[:, :, None])[:, :, 0]
        except np.linalg.LinAlgError:
            dx = np.array([np.linalg.lstsq(J[i], F[i], rcond=None)[0]
                           for i in range(Nn)])
        nrm = np.linalg.norm(dx, axis=1)
        step = np.minimum(1.0, 2.0/np.maximum(nrm, 1e-300))[:, None]
        X = X - step*dx
        bad = ~np.isfinite(X).all(axis=1)
        if bad.any():
            X[bad] = (rng.normal(size=(bad.sum(), 12))
                      + 1j*rng.normal(size=(bad.sum(), 12))) * scale
    # final residual
    a2, a1, a0, b2, b1, b0 = [X[:, k] for k in range(6)]
    w = X[:, 6:]; z = zetas[None, :]
    N = w**3 + a2[:, None]*w**2 + a1[:, None]*w + a0[:, None]
    D = w**3 + b2[:, None]*w**2 + b1[:, None]*w + b0[:, None]
    Np = 3*w**2 + 2*a2[:, None]*w + a1[:, None]
    Dp = 3*w**2 + 2*b2[:, None]*w + b1[:, None]
    F = np.concatenate([w*N**2 - z*D**2,
                        N**2 + 2*w*N*Np - 2*z*D*Dp], axis=1)
    res = np.linalg.norm(F, axis=1)
    return X, res

def dedup(X, res, theta_idx=1, tol=1e-6, type_digits=None):
    ok = X[res < 1e-12]
    print(f'converged {len(ok)}')
    def keep(row):
        a2, a1, a0, b2, b1, b0 = row[:6]
        w = row[6:]
        if abs(a0) < 1e-4 or abs(b0) < 1e-4:
            return False
        Nc = [1, a2, a1, a0]; Dc = [1, b2, b1, b0]
        rn = np.roots(Nc); rd = np.roots(Dc)
        scale = max(1.0, np.abs(row[:6]).max())
        if min(abs(rn[i]-rn[j]) for i in range(3) for j in range(i)) < 1e-4:
            return False
        if min(abs(rd[i]-rd[j]) for i in range(3) for j in range(i)) < 1e-4:
            return False
        if min(abs(rn[i]-rd[j]) for i in range(3) for j in range(3)) < 1e-4:
            return False
        if min(abs(w[i]-w[j]) for i in range(6) for j in range(i)) < 1e-4:
            return False
        if min(abs(np.polyval(Dc, wi)) for wi in w) < 1e-6*scale**3:
            return False
        if min(abs(wi) for wi in w) < 1e-4:
            return False
        return True
    ok = np.array([r for r in ok if keep(r)]) if len(ok) else ok
    print(f'after degeneracy filter {len(ok)}')
    thetas = ok[:, theta_idx]
    order = np.argsort(thetas.real + 1j*thetas.imag)
    kept = []
    for i in order:
        if all(abs(thetas[i] - thetas[k]) > tol for k in kept):
            kept.append(i)
    print(f'distinct theta (idx {theta_idx}) {len(kept)}')
    return ok[kept]

if __name__ == '__main__':
    type_digits = sys.argv[1]
    nstart = int(sys.argv[2])
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    theta_idx = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    X, res = solve_batch(type_digits, nstart, seed)
    legs = dedup(X, res, theta_idx)
    np.save(f'legs_{type_digits}_seed{seed}.npy', legs)
    print('theta sample', legs[:5, theta_idx])
