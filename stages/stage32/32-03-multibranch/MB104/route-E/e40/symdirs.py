"""E40: tangent spaces (in the delta coordinates of deform.py) of the loci of base configurations that keep a symmetry.
For every non-trivial sigma in Aut(B) (24 Mobius maps permuting B, plus the 24 anti-holomorphic ones are irrelevant here
because delta enters holomorphically), the permutation pi of the 6 points is kept, and the locus
  Z_pi = { delta : some Mobius T has T(b_k(delta)) = b_pi(k)(delta) for all k }
is smooth through 0.  Its tangent space = kernel of the 3x3 derivative of the 3 conditions beyond the first three points.
Output: list of (pi, order, kernel basis (3 x d numpy array)).
"""
import itertools
import numpy as np
import mpmath as mp

mp.mp.dps = 40
B0 = [0, None, 1, -1, 1j, -1j]


def base(d):
    return [0, None, 1, -1 + d[0], 1j + d[1], -1j + d[2]]


def hom(z):
    return np.array([1, 0], complex) if z is None else np.array([z, 1], complex)


def mob_through(xs, ys):
    def frame(p):
        Mt = np.array([p[0], p[1]]).T
        lm = np.linalg.solve(Mt, p[2])
        return Mt * lm
    return frame(ys) @ np.linalg.inv(frame(xs))


def perms():
    """permutations pi of range(6) realised by a Mobius map preserving B0."""
    out = []
    P = [hom(z) for z in B0]
    for t in itertools.permutations(range(6), 3):
        T = mob_through([P[0], P[1], P[2]], [P[t[0]], P[t[1]], P[t[2]]])
        pi = []
        for k in range(6):
            w = T @ P[k]
            js = [j for j in range(6) if abs(w[0] * P[j][1] - w[1] * P[j][0]) < 1e-9 * np.linalg.norm(w)]
            if len(js) != 1:
                break
            pi.append(js[0])
        else:
            out.append(tuple(pi))
    return sorted(set(out))


def cond(pi, d):
    b = [hom(z) for z in base(d)]
    T = mob_through([b[0], b[1], b[2]], [b[pi[0]], b[pi[1]], b[pi[2]]])
    out = []
    for k in (3, 4, 5):
        w = T @ b[k]; v = b[pi[k]]
        out.append((w[0] * v[1] - w[1] * v[0]) / (np.linalg.norm(w) * np.linalg.norm(v)))
    return np.array(out)


def tangent(pi, h=1e-6):
    J = np.zeros((3, 3), complex)
    for l in range(3):
        d = np.zeros(3, complex); d[l] = h
        J[:, l] = (cond(pi, d) - cond(pi, -d)) / (2 * h)
    u, s, vh = np.linalg.svd(J)
    ker = vh[s < 1e-6].conj().T if (s < 1e-6).any() else np.zeros((3, 0))
    # svd returns all 3 rows of vh; kernel = rows whose singular value ~ 0
    k = int((s < 1e-6).sum())
    return vh[3 - k:].conj().T


def order(pi):
    p = list(range(6)); o = 0
    while True:
        p = [pi[x] for x in p]; o += 1
        if p == list(range(6)):
            return o


SYMS = [(pi, order(pi), tangent(pi)) for pi in perms() if pi != tuple(range(6))]

if __name__ == '__main__':
    print(len(SYMS) + 1, 'elements of Aut(B)')
    for pi, o, K in SYMS:
        print(pi, 'order', o, 'tangent dim', K.shape[1])
