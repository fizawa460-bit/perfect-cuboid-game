#!/usr/bin/env python3
"""
EXP20 scout: B5 uniform local obstruction witness search, Stage35 route TS-S-R3-Q1.

Family (homogenized, t = T/U), fiber coords [x:y:p:q:d] in P^4:
  E1: A x^2 + B d^2 = A p^2
  E2: A y^2 + B d^2 = A q^2
  E3: A (x^2 + y^2) = C d^2
with A = (T^2+U^2)^2, B = (T^2-U^2)^2, C = 4 T^2 U^2.
Physical open on C_t(Q) (t>1) reduces exactly to x != 0 and y != 0 (EXP19).

Exact finite-field arithmetic only. Method: with X=x^2, Y=y^2, P=p^2, Q=q^2,
D=d^2 the system is LINEAR in (X,Y,P,Q,D). For A != 0, set b = B/A, c = C/A
(b + c = 1 identically over Z). Parametrize by (D, X):
  Y = cD - X,  P = X + bD,  Q = D - X.
An open F_p point exists iff some D in Squares, X in NonzeroSquares gives
Y in NonzeroSquares, P in Squares, Q in Squares.
Degenerate t-class: bad-parameter divisor T*U*(T^2-U^2)*(T^2+U^2)*(T^4+U^4)
== 0 mod p (35-05). A == 0 classes are a subcase (model collapse: D = 0
forced, X,Y,P,Q free).
p = 2 is handled by direct enumeration; the diagonal-quadric model is
everywhere singular in char 2 (all partials are 2*(...) = 0).
"""
import json
from itertools import product

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def squares(p):
    return frozenset((a * a) % p for a in range(p))


def nroots(v):
    """# of square roots of a value already known to be a square in F_p."""
    return 1 if v == 0 else 2


def coeffs(p, T, U):
    A = ((T * T + U * U) ** 2) % p
    B = ((T * T - U * U) ** 2) % p
    C = (4 * T * T * U * U) % p
    return A, B, C


def bad_factors(p, T, U):
    fac = {
        "T": T % p,
        "U": U % p,
        "T2-U2": (T * T - U * U) % p,
        "T2+U2": (T * T + U * U) % p,
        "T4+U4": (T ** 4 + U ** 4) % p,
    }
    return [k for k, v in fac.items() if v == 0]


