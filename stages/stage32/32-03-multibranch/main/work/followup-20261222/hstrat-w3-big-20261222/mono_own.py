#!/usr/bin/env python3
"""Own monodromy cover finder (degree 7), written from the mathematical
description in the records (seed by moving critical values one at a time,
then random triangle loops of branch points, tracking all known covers).

Parametrisation: P,Q degree-7 coefficients (low->high), 12 critical points
(first 3 fixed), random linear normalisation.  Equations for crit k with
homogeneous branch value W_k=(w0,w1): w1*P(c)-w0*Q(c)=0 and derivative.
Dedup by canonical theta (a1, or a0 for 030333 gate).
"""
import sys, time, os
from multiprocessing import Pool
import numpy as np
from numeric_covers import canonical_theta, BP

NDEG = 7
K = 12
M = 16 + 9

class System:
    def __init__(self, ys, fixed, L):
        self.ys = np.array(ys)
        self.fixed = fixed
        self.L = L
        self.mm = np.arange(8)
    def unpack(self, u):
        c = np.empty((len(u), K), complex)
        c[:, :3] = self.fixed
        c[:, 3:] = u[:, 16:]
        return u[:, :8], u[:, 8:16], c
    def FJ(self, u, W, dW=None):
        """u (N,M); W (N,K,2) homogeneous branch values per crit point."""
        p, q, c = self.unpack(u)
        y0, y1 = W[:, :, 0], W[:, :, 1]
        mm = self.mm
        V = c[:, :, None] ** mm
        D = np.zeros_like(V); D[:, :, 1:] = mm[1:] * c[:, :, None] ** (mm[1:] - 1)
        D2 = np.zeros_like(V); D2[:, :, 2:] = mm[2:] * (mm[2:] - 1) * c[:, :, None] ** (mm[2:] - 2)
        Pv = np.einsum('nkm,nm->nk', V, p); Qv = np.einsum('nkm,nm->nk', V, q)
        Pd = np.einsum('nkm,nm->nk', D, p); Qd = np.einsum('nkm,nm->nk', D, q)
        Pdd = np.einsum('nkm,nm->nk', D2, p); Qdd = np.einsum('nkm,nm->nk', D2, q)
        F = np.concatenate([y1*Pv - y0*Qv, y1*Pd - y0*Qd,
                            (u[:, :16] @ self.L - 1)[:, None]], 1)
        J = np.zeros((len(u), M, M), complex)
        J[:, :K, :8] = y1[:, :, None] * V; J[:, :K, 8:16] = -y0[:, :, None] * V
        J[:, K:2*K, :8] = y1[:, :, None] * D; J[:, K:2*K, 8:16] = -y0[:, :, None] * D
        J[:, 2*K, :16] = self.L
        k = np.arange(3, K)
        J[:, k, 16+k-3] = (y1*Pd - y0*Qd)[:, 3:]
        J[:, K+k, 16+k-3] = (y1*Pdd - y0*Qdd)[:, 3:]
        Fd = None
        if dW is not None:
            d0, d1 = dW[:, :, 0], dW[:, :, 1]
            Fd = np.concatenate([d1*Pv - d0*Qv, d1*Pd - d0*Qd,
                                 np.zeros((len(u), 1))], 1)
        return F, J, Fd

