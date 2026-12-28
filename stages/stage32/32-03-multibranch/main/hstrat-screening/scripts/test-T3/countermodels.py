"""Explicit permutation countermodels for the M1 inputs (+ D_p good-orbit structure),
and a brute-force check of Prop. 1 on a small analogue.
Points 0..e-1 = E (branched), e..N-1 = good, split into good D_p-orbits."""
import itertools, random
random.seed(1)

def cyc(lst, N):
    p = list(range(N))
    for i in range(len(lst)):
        p[lst[i]] = lst[(i + 1) % len(lst)]
    return tuple(p)

def orbits(gens, N):
    seen = [False] * N; out = []
    for s in range(N):
        if seen[s]: continue
        orb = {s}; st = [s]; seen[s] = True
        while st:
            x = st.pop()
            for g in gens:
                y = g[x]
                if not seen[y]:
                    seen[y] = True; orb.add(y); st.append(y)
        out.append(sorted(orb))
    return out

BL = {'Q16': (16, 10, [6]), 'Q21': (21, 12, [2, 7]), 'Q28': (28, 16, [1, 11])}
for name, (N, e, good) in BL.items():
    E = list(range(e))
    gorbs = []; s = e
    for f in good:
        gorbs.append(list(range(s, s + f))); s += f
    inertia = cyc(E, N)                       # model of I_p: e-cycle on E, good fixed
    frob = [cyc(o, N) for o in gorbs if len(o) > 1]   # D_p on good points: f-cycles
    for r in range(1, len(gorbs) + 1):
        for sub in itertools.combinations(range(len(gorbs)), r):
            Y = sorted(x for i in sub for x in gorbs[i])
            X = [x for x in range(N) if x not in Y]
            gens = [inertia] + frob
            # Sym(X) x Sym(Y): transposition + full cycle on each
            gens += [cyc(X[:2], N), cyc(X, N)]
            if len(Y) > 1:
                gens += [cyc(Y[:2], N), cyc(Y, N)]
            orbs = orbits(gens, N)
            print(name, '|Y|=%d' % len(Y), 'orbit sizes of model Sym(X)xSym(Y) + D_p model:', sorted(len(o) for o in orbs),
                  'E inside one orbit:', any(set(E) <= set(o) for o in orbs))

# brute-force check of Prop.1 on a small analogue: N=7, cyclic subgroups given by cycle types.
from itertools import permutations
def ctype(p):
    N = len(p); seen = [False] * N; t = []
    for i in range(N):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]:
                seen[j] = True; j = p[j]; l += 1
            t.append(l)
    return tuple(sorted(t, reverse=True))
def ss(t):
    s = {0}
    for d in t: s |= {v + d for v in list(s)}
    return s
N = 7
perms = list(permutations(range(N)))
types = sorted(set(ctype(p) for p in perms))
# maximal intransitive subgroups Sym(k)xSym(7-k): element of type t exists iff some subset sum = k
bad = 0
for t1, t2 in itertools.combinations(types, 2):
    pred = not ((ss(t1) & ss(t2)) - {0, N})          # Prop.1 prediction: every G containing both types is transitive
    # brute force over maximal intransitive groups: exists k and elements of types t1,t2 preserving {0..k-1}
    exists = False
    for k in range(1, N):
        A = set(range(k))
        ok1 = any(ctype(p) == t1 and set(p[i] for i in A) == A for p in perms)
        ok2 = any(ctype(p) == t2 and set(p[i] for i in A) == A for p in perms)
        if ok1 and ok2: exists = True; break
    if pred == exists: bad += 1
print('Prop.1 brute-force check N=7, pairs of cycle types:', len(list(itertools.combinations(types, 2))), 'pairs, mismatches:', bad)