def lin_class(p, T, U):
    """Linearized analysis of one t-class. Returns dict."""
    A, B, C = coeffs(p, T, U)
    bad = bad_factors(p, T, U)
    S = squares(p)
    Ss = S - {0}
    res = {
        "T": T, "U": U,
        "t_label": "inf" if U == 0 else str(T * pow(U, -1, p) % p),
        "A": A, "B": B, "C": C,
        "bad_factors": bad,
        "degenerate": len(bad) > 0,
    }
    if A == 0:
        # E1,E2 give B*D = 0; E3 gives C*D = 0.
        if B == 0 and C == 0:
            res.update(open_exists=True, proj_open_count=None,
                       note="model identically zero mod p (A=B=C=0)")
            return res
        # D = 0 forced; X,Y,P,Q arbitrary squares, X,Y nonzero.
        # affine tuples = (p-1)(p-1)*p*p ; projective = affine/(p-1).
        res.update(open_exists=len(Ss) > 0,
                   proj_open_count=(p - 1) * p * p,
                   note="A=0 collapse: D=0 forced, X,Y,P,Q free squares")
        return res
    b = B * pow(A, -1, p) % p
    c = C * pow(A, -1, p) % p
    assert (b + c) % p == 1, "b+c=1 identity failed"
    res["b"] = b
    res["c"] = c
    pairs = 0
    affine = 0
    witness = None
    for D in S:
        for X in Ss:
            Y = (c * D - X) % p
            if Y not in Ss:
                continue
            P = (X + b * D) % p
            if P not in S:
                continue
            Q = (D - X) % p
            if Q not in S:
                continue
            pairs += 1
            if witness is None:
                witness = [D, X]
            affine += nroots(X) * nroots(Y) * nroots(P) * nroots(Q) * nroots(D)
    assert affine % (p - 1) == 0
    res.update(open_exists=pairs > 0, pair_count=pairs,
               proj_open_count=affine // (p - 1), witness=witness)
    return res


def brute_open_count(p, T, U):
    """Ground truth: projective enumeration of the original equations."""
    A, B, C = coeffs(p, T, U)
    cnt = 0
    for tup in product(range(p), repeat=5):
        first = next((v for v in tup if v != 0), None)
        if first != 1:
            continue
        x, y, pp, qq, d = tup
        if (A * x * x + B * d * d - A * pp * pp) % p:
            continue
        if (A * y * y + B * d * d - A * qq * qq) % p:
            continue
        if (A * (x * x + y * y) - C * d * d) % p:
            continue
        if x != 0 and y != 0:
            cnt += 1
    return cnt


def check_degenerate_sections(p):
    """EXP19 rational sections S1 (x=0), S2 (y=0) must satisfy E1,E2,E3 mod p
    at every class with T^2+U^2 != 0 mod p, and are boundary points."""
    classes = [(t, 1) for t in range(p)] + [(1, 0)]
    checked = 0
    for (T, U) in classes:
        den = (T * T + U * U) % p
        if den == 0:
            continue
        A, B, C = coeffs(p, T, U)
        inv = pow(den, -1, p)
        s1 = (0, 2 * T * U * inv % p, (T * T - U * U) * inv % p, 1, 1)
        s2 = (2 * T * U * inv % p, 0, 1, (T * T - U * U) * inv % p, 1)
        for (x, y, pp, qq, d) in (s1, s2):
            assert (A * x * x + B * d * d - A * pp * pp) % p == 0
            assert (A * y * y + B * d * d - A * qq * qq) % p == 0
            assert (A * (x * x + y * y) - C * d * d) % p == 0
        assert s1[0] == 0 and s2[1] == 0  # boundary: excluded by open filter
        checked += 1
    return checked


def p2_enumeration():
    """Char 2: direct enumeration per class. Model is everywhere singular
    (Jacobian identically zero), so this is for the record only."""
    out = []
    for (T, U) in [(0, 1), (1, 1), (1, 0)]:
        A, B, C = coeffs(2, T, U)
        cnt_open = 0
        cnt_all = 0
        for tup in product(range(2), repeat=5):
            if all(v == 0 for v in tup):
                continue
            x, y, pp, qq, d = tup
            if (A * x * x + B * d * d - A * pp * pp) % 2:
                continue
            if (A * y * y + B * d * d - A * qq * qq) % 2:
                continue
            if (A * (x * x + y * y) - C * d * d) % 2:
                continue
            cnt_all += 1
            if x != 0 and y != 0:
                cnt_open += 1
        out.append({"T": T, "U": U,
                    "t_label": {0: "0", 1: "1"}.get(T) if U == 1 else "inf",
                    "A": A, "B": B, "C": C,
                    "f2_points": cnt_all, "f2_open_points": cnt_open,
                    "bad_factors": bad_factors(2, T, U)})
    return out


def main():
    results = {"primes": {}}
    # sanity: degenerate sections over all odd primes
    sec = {p: check_degenerate_sections(p) for p in PRIMES if p != 2}
    results["degenerate_section_checks"] = sec
    # sanity: brute force vs linearized for p in {5,7,11}
    bf = {}
    for p in (5, 7, 11):
        rows = []
        for (T, U) in [(t, 1) for t in range(p)] + [(1, 0)]:
            lin = lin_class(p, T, U)
            bc = brute_open_count(p, T, U)
            ok = (bc == (lin["proj_open_count"] or 0)) if lin["proj_open_count"] is not None else None
            rows.append({"t_label": lin["t_label"], "brute": bc,
                         "linearized": lin["proj_open_count"], "match": ok})
            assert ok is not False, f"count mismatch p={p} class={lin['t_label']}"
            assert (bc > 0) == lin["open_exists"]
        bf[str(p)] = rows
    results["brute_force_checks"] = bf
    print("sanity checks passed: sections + brute force (5,7,11)")

    for p in PRIMES:
        if p == 2:
            results["primes"]["2"] = {
                "verdict": "CHAR2-DEGENERATE-MODEL",
                "classes": p2_enumeration(),
                "note": "diagonal quadric model everywhere singular in char 2; "
                        "enumeration for the record; this model yields no "
                        "2-adic obstruction information",
            }
            continue
        classes = [lin_class(p, T, U) for (T, U) in
                   [(t, 1) for t in range(p)] + [(1, 0)]]
        good = [cl for cl in classes if not cl["degenerate"]]
        deg = [cl for cl in classes if cl["degenerate"]]
        good_open = [cl for cl in good if cl["open_exists"]]
        deg_open = [cl for cl in deg if cl["open_exists"]]
        if not good:
            verdict = "ALL-DEGENERATE"
        elif good_open:
            verdict = "NOT-CANDIDATE"
        else:
            verdict = "CANDIDATE"
        results["primes"][str(p)] = {
            "verdict": verdict,
            "n_classes": len(classes),
            "n_degenerate": len(deg),
            "n_good": len(good),
            "n_good_open": len(good_open),
            "n_degenerate_open": len(deg_open),
            "good_open_labels": [cl["t_label"] for cl in good_open],
            "degenerate_open_labels": [cl["t_label"] for cl in deg_open],
            "classes": classes,
        }
        print(f"p={p}: verdict={verdict} classes={len(classes)} "
              f"degenerate={len(deg)} good={len(good)} "
              f"good_open={len(good_open)} deg_open={len(deg_open)}")
    with open("results.json", "w") as f:
        json.dump(results, f, indent=1)
    print("wrote results.json")


if __name__ == "__main__":
    main()
