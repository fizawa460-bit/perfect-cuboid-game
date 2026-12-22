#!/usr/bin/env python3
"""Action of the full type-preserving base-symmetry group (order 4, from
check_octahedral_stabilizers.py) on 4 legs of the 030333 block of 8 covers
(the other 4 follow by Galois transitivity + commutation, see record).

Leg form (t-coordinate, t=(f-i)/(f+i)): t(z) = z N^2/D^2, N,D monic cubic.
Prof in t: m=3 at t in {0,inf,1,i} (f = i,-i,inf,-1), m=0 at t=-1,-i.
Equations: zN^2-D^2 = (z-u)U^2 and zN^2-iD^2 = (z-v)V^2 (U,V monic cubic),
14 unknowns, 14 coefficient equations.  Batched Newton (analytic Jacobian
via sympy) from random starts; degenerate component N=D and other
degeneracies excluded by saturation filters (separability, Res(N,D)!=0,
u not in U, v not in V, fibres over t=-1,-i unramified).
For each nonidentity psi (in f), phi = induced map in t, t' = phi o t is
renormalised to leg form and identified among the found legs and
against the w0 polynomial roots (a0 values of the block).
"""
import itertools
import numpy as np
import sympy as sp

rng = np.random.default_rng(20261222)
I = 1j
z = sp.Symbol('z')
a2,a1,a0,b2,b1,b0,u,U2,U1,U0,v,V2,V1,V0 = sp.symbols('a2 a1 a0 b2 b1 b0 u U2 U1 U0 v V2 V1 V0')
W = [a2,a1,a0,b2,b1,b0,u,U2,U1,U0,v,V2,V1,V0]
N = z**3+a2*z**2+a1*z+a0; D = z**3+b2*z**2+b1*z+b0
U = z**3+U2*z**2+U1*z+U0; V = z**3+V2*z**2+V1*z+V0
eqs = []
for P, R in [(z*N**2-D**2, (z-u)*U**2), (z*N**2-sp.I*D**2, (z-v)*V**2)]:
    diff = sp.expand(P-R)
    eqs += [diff.coeff(z,k) for k in range(6,-1,-1)]
assert len(eqs)==14
F = sp.lambdify(W, eqs, 'numpy')
JAC = sp.lambdify(W, list(sp.Matrix(eqs).jacobian(W)), 'numpy')
def equations(w):
    return np.array(F(*w), complex).ravel()
def equations_batch(Wb):
    return np.array(F(*[Wb[:,j] for j in range(14)]), complex).T  # (n,14)?? check
# lambdify with array args: each eq returns array(n,); np.array -> (14,n)
def Fbatch(Wb):
    n=len(Wb)
    return np.array([np.broadcast_to(np.asarray(e,complex),(n,)) for e in F(*[Wb[:,j] for j in range(14)])]).T
def Jbatch(Wb):
    n=len(Wb)
    J = np.array([np.broadcast_to(np.asarray(e,complex),(n,)) for e in JAC(*[Wb[:,j] for j in range(14)])])  # (196,n)
    return J.T.reshape(-1,14,14)

sols=[]
for batch in range(60):
    n=4000
    scale=[1.0,0.3,0.1,0.5][batch%4]
    Wb = scale*(rng.normal(size=(n,14)) + 1j*rng.normal(size=(n,14)))
    for it in range(80):
        f = Fbatch(Wb); fn=np.max(np.abs(f),axis=1)
        if np.max(fn)<1e-14: break
        try:
            dw = np.linalg.solve(Jbatch(Wb), f[:,:,None])[:,:,0]
        except np.linalg.LinAlgError:
            break
        # per-row damping: accept largest step in {1,.5,.25,.125} reducing residual
        accepted=np.zeros(n,bool); Wnew=Wb.copy()
        for step in (1.0,0.5,0.25,0.125,0.0625):
            trial=Wb-step*dw
            tn=np.max(np.abs(Fbatch(trial)),axis=1)
            take=(~accepted)&(tn<fn)
            Wnew[take]=trial[take]; accepted|=take
        Wb=Wnew
        bad = ~np.isfinite(Wb).all(1) | (np.max(np.abs(Wb),axis=1)>1e6)
        if bad.any():
            Wb[bad]=scale*(rng.normal(size=(bad.sum(),14))+1j*rng.normal(size=(bad.sum(),14)))
    f=Fbatch(Wb)
    cand=[Wb[i] for i in range(n) if np.max(np.abs(f[i]))<1e-11]
    for w in cand:
        if min(abs(w[2]),abs(w[5]))<1e-6: continue
        Np=np.array([1,w[0],w[1],w[2]]); Dp=np.array([1,w[3],w[4],w[5]])
        Up=np.array([1,w[7],w[8],w[9]]); Vp=np.array([1,w[11],w[12],w[13]])
        def sep(P):
            r=np.roots(P); return min(abs(r[i]-r[j]) for i,j in itertools.combinations(range(3),2))
        if min(sep(Np),sep(Dp),sep(Up),sep(Vp))<1e-4: continue
        if min(abs(np.roots(Np)[:,None]-np.roots(Dp)[None,:]).ravel())<1e-4: continue
        if min(abs(np.roots(Up)-w[6]))<1e-4 or min(abs(np.roots(Vp)-w[10]))<1e-4: continue
        bad=False
        for alpha in (-1,-1j):
            Nl=np.array([w[2],w[1],w[0],1],complex); Dl=np.array([w[5],w[4],w[3],1],complex)
            P=np.concatenate([[0],np.convolve(Nl,Nl)]).astype(complex); P[:7]-=alpha*np.convolve(Dl,Dl)
            r=np.roots(P[::-1])
            if min(abs(r[i]-r[j]) for i,j in itertools.combinations(range(7),2))<1e-5: bad=True
        if bad: continue
        if all(np.max(np.abs(w-s))>1e-6 for s in sols):
            sols.append(w)
            print(f'solution {len(sols)}: a=({w[0]:.6f},{w[1]:.6f},{w[2]:.6f}) '
                  f'b=({w[3]:.6f},{w[4]:.6f},{w[5]:.6f}) u={w[6]:.6f} v={w[10]:.6f}', flush=True)
    print(f'batch {batch} scale={scale}: sols={len(sols)}', flush=True)
    if len(sols)>=4: break
