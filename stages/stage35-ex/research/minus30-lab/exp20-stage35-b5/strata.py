#!/usr/bin/env python3
"""
EXP20 strata check: kill or confirm scout-level B5 witness candidates by
exhibiting exact p-adic points (Hensel-lifted, verified mod p^K) of the
total space with x != 0, y != 0, at rational t0 > 1 in each stratum.

Fiber (d = 1 chart), with e = (t^2-1)/(t^2+1), z = 2t/(t^2+1), e^2+z^2 = 1:
  x^2 + e^2 = P^2,  y^2 + e^2 = Q^2,  x^2 + y^2 = z^2.
Equivalence to E1,E2,E3 is verified directly against A,B,C from (T,U)
mod p^K in every exhibit (no reliance on the algebra).

Exhibits:
  A (good stratum, t0 = 2): x = p^alpha (alpha = 1, 2); y,P,Q by Hensel.
     The point reduces mod p to the BOUNDARY (x = 0): the hiding pattern.
  B (near +-1 stratum, t = p+1 resp. t = 2p-1, v_p(e) = 1):
     x = 3e/4, P = 5e/4 (exact Pythagorean identity), y,Q by Hensel
     (y^2 = 1 - (25/16)e^2, Q^2 = 1 - (9/16)e^2, both = 1 mod p).
  C (near 0 stratum, t = 2p, v_p(z) = 1; near inf via s = 1/t):
     y = p^2, x = p * sqrt(z1^2 - p^2) with z = p*z1, P,Q by Hensel.
For p = 3 (all classes degenerate mod 3, no open F_3 point anywhere):
  t = 4 (near +1), t = 6 (near 0), t = 4/3 (near inf).
"""
import json
from fractions import Fraction

CANDIDATES = [7, 11, 19]


def hensel_sqrt(a, p, K, r0):
    """sqrt of a (given mod p^K) with root r0 mod p; 2*r0 != 0 mod p.
    Newton doubling. Returns root mod p^K."""
    mod = p
    r = r0 % p
    assert (r * r - a) % p == 0, "bad initial root"
    target = p ** K
    while mod < target:
        newmod = min(mod * mod, target)
        inv = pow((2 * r) % newmod, -1, newmod)
        r = (r - (r * r - a) * inv) % newmod
        mod = newmod
    assert (r * r - a) % target == 0, "hensel failed"
    return r


def ez_of_t(T, U, p, K):
    """e, z in Z_p mod p^K from homogeneous (T,U); requires T^2+U^2 unit."""
    mod = p ** K
    den = pow((T * T + U * U) % mod, -1, mod)
    e = ((T * T - U * U) * den) % mod
    z = ((2 * T * U) * den) % mod
    assert (e * e + z * z) % mod == 1
    return e, z


def check_fiber(T, U, pt, p, K):
    """Verify E1,E2,E3 mod p^K for pt = (x,y,P,Q,d)."""
    mod = p ** K
    A = ((T * T + U * U) ** 2) % mod
    B = ((T * T - U * U) ** 2) % mod
    C = (4 * T * T * U * U) % mod
    x, y, P, Q, d = pt
    assert (A * x * x + B * d * d - A * P * P) % mod == 0, "E1 fails"
    assert (A * y * y + B * d * d - A * Q * Q) % mod == 0, "E2 fails"
    assert (A * (x * x + y * y) - C * d * d) % mod == 0, "E3 fails"
    assert x % mod != 0 and y % mod != 0, "not in open"


def exhibit_A(p, K=5):
    """Good stratum, t0 = 2, x = p^alpha for alpha in {1,2}."""
    out = []
    T, U = 2, 1
    e, z = ez_of_t(T, U, p, K)
    mod = p ** K
    for alpha in (1, 2):
        x = p ** alpha
        y = hensel_sqrt((z * z - x * x) % mod, p, K, z % p)
        P = hensel_sqrt((e * e + x * x) % mod, p, K, e % p)
        Q = hensel_sqrt((1 - x * x) % mod, p, K, 1)
        pt = (x, y, P, Q, 1)
        check_fiber(T, U, pt, p, K)
        assert x % p == 0 and y % p != 0  # hides on the boundary mod p
        out.append({"stratum": "good (t0=2)", "alpha_vp_x": alpha,
                    "mod": f"p^{K}", "x_mod_p": 0, "verified": True})
    return out


