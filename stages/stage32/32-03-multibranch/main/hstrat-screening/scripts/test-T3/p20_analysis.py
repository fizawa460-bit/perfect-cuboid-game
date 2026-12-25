"""TEST-T3 / P20: inverse problem for the M1 countermodels (Q16, Q21, Q28).

Exact criterion used (proved in TEST-T3.md, Prop. 1):
  Given subgroups H_1..H_k of Sym(Omega) known only up to conjugacy, every G that
  contains a conjugate of each H_i is transitive  <=>  no s in [1, N-1] is a sum of
  orbit sizes of every H_i.  (For existence-type inputs the maximal intransitive
  overgroups Sym(Omega\\Y) x Sym(Y) are the only ones to test.)
With the p-adic decomposition group D_p known (E = one orbit of size e_Q, good
points in orbits of sizes f_i), a countermodel is an orbit-union Y inside the good
set that is a union of good D_p-orbits; S_Y = possible |Y|.
"""
import sys, os, itertools
from math import factorial
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polylib import *
F28 = parse_gp(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quot28.gp')).read())


def ss(orbits):
    s = {0}
    for d in orbits:
        s |= {v + d for v in list(s)}
    return s


def ss_alt(pieces):
    """pieces: list of alternatives, each alternative a list of orbit sizes.
    returns (union over choices, intersection over choices) of subset-sum sets."""
    U = None; I = None
    for combo in itertools.product(*pieces):
        orbs = [x for alt in combo for x in alt]
        S = ss(orbs)
        U = S if U is None else U | S
        I = S if I is None else I & S
    return U, I


BLOCKS = {
    # name: N, good g, e_Q, p, good D_p orbit sizes (local residue degrees)
    'Q16': dict(N=16, g=6, e=10, p=5, good=[6], poly=F16),
    'Q21': dict(N=21, g=9, e=12, p=5, good=[2, 7], poly=F21),
    'Q28': dict(N=28, g=12, e=16, p=7, good=[1, 11], poly=F28),
}

# local orbit data.  Each source: list of pieces; each piece = list of alternatives.
# D = decomposition-group orbits (local factor degrees), I = inertia orbits, P = wild inertia orbits.
SRC = {
 'Q16': {
  'D_2': [[[2]], [[8], [4, 4]], [[6], [3, 3]]],                 # own Montes+descent (8,6 unresolved splits)
  'D_3': [[[9]], [[3]], [[4], [2, 2]]],                         # own: 9 is one factor e=9 (q16_l3_e9.py)
  'I_2': [[[2]], [[8], [4, 4]], [[6], [3, 3]]],
  'I_3': [[[9]], [[1, 1, 1]], [[4], [2, 2]]],
  'P_2': [[[2]], [[8], [4, 4]], [[1] * 6, [3, 3], [1, 1, 1, 1, 1, 1]]],   # 2-part of e on 6-cluster: e in {3,6} -> P-orbits 1 or 2
  'P_3': [[[9]], [[1, 1, 1]], [[1, 1, 1, 1]]],
 },
 'Q21': {
  'D_2': [[[1]], [[4]], [[16]]],                                # record factorpadic [1,4,16]; own: 1,4 exact, 16 cluster e%8==0
  'D_3': [[[1]], [[2]], [[3]], [[6]], [[9]]],                   # record [1,2,3,6,9]
  'I_2': [[[1]], [[4]], [[16], [8, 8]]],                        # e of 16-piece in {16, 8}
  'I_3': [[[1]], [[2]], [[3]], [[6], [3, 3]], [[9], [3, 3, 3], [1] * 9]],
  'P_2': [[[1]], [[4]], [[16], [8, 8]]],
  'P_3': [[[1]], [[1, 1]], [[3]], [[3, 3]], [[9], [3, 3, 3], [1] * 9]],
 },
 'Q28': {
  'D_2': [[[4]], [[8]], [[16]]],                                # record [4,8,16]
  'D_3': [[[2]], [[2]], [[4]], [[4]], [[7]], [[9]]],            # record
  'D_5': [[[3]], [[7]], [[8]], [[10]]],                         # record
  'I_2': [[[4], [2, 2]], [[8], [4, 4], [2] * 4], [[16], [8, 8], [4] * 4, [2] * 8]],
  'I_3': [[[2]], [[2], [1, 1]], [[4]], [[4], [2, 2], [1] * 4], [[1] * 7], [[9], [3, 3, 3], [1] * 9]],
  'I_5': [[[3], [1, 1, 1]], [[1] * 7], [[1] * 8], [[10], [2] * 5]],
  'P_2': [[[4], [2, 2]], [[8], [4, 4], [2] * 4], [[16], [8, 8], [4] * 4, [2] * 8]],
 },
}

REAL = {'Q16': 4, 'Q21': 7, 'Q28': 6}     # real_roots.py (Sturm, numpy cross-check)
JORDAN_R = {'Q16': 11, 'Q21': 13, 'Q28': 23}  # recorded Jordan-type prime cycles (block-vs-inertia.md)


def primes(n):
    s = [True] * (n + 1); out = []
    for i in range(2, n + 1):
        if s[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                s[j] = False
    return out


def partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0:
        yield []
        return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k):
            yield [k] + rest


def class_size_frac(lam):
    # proportion of S_n with cycle type lam = 1 / prod(k^m_k m_k!)
    from collections import Counter
    den = 1
    for k, m in Counter(lam).items():
        den *= k ** m * factorial(m)
    return Fraction(1, den)


for name, B in BLOCKS.items():
    N, g, e, p = B['N'], B['g'], B['e'], B['p']
    SY = sorted(ss(B['good']) - {0})
    SY_M1 = list(range(1, g + 1))
    print('=' * 70)
    print(name, 'N=%d good=%d e_Q=%d p=%d good D_p-orbits=%s' % (N, g, e, p, B['good']))
    # --- countermodel enumeration
    print(' [A] countermodels, M1 inputs only (good points fixed by inertia): possible |Y| =', SY_M1)
    from math import comb
    # number of orbit partitions: X = E u A, rest partitioned arbitrarily (Y nonempty)
    def bell(n):
        B_ = [[1]]
        for i in range(n):
            row = [B_[-1][-1]]
            for x in B_[-1]: row.append(row[-1] + x)
            B_.append(row)
        return B_[n][0]
    labelled = sum(comb(g, k) * bell(k) for k in range(1, g + 1))
    unl = sum(len(list(partitions(k))) for k in range(1, g + 1))
    print('     orbit partitions (labelled good points) =', labelled, '; up to Sym(good):', unl,
          '; maximal classes Sym(N-k)xSym(k):', g)
    # with D_p
    good = B['good']
    ys = []
    for r in range(1, len(good) + 1):
        for sub in itertools.combinations(range(len(good)), r):
            ys.append(sub)
    nparts = 0
    for sub in ys:
        k = len(sub)
        nparts += bell(k)
    print(' [B] with D_p good-orbit structure: possible |Y| =', SY, '; orbit-partition types =', nparts,
          '; maximal classes =', len(set(sum(good[i] for i in sub) for sub in ys)))
    # --- single cycle-type conditions
    killers_M1 = [lam for lam in partitions(N) if not (ss(lam) & set(SY_M1))]
    killers = [lam for lam in partitions(N) if not (ss(lam) & set(SY))]
    dens_M1 = sum(class_size_frac(l) for l in killers_M1)
    dens = sum(class_size_frac(l) for l in killers)
    print(' [C] single-element killers: cycle types with no sub-sum in S_Y')
    print('     M1 inputs (S_Y=[1..g]): #types=%d, e.g. %s ; proportion in S_N = %.4f' % (len(killers_M1), killers_M1[:4], float(dens_M1)))
    print('     with D_p (S_Y=%s): #types=%d, proportion in S_N = %.4f' % (SY, len(killers), float(dens)))
    rmin_M1 = N  # a cycle of length >= r kills iff r > N - min|Y|
    print('     "cycle of length >= r" kills iff r >= %d (M1) / r >= %d (with D_p); recorded Jordan r=%d -> %s'
          % (N - 1 + 1, N - min(SY) + 1, JORDAN_R[name], 'kills' if JORDAN_R[name] >= N - min(SY) + 1 else 'does not kill'))
    print('     small-support element (any prime order, support <= N-1): never kills (lies in Sym(Omega\\Y))')
    # --- sources
    print(' [D] arithmetic sources: residual |Y| after intersecting with S_Y (empty = kills)')
    res = {}
    for src, pieces in SRC[name].items():
        U, I = ss_alt(pieces)
        robust = sorted(set(SY) & U)   # survives for some alternative
        sure = sorted(set(SY) & I)     # survives for all alternatives
        res[src] = (robust, sure)
        verdict = 'KILLS (all alternatives)' if not robust else ('kills for some alternatives' if not sure else 'does not kill')
        print('     %-4s survivors(some alt)=%s survivors(all alt)=%s -> %s' % (src, robust, sure, verdict))
    cc = [2] * ((N - REAL[name]) // 2) + [1] * REAL[name]
    surv_c = sorted(set(SY) & ss(cc))
    print('     c    (complex conj on Omega, type 1^%d 2^%d) survivors=%s -> %s' % (REAL[name], (N - REAL[name]) // 2, surv_c, 'KILLS' if not surv_c else 'does not kill'))
    # pairs of sources
    keys = list(SRC[name])
    for a, b in itertools.combinations(keys, 2):
        Ua, _ = ss_alt(SRC[name][a]); Ub, _ = ss_alt(SRC[name][b])
        s = sorted(set(SY) & Ua & Ub)
        if not s and res[a][0] and res[b][0]:
            print('     pair %s+%s kills (neither alone does)' % (a, b))
    # --- Frobenius at unramified primes
    print(' [E] Frobenius at unramified primes l<=400: first killers')
    first = []; first_M1 = []; cnt = 0; kill = 0
    for l in primes(400):
        t = frob_type(B['poly'], l)
        if t is None:
            continue
        cnt += 1
        if not (ss(t) & set(SY)):
            kill += 1
            if len(first) < 5: first.append((l, t))
        if not (ss(t) & set(SY_M1)) and len(first_M1) < 3:
            first_M1.append((l, t))
    print('     with D_p: killing primes %d / %d unramified; first: %s' % (kill, cnt, first))
    print('     M1 inputs only: first killing primes: %s' % first_M1)
