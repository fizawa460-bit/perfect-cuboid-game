"""E32 S1: structure behind the extra coincidences of near-candidates.
For each candidate: matched set J (labels agree), and
  H  = # nontrivial Mobius maps preserving O1 and O2 (sets)
  A  = # anti-Mobius maps z -> T(conj z) preserving O1 and O2
  H1,A1 / H2,A2 = same for O1 alone / O2 alone (symmetries of each cover's cone set)
  circ = all matched points J on one circle (or line)
  fixJ = # points of J fixed by some common (anti)symmetry
usage: python3 -I s1_structure.py near.pkl all_n.pkl
"""
import sys, pickle, collections, itertools, numpy as np
bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))
BL = [0, 0, 1, 1, 2, 2]
def chord(a, b): return np.abs(a - b) / np.sqrt((1 + np.abs(a) ** 2) * (1 + np.abs(b) ** 2))
def pts(an, Minv=None):
    o = []; lab = []
    for y in range(6):
        for z in an[y][0]:
            v = np.array([1, 0], complex) if z is None else np.array([z, 1], complex)
            if Minv is not None: v = Minv @ v
            o.append(v[0] / v[1] if abs(v[1]) > 1e-14 else 1e14); lab.append(BL[y])
    return np.array(o), np.array(lab)
def T3(a): return np.array([[a[2] - a[1], -a[0] * (a[2] - a[1])], [a[2] - a[0], -a[1] * (a[2] - a[0])]])
def app(M, z): return (M[0, 0] * z + M[0, 1]) / (M[1, 0] * z + M[1, 1])
tol = 1e-6
def match(A, B): return all(chord(a, B).min() < tol for a in A)
def syms(sets, base):
    out = []
    for conj in (False, True):
        src = np.conj(base[:3]) if conj else base[:3]
        for tr in itertools.permutations(range(len(base)), 3):
            if not conj and tr == (0, 1, 2): continue
            T = np.linalg.inv(T3(base[list(tr)])) @ T3(src)
            f = (lambda z, T=T: app(T, np.conj(z))) if conj else (lambda z, T=T: app(T, z))
            if all(match(f(S), S) for S in sets): out.append((conj, f))
    return out
def oncircle(P):
    if len(P) < 4: return True
    a, b, c = P[:3]
    for d in P[3:]:
        cr = (d - a) * (c - b) / ((d - b) * (c - a))
        if abs(cr.imag) > 1e-6 * max(1, abs(cr)): return False
    return True
stat = collections.Counter(); ex = []
for (fi, qi, M, om, j, h, ii, jj) in bir:
    p1, q1, an1, _ = D['reps'][fi]; p2, q2, an2, _ = D['all'][qi]
    if any(z is None for y in range(6) for k in (0, 1) for z in an1[y][k]): stat['skip'] += 1; continue
    O1, L1 = pts(an1); O2, L2 = pts(an2, np.linalg.inv(M))
    if np.max(np.abs(O2)) > 1e12: stat['skip'] += 1; continue
    J = [z for z, l in zip(O1, L1) if (chord(z, O2) < tol).any() and L2[chord(z, O2).argmin()] == l]
    J = np.array(J); assert len(J) == j, (len(J), j)
    common = syms([O1, O2], O1)
    H = sum(1 for c, _ in common if not c); A = sum(1 for c, _ in common if c)
    s1 = syms([O1], O1); s2 = syms([O2], O2)
    H1 = sum(1 for c, _ in s1 if not c); A1 = len(s1) - H1; H2 = sum(1 for c, _ in s2 if not c); A2 = len(s2) - H2
    fixJ = sum(1 for z in J if any(chord(f(np.array([z])), np.array([z]))[0] < tol for _, f in common))
    key = (om, j, h, H, A, H1, A1, H2, A2, oncircle(J), fixJ)
    stat[key] += 1
print('candidates', len(bir))
print('(|Om|, j, h, H, A, H1, A1, H2, A2, J on circle, #J fixed by common sym) : count')
for k in sorted(stat, key=str): print('  ', k, stat[k])
