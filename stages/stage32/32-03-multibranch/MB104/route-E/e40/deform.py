"""E40: follow a slack-0 cover p = P/Q of degree n over B = {0, inf, 1, -1, i, -i} while the base moves.

Base family (3 complex parameters, Mobius gauge on the base fixed by 0, inf, 1):
    b(delta) = [0, inf, 1, -1 + d1, i + d2, -i + d3]
The cover keeps its ramification pattern: every double point v over b_k stays a double point over b_k(delta).
Unknowns: coefficients of P, Q (homogeneous of degree n) and the double points; equations P(v) - b Q(v) = 0,
P'(v) - b Q'(v) = 0 (Q(v) = Q'(v) = 0 over inf).  The system has a 4-dim gauge (scale of (P,Q), Mobius of the
source); Newton steps use the minimum-norm least-squares solution, so the gauge drifts but nothing we measure
depends on it (we only use cross-ratios of cone points).

Cone points (local degree 1) over b_k are the simple roots of P - b_k Q; they are followed by continuation
(nearest point, small steps).  All arithmetic in mpmath (dps set by caller) so clustered covers (trap A/C) are safe.
"""
import mpmath as mp

BASE0 = [mp.mpc(0), None, mp.mpc(1), mp.mpc(-1), mp.mpc(0, 1), mp.mpc(0, -1)]   # None = inf; order = common.BP


def base(delta):
    d1, d2, d3 = delta
    return [mp.mpc(0), None, mp.mpc(1), mp.mpc(-1) + d1, mp.mpc(0, 1) + d2, mp.mpc(0, -1) + d3]


def peval(c, z):          # c low->high
    r = mp.mpc(0)
    for a in reversed(c):
        r = r * z + a
    return r


def dpeval(c, z):
    r = mp.mpc(0)
    n = len(c) - 1
    for m in range(n, 0, -1):
        r = r * z + m * c[m]
    return r


class Cover:
    """P, Q: lists of n+1 mpc (low->high).  dbl: list of (k, v) double points.  cone: list of (k, z) cone points.
    No special point may sit at z = inf (call normalise() first)."""

    def __init__(self, P, Q, dbl, cone):
        self.P, self.Q, self.dbl, self.cone = list(P), list(Q), list(dbl), list(cone)
        self.n = len(P) - 1

    def residual(self, b, P=None, Q=None, dbl=None):
        P = self.P if P is None else P
        Q = self.Q if Q is None else Q
        dbl = self.dbl if dbl is None else dbl
        out = []
        for k, v in dbl:
            if b[k] is None:
                out += [peval(Q, v), dpeval(Q, v)]
            else:
                out += [peval(P, v) - b[k] * peval(Q, v), dpeval(P, v) - b[k] * dpeval(Q, v)]
        return out

    def newton(self, b, tol=None, maxit=40):
        n = self.n
        tol = tol or mp.mpf(10) ** (-(mp.mp.dps - 8))
        P, Q, dbl = list(self.P), list(self.Q), list(self.dbl)
        for it in range(maxit):
            F = self.residual(b, P, Q, dbl)
            nf = max(abs(x) for x in F)
            if nf < tol:
                break
            # Jacobian (rows: equations, cols: P0..Pn, Q0..Qn, v_1..v_m)
            m = len(dbl)
            J = mp.zeros(2 * m, 2 * n + 2 + m)
            for r, (k, v) in enumerate(dbl):
                bk = b[k]
                for c in range(n + 1):
                    vc = v ** c
                    dvc = c * v ** (c - 1) if c > 0 else 0
                    if bk is None:
                        J[2 * r, n + 1 + c] = vc
                        J[2 * r + 1, n + 1 + c] = dvc
                    else:
                        J[2 * r, c] = vc
                        J[2 * r, n + 1 + c] = -bk * vc
                        J[2 * r + 1, c] = dvc
                        J[2 * r + 1, n + 1 + c] = -bk * dvc
                # d/dv
                if bk is None:
                    J[2 * r, 2 * n + 2 + r] = dpeval(Q, v)
                    J[2 * r + 1, 2 * n + 2 + r] = sum(c * (c - 1) * Q[c] * v ** (c - 2) for c in range(2, n + 1))
                else:
                    J[2 * r, 2 * n + 2 + r] = dpeval(P, v) - bk * dpeval(Q, v)
                    J[2 * r + 1, 2 * n + 2 + r] = sum(c * (c - 1) * (P[c] - bk * Q[c]) * v ** (c - 2) for c in range(2, n + 1))
            # minimum-norm step: dx = J^H (J J^H)^{-1} F
            JH = J.H
            y = mp.lu_solve(J * JH, mp.matrix(F))
            dx = JH * y
            for c in range(n + 1):
                P[c] -= dx[c]
                Q[c] -= dx[n + 1 + c]
            dbl = [(k, v - dx[2 * n + 2 + r]) for r, (k, v) in enumerate(dbl)]
        else:
            raise RuntimeError('newton did not converge: %s' % mp.nstr(nf, 5))
        return P, Q, dbl, it

    def cones_at(self, b, P, Q, dbl, prev):
        """simple roots of P - b_k Q, matched to the previous cone list by nearest point."""
        n = self.n
        roots = {}
        for k in range(6):
            if b[k] is None:
                poly = Q
            else:
                poly = [P[c] - b[k] * Q[c] for c in range(n + 1)]
            rs = mp.polyroots(list(reversed(poly)), maxsteps=200, extraprec=mp.mp.dps * 3)
            dv = [v for kk, v in dbl if kk == k]
            simple = []
            pool = list(rs)
            for v in dv:          # remove the double roots (two nearest roots)
                pool.sort(key=lambda z: abs(z - v))
                pool = pool[2:]
            roots[k] = pool
        out = []
        used = {k: set() for k in range(6)}
        for k, z in prev:
            cand = [(abs(w - z), i) for i, w in enumerate(roots[k]) if i not in used[k]]
            d, i = min(cand)
            used[k].add(i)
            out.append((k, roots[k][i]))
        return out

    def follow(self, delta, steps=1):
        """return (P, Q, dbl, cone) at base(delta), continuing linearly from delta = 0 in `steps` steps."""
        P, Q, dbl, cone = self.P, self.Q, self.dbl, self.cone
        for s in range(1, steps + 1):
            t = mp.mpf(s) / steps
            b = base([t * d for d in delta])
            c = Cover(P, Q, dbl, cone)
            P, Q, dbl, _ = c.newton(b)
            cone = c.cones_at(b, P, Q, dbl, cone)
        return P, Q, dbl, cone


def cr(a, b, c, d):
    return ((a - c) * (b - d)) / ((a - d) * (b - c))


def mob_from(M, z):
    return (M[0][0] * z + M[0][1]) / (M[1][0] * z + M[1][1])