def track(S, u, Wa, Wb, h0=0.05, hmin=1e-8, dmax=1e-3):
    """Track u from branch values Wa to Wb (each (N,K,2) or broadcastable)."""
    u = u.copy(); N = len(u)
    Wa = np.broadcast_to(Wa, (N, K, 2)).copy()
    Wb = np.broadcast_to(Wb, (N, K, 2)).copy()
    s = np.zeros(N); h = np.full(N, h0)
    ok = np.ones(N, bool); done = np.zeros(N, bool)
    sc = lambda v: 1 + np.abs(v).max(1)
    steps = 0
    while True:
        A = np.nonzero(~done & ok)[0]
        if len(A) == 0:
            break
        steps += 1
        if steps > 4000:
            ok[A] = False; break
        ua, sa = u[A], s[A]
        ha = np.minimum(h[A], 1 - sa)
        dW = Wb[A] - Wa[A]
        def vel(uu, ss):
            WW = Wa[A] + ss[:, None, None] * dW
            _, J, Fd = S.FJ(uu, WW, dW)
            return -np.linalg.solve(J, Fd[:, :, None])[:, :, 0]
        try:
            k1 = vel(ua, sa); k2 = vel(ua + ha[:, None]/2*k1, sa + ha/2)
            k3 = vel(ua + ha[:, None]/2*k2, sa + ha/2)
            k4 = vel(ua + ha[:, None]*k3, sa + ha)
            up = ua + ha[:, None]/6 * (k1 + 2*k2 + 2*k3 + k4)
        except np.linalg.LinAlgError:
            up = ua.copy()
        s1 = sa + ha
        W1 = Wa[A] + s1[:, None, None] * dW
        good = np.isfinite(up).all(1)
        d_first = np.full(len(A), np.inf); nd = np.full(len(A), np.inf)
        for it in range(3):
            F, J, _ = S.FJ(up, W1)
            try:
                dx = np.linalg.solve(J, F[:, :, None])[:, :, 0]
            except np.linalg.LinAlgError:
                dx = np.full_like(up, np.nan)
            nd = np.linalg.norm(dx, axis=1) / sc(up)
            if it == 0:
                d_first = nd
            up = up - dx
        good &= np.isfinite(nd) & (nd < 1e-10 + 0.1*d_first) & (d_first < dmax)
        g, b = A[good], A[~good]
        u[g] = up[good]; s[g] = s1[good]
        h[g] = np.minimum(h[g]*1.8, 0.25)
        h[b] *= 0.5
        ok[b[h[b] < hmin]] = False
        done[g[s[g] >= 1 - 1e-14]] = True
    return u, ok, steps

def homB():
    return np.array([[z0, z1] for z0, z1 in BP], complex)

def mobius_poly(co, T):
    a_, b_, c_, d_ = T[0, 0], T[0, 1], T[1, 0], T[1, 1]
    out = np.zeros(8, complex)
    for k in range(8):
        term = np.array([1+0j])
        for _ in range(k):
            term = np.convolve(term, [b_, a_])
        for _ in range(7-k):
            term = np.convolve(term, [d_, c_])
        out += co[k] * term
    return out

def frame(z):
    Mt = np.array([[z[0], z[1]], [1, 1]], complex)
    lm = np.linalg.solve(Mt, np.array([z[2], 1]))
    return Mt * lm