def exhibit_B(p, t, K=6):
    """Near +-1 stratum: v_p(e) = 1. x = 3e/4, P = 5e/4 exact."""
    mod = p ** K
    T, U = t.numerator, t.denominator
    e, z = ez_of_t(T, U, p, K)
    assert e % p == 0 and (e // p) % p != 0, "v_p(e) != 1"
    inv4 = pow(4, -1, mod)
    x = (3 * e * inv4) % mod
    P = (5 * e * inv4) % mod
    assert (P * P - e * e - x * x) % mod == 0  # exact identity
    y = hensel_sqrt((z * z - x * x) % mod, p, K, 1)
    Q = hensel_sqrt((e * e + y * y) % mod, p, K, 1)
    pt = (x, y, P, Q, 1)
    check_fiber(T, U, pt, p, K)
    return {"stratum": f"near {'+1' if t > 0 and (t - 1) % p == 0 else '-1'} (t={t})",
            "vp_e": 1, "mod": f"p^{K}", "verified": True}


def exhibit_C(p, t, K=6):
    """Near 0 stratum: v_p(z) = 1 (t = 2p), y = p^2.
    Also used with s = 1/t for the near-inf stratum."""
    mod = p ** K
    T, U = t.numerator, t.denominator
    e, z = ez_of_t(T, U, p, K)
    assert z % p == 0 and (z // p) % p != 0, "v_p(z) != 1"
    z1 = (z // p) % (p ** (K - 1))
    y = p * p
    a1 = (z1 * z1 - p * p) % (p ** (K - 1))
    x = (p * hensel_sqrt(a1, p, K - 1, z1 % p)) % mod
    P = hensel_sqrt((e * e + x * x) % mod, p, K, e % p)
    Q = hensel_sqrt((e * e + y * y) % mod, p, K, e % p)
    pt = (x, y, P, Q, 1)
    check_fiber(T, U, pt, p, K)
    return {"stratum": f"near 0 (t={t})", "vp_z": 1,
            "mod": f"p^{K}", "verified": True}


def exhibit_C_inf(p, K=6):
    """Near inf stratum: t = (p+1)/p > 1, s = 1/t = p/(p+1), v_p(z) = 1.
    Point built for s (e -> -e leaves e^2, z^2 invariant), then verified
    directly against t's own A,B,C."""
    s = Fraction(p, p + 1)
    mod = p ** K
    Ts, Us = s.numerator, s.denominator
    e, z = ez_of_t(Ts, Us, p, K)
    assert z % p == 0 and (z // p) % p != 0
    z1 = (z // p) % (p ** (K - 1))
    y = p * p
    a1 = (z1 * z1 - p * p) % (p ** (K - 1))
    x = (p * hensel_sqrt(a1, p, K - 1, z1 % p)) % mod
    P = hensel_sqrt((e * e + x * x) % mod, p, K, e % p)
    Q = hensel_sqrt((e * e + y * y) % mod, p, K, e % p)
    t = Fraction(p + 1, p)
    pt = (x, y, P, Q, 1)
    check_fiber(t.numerator, t.denominator, pt, p, K)
    return {"stratum": f"near inf (t={t})", "vp_z": 1,
            "mod": f"p^{K}", "verified": True}


def pattern_11_spotcheck():
    """p = 7, t0 = 2: pattern (v(x), v(y)) = (1,1) killed at depth 3.
    Linearized system over Z/343: X must be a square mod 343 with
    v_7(X) = 2 (X in 49 * {1,2,4}), same for Y = cD - X; P, Q squares.
    Enumerate (D, X); expect no solutions."""
    p, K = 7, 3
    mod = p ** K
    A = (2 * 2 + 1) ** 2 % mod
    B = (2 * 2 - 1) ** 2 % mod
    C = (4 * 4 * 1) % mod
    b = B * pow(A, -1, mod) % mod
    c = C * pow(A, -1, mod) % mod
    assert (b + c) % mod == 1
    sq = frozenset((a * a) % mod for a in range(mod))
    target = frozenset((49 * s) % mod for s in (1, 2, 4))  # v_7 = 2 squares
    sols = 0
    for D in sq:
        for X in target:
            Y = (c * D - X) % mod
            if Y not in target:
                continue
            if (X + b * D) % mod not in sq:
                continue
            if (D - X) % mod not in sq:
                continue
            sols += 1
    return {"prime": 7, "t0": 2, "pattern": "(v(x),v(y))=(1,1)",
            "depth": 3, "solutions": sols, "killed": sols == 0}


def main():
    report = {"candidates": {}, "p3": {}, "pattern_spotcheck": None}
    for p in CANDIDATES:
        ex = []
        ex += exhibit_A(p)
        ex.append(exhibit_B(p, Fraction(p + 1)))       # near +1, t = p+1 > 1
        ex.append(exhibit_B(p, Fraction(2 * p - 1)))   # near -1, t = 2p-1 > 1
        ex.append(exhibit_C(p, Fraction(2 * p)))       # near 0,  t = 2p > 1
        ex.append(exhibit_C_inf(p))                    # near inf
        report["candidates"][str(p)] = {
            "verdict": "KILLED-BY-STRATA", "exhibits": ex}
        print(f"p={p}: KILLED-BY-STRATA ({len(ex)} exhibits verified)")
    # p = 3: no good classes, no open F_3 point in ANY class; strata decides.
    p = 3
    ex = []
    ex.append(exhibit_B(p, Fraction(4)))               # near +1, v_3(4-1)=1
    ex.append(exhibit_B(p, Fraction(5)))               # near -1, v_3(5+1)=1... t=5
    ex.append(exhibit_C(p, Fraction(6)))               # near 0,  v_3(6)=1
    ex.append(exhibit_C_inf(p))                        # near inf, t = 4/3
    report["p3"] = {"verdict": "KILLED-BY-STRATA", "exhibits": ex}
    print(f"p=3: KILLED-BY-STRATA ({len(ex)} exhibits verified)")
    report["pattern_spotcheck"] = pattern_11_spotcheck()
    print("pattern (1,1) spotcheck p=7:", report["pattern_spotcheck"])
    with open("strata_results.json", "w") as f:
        json.dump(report, f, indent=1)
    print("wrote strata_results.json")


if __name__ == "__main__":
    main()