print(f'distinct solutions found: {len(sols)}')
assert len(sols)==4
sep=min(np.max(np.abs(sols[i]-sols[j])) for i,j in itertools.combinations(range(len(sols)),2))
res=max(np.max(np.abs(equations(s))) for s in sols)
print(f'max residual {res:.3e}, min pairwise separation {sep:.3e}')
assert res<1e-11 and sep>1e-4

# prof gate: fibres over t=1,i are (z-u)U^2,(z-v)V^2 by construction;
# check U,V separable, u not a root of U, v not of V, a0*b0 != 0,
# and fibres over t=-1,-i unramified (discriminant != 0).
for w in sols:
    a2, a1, a0, b2, b1, b0, u, U2, U1, U0, v, V2, V1, V0 = w
    U = np.array([1, U2, U1, U0]); V = np.array([1, V2, V1, V0])
    for P, s in [(U, u), (V, v)]:
        r = np.roots(P)
        assert min(abs(r[i]-r[j]) for i, j in itertools.combinations(range(3), 2)) > 1e-6
        assert min(abs(r - s)) > 1e-6
    N = np.array([a0, a1, a2, 1], complex); D = np.array([b0, b1, b2, 1], complex)
    for alpha in (-1, -I):
        P = np.concatenate([[0], np.convolve(N, N)]).astype(complex)
        P[:7] -= alpha * np.convolve(D, D)
        r = np.roots(P[::-1])
        assert min(abs(r[i]-r[j]) for i, j in itertools.combinations(range(7), 2)) > 1e-6

# psi maps in f (full stabiliser, from check_octahedral_stabilizers.py output):
# sigma: (1-x)/(1+x); psi2, psi3: the two branch-set maps.
PSIS = {
    'sigma': (-0.5, 0.5, 0.5, 0.5),
    'psi2': (0.25-0.25j, 0.75-0.25j, -0.25-0.25j, -0.25+0.25j),
    'psi3': (-0.5, -1+0.5j, -0.5j, 0.5),
}
def mob(m, z):
    a, b, c, d = m
    if z is None:  # inf
        return None if c == 0 else a/c
    den = c*z + d
    return None if abs(den) < 1e-14 else (a*z+b)/den
def mob_inv(m):
    a, b, c, d = m; return (d, -b, -c, a)
def compose(m2, m1):
    a2, b2, c2, d2 = m2; a1, b1, c1, d1 = m1
    return (a2*a1+b2*c1, a2*b1+b2*d1, c2*a1+d2*c1, c2*b1+d2*d1)
