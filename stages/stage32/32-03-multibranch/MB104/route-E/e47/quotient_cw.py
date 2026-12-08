# E47 quotient invariants: Chevalley-Weil / Lefschetz / holomorphic Lefschetz table
# for the delta=4 (1,3) model (E47 §1, s = sigma_chi').  Rewritten 2026-12-08 (old draft had
# a parity bug: c' must be even).  Pure combinatorics; everything here is topological data.
#
# Z -> V0: (Z/2)^5 Kummer cover, generators sqrt of
#   f0 = p1 (~p2 mod squares), f1 = p1^2-1, f2 = p1^2+1, f3 = p2^2-1, f4 = p2^2+1.
# Point types on V0 (count, inertia vector = which f_i have odd order there):
#   chi0 coincidences  c      : e0
#   chi' coincidences  c'-1   : e1+e3
#   u (O1\O2, chi')    1      : e1
#   w1 (O2\O1, chi')   1      : e3
#   chi'' coincidences c''    : e2+e4
#   w2, w3 (chi'')     2      : e4
# Parities: c, c', c'' even (odd points of a remainder-0 cover over +-1, +-i come in equal parity);
# c + c' + c'' = 2a+4;  c >= 2;  c' >= 2.
import itertools, sys

def types(c, cp, cpp):
    return [(c, (1,0,0,0,0)), (cp-1, (0,1,0,1,0)), (1, (0,1,0,0,0)), (1, (0,0,0,1,0)),
            (cpp, (0,0,1,0,1)), (2, (0,0,0,0,1))]

def dot(x, y): return sum(a*b for a, b in zip(x, y)) % 2

def genus_piece(e, T):
    """dim H^0(K)^chi for character e (chi != 1) = genus of V0(sqrt f_e); None if f_e is a square."""
    n = sum(m for m, v in T if dot(e, v))
    assert n % 2 == 0
    return None if n == 0 else n//2 - 1

def check(a, c, cp, cpp, verbose=False):
    T = types(c, cp, cpp)
    E = list(itertools.product((0,1), repeat=5))
    # Z: need all f_e non-square for e != 0 (degree 32)
    gz = {e: genus_piece(e, T) for e in E if any(e)}
    if any(v is None for v in gz.values()): return None
    gZ = sum(gz.values())
    # holomorphic Lefschetz / Eichler trace: for g != 1, tr(g|H^{1,0}) = 1 - #Fix(g)/2
    # g in W' = (Z/2)^5 acts on sqrt f_e by (-1)^{<g,e>}; Fix(g) = 16 * #{v : inertia(v) = g}
    ok = True
    for g in E:
        if not any(g): continue
        fix = sum(16*m for m, v in T if v == g)
        tr = sum(gz[e]*(-1)**dot(g, e) for e in gz)
        ok &= (tr == 1 - fix//2) and (2 - 2*tr == fix)      # holo Lefschetz and topological Lefschetz
    ok &= (2*gZ - 2 == 32*(-2) + sum(16*m for m, v in T))    # Riemann-Hurwitz
    # Y = Z/<sigma on f1,f3>: characters with e1 = e3 = 0, generators (alpha, beta1, beta2) <-> (e0, e2, e4)
    Y = {(x, y, z): gz[(x, 0, y, 0, z)] for x, y, z in itertools.product((0,1), repeat=3) if x or y or z}
    gY = sum(Y.values()); gH = Y[(1,1,0)] + Y[(1,0,1)] + Y[(0,1,1)]
    ok &= (gZ == 16*a + 25) and (gY == 2*c + 2*cpp - 3) and (gH == c + cpp - 1)
    # character separation: f_k^* H^{1,0}(C8)^psi lands in character psi o pr_k
    psis = {"x(x^2-1)": (1,1,0), "x(x^2+1)": (1,0,1), "x^4-1": (0,1,1), "x(x^4-1)": (1,1,1)}
    gC8 = {"x(x^2-1)": 1, "x(x^2+1)": 1, "x^4-1": 1, "x(x^4-1)": 2}
    loc = {}
    for nm, (s0, s1, s2) in psis.items():
        loc[(nm, 1)] = (s0, s1, s2, 0, 0)
        loc[(nm, 2)] = (s0, 0, 0, s1, s2)
    ok &= len(set(loc.values())) == 8                       # 8 distinct single-leg pieces
    ok &= all(gz[e] >= gC8[nm] for (nm, k), e in loc.items())  # pieces big enough (always)
    joint = [e for e in gz if e not in loc.values() and (e[1] or e[2]) and (e[3] or e[4])]
    if verbose:
        print(f"a={a} c={c} c'={cp} c''={cpp}: gZ={gZ} gY={gY} g(Y/gamma)={gH}")
        print("  Y pieces (alpha,beta1,beta2 = -,...):")
        lab = {(1,0,0): "p1 (Y''", (0,1,0): "p1^2+1", (0,0,1): "p2^2+1",
               (1,1,0): "p1(p1^2+1) <- u1*omega", (1,0,1): "p2(p2^2+1) <- u2*omega",
               (0,1,1): "h_chi'' (joint)", (1,1,1): "p1*h_chi'' (joint)"}
        for k, v in Y.items():
            sg = "".join('-' if b else '+' for b in k)
            print(f"   {sg} {lab[k]:28s} dim={v}  gamma-inv={sum(k)%2==0}")
        print("  Z: joint pieces (involve both legs' chi'/chi'' parts):", len(joint),
              " total dim", sum(gz[e] for e in joint), " -- receive no pull-back forms")
    return ok

if __name__ == "__main__":
    allok, n = True, 0
    for a in range(2, 41):
        for c in range(2, 2*a+3, 2):
            for cp in range(2, 2*a+5-c, 2):
                cpp = 2*a + 4 - c - cp
                if cpp < 0: continue
                r = check(a, c, cp, cpp)
                if r is None: continue
                n += 1; allok &= r
    print("configurations checked:", n, " all identities hold:", allok)
    check(5, 2, 2, 10, verbose=True)
    check(5, 6, 4, 4, verbose=True)