def seed_one(prof, fixed, L, rng, starts=100):
    """Move critical values of a random map to B one at a time."""
    ys = [y for y in range(6) for _ in range(prof[y])]
    S = System(list(range(K)), fixed, L)
    B = homB()
    for st in range(starts):
        while True:
            p = rng.normal(size=8) + 1j*rng.normal(size=8)
            q = rng.normal(size=8) + 1j*rng.normal(size=8)
            W = np.polysub(np.polymul(np.polyder(p[::-1]), q[::-1]),
                           np.polymul(p[::-1], np.polyder(q[::-1])))
            W = np.trim_zeros(W, 'f')
            if len(W) != K + 1:
                continue
            cr = np.roots(W)
            if len(cr) == K:
                sep = np.abs(cr[:, None]-cr[None, :]) + np.eye(K)
                if sep.min() > 1e-3:
                    break
        T = frame(cr[:3]) @ np.linalg.inv(frame(fixed))
        P2, Q2 = mobius_poly(p, T), mobius_poly(q, T)
        x = np.concatenate([P2, Q2]); x = x / (x @ L)
        Ti = np.linalg.inv(T)
        cn = (Ti[0, 0]*cr + Ti[0, 1]) / (Ti[1, 0]*cr + Ti[1, 1])
        Wc = np.stack([np.polyval(P2[::-1], cn), np.polyval(Q2[::-1], cn)], -1)
        Wc = Wc / np.linalg.norm(Wc, axis=1)[:, None]
        u = np.concatenate([x, cn[3:]])
        assign = -np.ones(K, int)
        left = {y: prof[y] for y in range(6)}
        order = sorted([y for y in range(6) if left[y] > 0], key=lambda y: -left[y])
        if os.environ.get('SHUFFLE_ORDER'):
            rng.shuffle(order)
        ok_all = True
        while (assign < 0).any():
            y = next((y for y in order if left[y] > 0), None)
            free = np.nonzero(assign < 0)[0]
            if y is None:
                ok_all = False; break
            cand = []
            for k in free:
                Wb = Wc.copy()
                Wb[k] = B[y] * np.exp(2j*np.pi*rng.random())
                cand.append((k, Wb))
            Ua = np.repeat(u[None], len(cand), 0)
            Uend, ok, _st = track(S, Ua, np.repeat(Wc[None], len(cand), 0),
                                np.array([c[1] for c in cand]), h0=0.05)
            good = []
            for i in np.nonzero(ok)[0]:
                _, _, cc = S.unpack(Uend[i][None]); cc = cc[0]
                same = [cc[l] for l in np.nonzero(assign == y)[0]] + [cc[cand[i][0]]]
                dmin = min([abs(a-b) for a in same for b in same if a is not b] + [9])
                F, J, _ = S.FJ(Uend[i][None], cand[i][1][None])
                if dmin > 1e-4 and np.linalg.cond(J[0]) < 1e10:
                    good.append(i)
            if not good:
                ok_all = False; break
            i = good[rng.integers(len(good))]
            k = cand[i][0]
            u = Uend[i]; Wc = cand[i][1]; assign[k] = y; left[y] -= 1
        if not ok_all:
            print(f'  seed start {st} stuck', flush=True)
            continue
        # reorder crit points by assigned y to match System(ys)
        ordk = np.argsort(assign, kind='stable')
        _, _, cc = S.unpack(u[None]); cc = cc[0]
        return u, assign, cc
    return None

def to_system(u, assign, cc, S):
    """Re-express cover (crit points cc with values assign) in S parametrisation."""
    # order crits by y as in S.ys
    idx = []
    used = set()
    for y in S.ys:
        cand = [k for k in range(K) if assign[k] == y and k not in used]
        used.add(cand[0]); idx.append(cand[0])
    cs = cc[idx]
    if any(not np.isfinite(z) for z in cs):
        return None
    T = frame(cs[:3]) @ np.linalg.inv(frame(S.fixed))
    p, q = u[:8], u[8:16]
    P2, Q2 = mobius_poly(p, T), mobius_poly(q, T)
    xx = np.concatenate([P2, Q2]); xx = xx / (xx @ S.L)
    Ti = np.linalg.inv(T)
    cnew = (Ti[0, 0]*cs + Ti[0, 1]) / (Ti[1, 0]*cs + Ti[1, 1])
    uu = np.concatenate([xx, cnew[3:]])
    B0 = homB()[S.ys]
    for _ in range(8):
        F, J, _ = S.FJ(uu[None], B0[None])
        uu = uu - np.linalg.solve(J[0], F[0])
    F, _, _ = S.FJ(uu[None], B0[None])
    if np.linalg.norm(F) > 1e-9 * (1 + np.abs(uu).max()):
        return None
    return uu

def theta_of(S, u):
    p, q, cc = S.unpack(u[None])
    # crit separation
    if min(abs(cc[0][i]-cc[0][j]) for i in range(K) for j in range(i)) < 1e-5:
        return None
    th = canonical_theta(p[0], q[0])
    if th is None:
        return None
    # NOTE 022233: do NOT filter on min(|a0|,|b0|) (111333 trap: filter
    # discarded exactly the missing covers). Dedup by full legs vector.
    return th

_POOL = None
def _track_chunk(args):
    S, U, Wa, Wb, kw = args
    return track(S, U, Wa, Wb, **kw)
def track_par(S, U, Wa, Wb, **kw):
    global _POOL
    par = int(os.environ.get('PAR', '1'))
    if par <= 1 or len(U) < 48:
        return track(S, U, Wa, Wb, **kw)
    if _POOL is None:
        _POOL = Pool(par)
    chunks = np.array_split(np.arange(len(U)), par)
    args = [(S, U[c], Wa, Wb, kw) for c in chunks if len(c)]
    res = _POOL.map(_track_chunk, args)
    Uout = np.vstack([r[0] for r in res])
    ok = np.concatenate([r[1] for r in res])
    return Uout, ok, sum(r[2] for r in res)