# t = (f-i)/(f+i); f = i(1+t)/(1-t)
T_OF_F = (1, -I, 1, I); F_OF_T = (I, I, -1, 1)
for name, psi in PSIS.items():
    phi = compose(T_OF_F, compose(psi, F_OF_T))
    phi_inv = mob_inv(phi)
    print(f'\n{name}: phi in t = {tuple(np.round(phi,6))}')
    # alpha values with m=3 in t: 0,inf,1,i ; simple/double roots per fibre
    def fibre(w, alpha):
        """(simple root, [double roots]) of t(z)=alpha; None = inf."""
        a2, a1, a0, b2, b1, b0, u, U2, U1, U0, v, V2, V1, V0 = w
        if alpha is not None and abs(alpha) < 1e-12:
            return 0.0, list(np.roots([1, a2, a1, a0]))
        if alpha is None:
            return None, list(np.roots([1, b2, b1, b0]))
        if abs(alpha - 1) < 1e-12:
            return u, list(np.roots([1, U2, U1, U0]))
        if abs(alpha - I) < 1e-12:
            return v, list(np.roots([1, V2, V1, V0]))
        raise AssertionError(alpha)
    perm = []
    for w in sols:
        a0v = mob(phi_inv, 0.0); ainf = mob(phi_inv, None)
        s0, dbl0 = fibre(w, a0v); sinf, dblinf = fibre(w, ainf)
        def s_of(z):
            if z is None:
                return 1.0
            if sinf is None:
                return z - s0
            if s0 is None:
                return 1.0/(z - sinf)
            return (z - s0)/(z - sinf)
        sU = [s_of(r) for r in dbl0]; sV = [s_of(r) for r in dblinf]
        # const_s from a test point
        const = None
        for zt in [0.0, 1.0, -1.0, 2.0, None]:
            if zt is None:
                st = 1.0 if (s0 is not None and sinf is not None) else None
                tt = mob(phi, None)  # t(inf)=inf
            else:
                if (s0 is not None and abs(zt-s0) < 1e-9) or \
                   (sinf is not None and abs(zt-sinf) < 1e-9):
                    continue
                st = s_of(zt)
                a2, a1, a0, b2, b1, b0 = w[:6]
                N = zt**3 + a2*zt**2 + a1*zt + a0
                D = zt**3 + b2*zt**2 + b1*zt + b0
                if abs(D) < 1e-9:
                    continue
                tt = mob(phi, zt * N**2 / D**2)
            if st is None or tt is None or abs(st) < 1e-12 or abs(tt) < 1e-12:
                continue
            if min(abs(st-r) for r in sU+sV) < 1e-9:
                continue
            const = tt / (st * np.prod([(st-r)**2 for r in sU])
                          / np.prod([(st-r)**2 for r in sV]))
            break
        assert const is not None
        k = const
        Nr = [k*r for r in sU]; Dr = [k*r for r in sV]
        def coeffs(roots):
            c2 = -sum(roots)
            c1 = roots[0]*roots[1] + roots[0]*roots[2] + roots[1]*roots[2]
            c0 = -roots[0]*roots[1]*roots[2]
            return c2, c1, c0
        na2, na1, na0 = coeffs(Nr); nb2, nb1, nb0 = coeffs(Dr)
        # u', v': simple roots over t'=1, t'=i
        s1, dbl1 = fibre(w, mob(phi_inv, 1.0))
        si, dbli = fibre(w, mob(phi_inv, I))
        nu = k * s_of(s1); nv = k * s_of(si)
        nU = coeffs([k*s_of(r) for r in dbl1]); nV = coeffs([k*s_of(r) for r in dbli])
        new = np.array([na2, na1, na0, nb2, nb1, nb0, nu, *nU, nv, *nV])
        assert np.max(np.abs(equations(new))) < 1e-8, np.max(np.abs(equations(new)))
        dists = [np.max(np.abs(new - s)) for s in sols]
        j = int(np.argmin(dists))
        W0_ROOTS=[-0.08490738377870206+0.08490738377870206j,
                  -0.005882852352560847-0.00727591602784032j,
                  -1.798276225095454e-10-3.2540883306545796e-10j,
                  3.2540883306545796e-10+1.798276225095454e-10j,
                  0.0007693054423186219-0.0012720473854380264j,
                  0.0012720473854380264-0.0007693054423186219j,
                  0.00727591602784032+0.005882852352560847j,
                  0.5812647205661531-0.5812647205661531j]
        rd=min(abs(new[2]-r) for r in W0_ROOTS)
        print(f'  leg a0={w[2]:.6f} -> new a0={new[2]:.6f}, '
              f'dist to nearest found leg {dists[j]:.3e} (leg {j}), '
              f'dist to nearest w0 root {rd:.3e}')
        perm.append(j if dists[j]<1e-6 else -1)
    print(f'{name} permutation of found legs: {perm}')
    fixed = sum(1 for i, j in enumerate(perm) if i == j)
    cycles = []
    seen = [False]*len(perm)
    for i in range(len(perm)):
        if not seen[i]:
            cyc = []; j = i
            while not seen[j]:
                seen[j] = True; cyc.append(j); j = perm[j]
            cycles.append(cyc)
    print(f'{name}: fixed {fixed}, cycles {cycles}')
print('\nOK')
