# slack-0 (genus 0) subgroups of 2-power index <= 16 in the 2-adic congruence image U_m of Gamma0.
# Prunes by Lüroth: every intermediate of a genus-0 cover is genus 0, and every subgroup of a 2-group
# of index 2^j sits in a chain of index-2 steps.
import sys, pickle
m = int(sys.argv[1]); maxn = int(sys.argv[2]) if len(sys.argv) > 2 else 16
d = pickle.load(open(f"two_m{m}.pkl", "rb")); K = d['K']; es = d['es']
M = 2**m
def rmul(u, v):
    r = [0]*7
    for i in range(4):
        if u[i]:
            for j in range(4):
                r[i+j] += u[i]*v[j]
    for dd in range(6, 3, -1):
        c = r[dd]; r[dd] = 0; r[dd-2] += 4*c; r[dd-4] -= 2*c
    return tuple(x % M for x in r[:4])
def radd(u, v): return tuple((x+y) % M for x,y in zip(u, v))
def rneg(u): return tuple((-x) % M for x in u)
def canon(A):
    B = tuple(rneg(x) for x in A); return min(A, B)
idx = {A: i for i, A in enumerate(K)}
N = len(K)
def mm(A, B):
    return canon((radd(rmul(A[0],B[0]), rmul(A[1],B[2])), radd(rmul(A[0],B[1]), rmul(A[1],B[3])),
            radd(rmul(A[2],B[0]), rmul(A[3],B[2])), radd(rmul(A[2],B[1]), rmul(A[3],B[3]))))
def minv(A): return canon((A[3], rneg(A[1]), rneg(A[2]), A[0]))
# integer-coded tables for the generators only
I = canon(((1,0,0,0),(0,0,0,0),(0,0,0,0),(1,0,0,0)))
inv = [idx[minv(A)] for A in K]
sq = [idx[mm(A, A)] for A in K]
cache = {}
def mul(i, j):
    k = (i, j)
    if k not in cache: cache[k] = idx[mm(K[i], K[j])]
    return cache[k]
def closure(gens):
    S = {idx[I]}; fr = [idx[I]]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mul(x, g)
                if y not in S: S.add(y); nf.append(y)
        fr = nf
    return frozenset(S)
E = [idx[e] for e in es]
U = frozenset(range(N))
def fixes(H):
    # fix(e) on U/H = #{g : g^-1 e g in H} / |H|; sample over coset reps of H (left cosets gH)
    reps = []; seen = set()
    for g in range(N):
        if g in seen: continue
        reps.append(g)
        for h in H: seen.add(mul(g, h))
    out = []
    for e in E:
        out.append(sum(1 for g in reps if mul(mul(inv[g], e), g) in H))
    return out
def maximal_subgroups(H):
    Hl = list(H)
    Phi = closure([sq[h] for h in Hl])
    # label H/Phi by vectors
    basis = []; label = {}
    for x in Phi: label[x] = 0
    for h in Hl:
        if h in label: continue
        # new basis element
        bit = 1 << len(basis); basis.append(h)
        new = {}
        for x, v in label.items():
            new[mul(x, h)] = v | bit
        label.update(new)
        # close (Phi normal, abelian quotient): repeat multiplying by all basis
        changed = True
        while changed:
            changed = False
            for b_i, b in enumerate(basis):
                for x, v in list(label.items()):
                    y = mul(x, b)
                    if y not in label: label[y] = v ^ (1 << b_i); changed = True
    r = len(basis)
    subs = []
    for f in range(1, 2**r):
        subs.append(frozenset(x for x, v in label.items() if bin(v & f).count('1') % 2 == 0))
    return subs, r
level = {1: [U]}
n = 1
allfound = {}
while 2*n <= maxn:
    nxt = set()
    for H in level[n]:
        subs, r = maximal_subgroups(H)
        for S in subs:
            if S in nxt: continue
            fx = fixes(S)
            if sum(fx) == 2*(2*n) + 4:
                nxt.add(S)
    n *= 2
    level[n] = list(nxt)
    # conjugacy classes under U
    cls = set()
    for S in nxt:
        cls.add(min(tuple(sorted(mul(mul(inv[g], s), g) for s in S)) for g in range(0, N, max(1, N//256))) if False else None)
    pats = {}
    for S in nxt:
        key = tuple(fixes(S)); pats[key] = pats.get(key, 0) + 1
    print(f"m={m} index {n}: slack-0 subgroups {len(nxt)}; fix patterns (count): {sorted(pats.items())}")
    sys.stdout.flush()