def main():
    type_digits = sys.argv[1]
    target = int(sys.argv[2])
    theta_idx = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    maxloops = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    prof = [int(c) for c in type_digits]
    ys = [y for y in range(6) for _ in range(prof[y])]
    rng = np.random.default_rng(seed)
    fixed = np.array([0.31+0.17j, -0.52+0.44j, 0.13-0.61j])
    L = rng.normal(size=16) + 1j*rng.normal(size=16)
    S = System(ys, fixed, L)
    t0 = time.time()
    raw = seed_one(prof, fixed, L, rng)
    assert raw is not None, 'seed failed'
    u0, assign, cc = raw
    seed_u = to_system(u0, assign, cc, S)
    assert seed_u is not None, 'seed conversion failed'
    sols = []
    thetas = []
    sol_legs = []
    if os.environ.get('RESUME'):
        sols = list(np.load(f'mono_sols_{type_digits}.npy'))
        sol_legs = [theta_of(S, u) for u in sols]
        thetas = [th[theta_idx] for th in sol_legs]
        print(f'resumed {len(sols)} covers', flush=True)
    def accept(Us):
        new = 0
        Larr = np.array(sol_legs) if sol_legs else np.empty((0,6),complex)
        for u in Us:
            th = theta_of(S, u)
            if th is not None: th=np.array(th)
            if th is None:
                continue
            if len(Larr)==0 or np.linalg.norm(Larr-th,axis=1).min() > 1e-7:
                thetas.append(th[theta_idx]); sols.append(u); sol_legs.append(th); new += 1
                Larr = np.vstack([Larr, th]) if len(Larr) else th[None]
        return new
    if not sols:
        accept([seed_u])
    print(f'seed ok, covers {len(sols)} t={time.time()-t0:.1f}s', flush=True)
    B0 = homB()
    Wfull = B0[S.ys]
    for loop in range(maxloops):
        if len(sols) >= target:
            break
        def rnd():
            Wr = B0.copy()
            fin = [0, 2, 3, 4, 5]
            Wr[fin, 0] = B0[fin, 0] + float(os.environ.get('SCALE','2.0'))*(rng.normal(size=5) + 1j*rng.normal(size=5))
            return Wr
        B1, B2 = rnd(), rnd()
        U = np.array(sols); U0 = U.copy()
        okall = np.ones(len(U), bool)
        for Wa, Wb in [(Wfull, B1[S.ys]), (B1[S.ys], B2[S.ys]), (B2[S.ys], Wfull)]:
            U, ok, st = track_par(S, U, Wa, Wb)
            okall &= ok
        if (~okall).any():
            Uf = U0[~okall]; okf = np.ones(len(Uf), bool)
            for Wa, Wb in [(Wfull, B1[S.ys]), (B1[S.ys], B2[S.ys]), (B2[S.ys], Wfull)]:
                Uf, ok, st = track_par(S, Uf, Wa, Wb, h0=0.005, hmin=1e-9, dmax=1e-2)
                okf &= ok
            U[~okall] = Uf
            idx = np.nonzero(~okall)[0]; okall[idx[okf]] = True
        new = accept(list(U[okall]))
        np.save(f'mono_legs_{type_digits}.npy', np.array([theta_of(S, u) for u in sols]))
        np.save(f'mono_sols_{type_digits}.npy', np.array(sols))
        print(f'loop {loop}: tracked {len(U)} failed {(~okall).sum()} new {new} '
              f'covers {len(sols)}/{target} t={time.time()-t0:.1f}s', flush=True)
    legs = np.array([theta_of(S, u) for u in sols])
    np.save(f'mono_legs_{type_digits}.npy', legs)
    np.save(f'mono_sols_{type_digits}.npy', np.array(sols))
    print(f'done covers {len(sols)} time {time.time()-t0:.1f}s')
    print('theta sample', legs[:4, theta_idx] if len(legs) else None)

if __name__ == '__main__':
    main()
