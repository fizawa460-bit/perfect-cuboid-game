# Prime-level congruence quotients of Gamma0 = ker(Delta(2,3,8) -> S4) = pi1^orb(P^1; 2^6 at B).
# Model: Delta -> PGL2(F_{p^k}) with X=[[0,1],[-1,0]], Y=[[a,b],[c,1-a]], tr(XY)=lam, lam root of t^4-4t^2+2
# (lam = 2cos(pi/8) mod a prime above p).  Then list subgroups H of image(Gamma0) of index n<=16 and test
# the slack-0 (genus 0) condition  sum_b fix(e_b) = 2n+4.
import itertools, sys
from sympy.combinatorics import Permutation, PermutationGroup

def make_field(p, k):
    # find monic irreducible of degree k over F_p by brute force
    import itertools
    def polymulmod(A, B, M):
        r = [0]*(2*k-1)
        for i,x in enumerate(A):
            for j,y in enumerate(B):
                r[i+j] = (r[i+j] + x*y) % p
        for d in range(2*k-2, k-1, -1):
            c = r[d]
            if c:
                for t in range(k+1):
                    r[d-k+t] = (r[d-k+t] - c*M[t]) % p
        return r[:k]
    q = p**k
    def enc(v): return sum(c*p**i for i,c in enumerate(v))
    def dec(x): return [(x//p**i) % p for i in range(k)]
    for coeffs in itertools.product(range(p), repeat=k):
        M = list(coeffs)+[1]
        # test irreducible: x^{q} = x and no smaller field contains root -> check multiplicative order structure
        # cheap: check no root in subfields by building table and testing field property (all nonzero invertible)
        mul = [[enc(polymulmod(dec(a), dec(b), M)) for b in range(q)] for a in range(q)]
        if all(any(mul[a][b] == 1 for b in range(1, q)) for a in range(1, q)):
            add = [[enc([(x+y) % p for x,y in zip(dec(a), dec(b))]) for b in range(q)] for a in range(q)]
            neg = [enc([(-x) % p for x in dec(a)]) for a in range(q)]
            inv = [0]+[next(b for b in range(1,q) if mul[a][b]==1) for a in range(1,q)]
            return q, add, mul, neg, inv
    raise ValueError

def run(p, k):
    q, add, mul, neg, inv = make_field(p, k)
    sub = lambda a,b: add[a][neg[b]]
    def mm(A, B):
        return (add[mul[A[0]][B[0]]][mul[A[1]][B[2]]], add[mul[A[0]][B[1]]][mul[A[1]][B[3]]],
                add[mul[A[2]][B[0]]][mul[A[3]][B[2]]], add[mul[A[2]][B[1]]][mul[A[3]][B[3]]])
    def norm(A):
        s = next(x for x in A if x)
        si = inv[s]
        return tuple(mul[si][x] for x in A)
    one = 1; two = add[1][1]; four = add[two][two]
    def ev(t):  # t^4-4t^2+2
        t2 = mul[t][t]
        return add[sub(mul[t2][t2], mul[four][t2])][two]
    lams = [t for t in range(q) if ev(t) == 0]
    res = {}
    for lam in lams[:1]:
        sol = None
        for a in range(q):
            for b in range(q):
                c = add[b][lam]
                d = sub(1, a)
                if sub(mul[a][d], mul[b][c]) == 1:
                    sol = (a, b, c, d); break
            if sol: break
        X = norm((0, 1, neg[1], 0)); Y = norm(sol)
        # enumerate group generated, together with S4 images
        s4x = Permutation([1,0,2,3]); s4y = Permutation([0,2,3,1])  # (01), (123)
        assert (s4x*s4y).order() == 4 or (s4y*s4x).order() == 4
        gens = [(X, s4x), (Y, s4y)]
        idp = Permutation(list(range(4)))
        I = norm((1,0,0,1))
        elems = {(I, tuple(idp.array_form)): ()}
        frontier = [(I, idp)]
        while frontier:
            nf = []
            for (M, P) in frontier:
                for (G, S) in gens:
                    N = norm(mm(M, G)); T = P*S
                    key = (N, tuple(T.array_form))
                    if key not in elems:
                        elems[key] = 1; nf.append((N, T))
            frontier = nf
        P_order = len(elems)
        K = sorted({M for (M, Pa) in elems if Pa == (0,1,2,3)})
        Gimg = {M for (M, Pa) in elems}
        # z = (x y)^{-1}; e = z^4; conjugates of e by elements of Delta: take images (M,P) and keep those whose P-part
        # conjugation is consistent: e_b images = M Z4 M^-1 where (M,P) ranges over P; group by P-coset of <z>
        Z = norm(mm(X, Y))  # xy ; z^{-1}; z^4 same subgroup
        Z4 = norm(mm(mm(Z,Z),mm(Z,Z)))
        def minv(A):
            return norm((A[3], neg[A[1]], neg[A[2]], A[0]))
        zP = s4x*s4y
        # cosets of <zP> in S4 -> 6 points b; for each b pick one element (M,P) with P in that coset (left coset P<zP>)
        cos = {}
        zpow = [zP**i for i in range(4)]
        for (M, Pa) in elems:
            Pp = Permutation(list(Pa))
            key = frozenset(tuple((Pp*zz).array_form) for zz in zpow)
            if key not in cos:
                cos[key] = M
        es = [norm(mm(mm(M, Z4), minv(M))) for M in cos.values()]
        assert len(es) == 6 and all(e in set(K) for e in es)
        # permutation rep of K on itself (regular), then subgroups via closure of pairs
        idx = {M:i for i,M in enumerate(K)}
        def closure(gs):
            S = {I}; fr = [I]
            while fr:
                nf = []
                for M in fr:
                    for g in gs:
                        N = norm(mm(M, g))
                        if N not in S: S.add(N); nf.append(N)
                fr = nf
            return frozenset(S)
        subs = set()
        Kl = list(K)
        cyc = {}
        for g in Kl:
            cyc[g] = closure([g])
        subs |= set(cyc.values())
        for i,g in enumerate(Kl):
            for h in Kl[i+1:]:
                if h in cyc[g]: continue
                subs.add(closure([g, h]))
        nK = len(K)
        out = []
        for H in subs:
            n = nK // len(H)
            if n > 16 or n == 1: continue
            # cosets K/H (right cosets Hg), action by right mult; fix(e) = #{Hg : Hg e = Hg} = #{g: g e g^-1 in H}/|H|
            fixes = []
            for e in es:
                cnt = sum(1 for g in Kl if norm(mm(mm(g, e), minv(g))) in H)
                fixes.append(cnt // len(H))
            out.append((n, len(H), tuple(sorted(fixes)), sum(fixes) == 2*n+4))
        res = dict(q=q, lam=lam, P=P_order, img=len(Gimg), K=nK, subs=sorted(set(out)))
    return res

if __name__ == '__main__':
    for p,k in [(7,2),(3,4),(17,1),(23,2)] if len(sys.argv)<2 else [tuple(map(int,sys.argv[1:3]))]:
        r = run(p,k)
        print(f"p={p} F_{r['q']}: |image Delta x S4|={r['P']} |image Delta|={r['img']} |image Gamma0|={r['K']}")
        for s in r['subs']:
            print("   n=%2d |H|=%4d fixes=%s slack0=%s" % s)
        sys.stdout.flush()
