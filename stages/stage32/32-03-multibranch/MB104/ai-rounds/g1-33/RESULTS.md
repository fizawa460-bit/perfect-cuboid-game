# γ=1, (3,3), k=8 (E12 §6 item 2) — attempted 2026-11-26/27, NOT closed

Method: copy of the (2,3) approach (E12 §3, g1_23_mk.py). W bidegree (3,3),
16 coefficients over F_10009 (i = 6706). Case = (J, N): J = smooth odd points
(matching in the 12 label-matched grid points, ≤1 per row/column, from the
cubic-fibre (2,1) partition as in (2,3)); N = grid singular points, any
subset, |N| ≤ 3 (δ budget p_a − γ = 3); conditions: W = 0 on J ∪ N,
∇W = 0 on N, fibre-cubic discriminant = 0 on every B-fibre except node
rows/columns. 40,599 raw cases → 199 orbits under the relabelling group
(S3 classes × per-class swaps × transpose). Singular 4.4.0 (official tarball
in ~/workspace/bin). Control: the same pipeline reproduces (2,3): 56/56 dim 0.

## Result
144 of 199 orbit cases computed: **none has dim 0** (48 dim 1, 58 dim 2,
16 dim 3, 18 dim 4; 3 hit the 15-min timeout; 55 weakest cases not run —
they cannot change the conclusion). So the (2,3)-style necessary conditions
do NOT exclude (3,3): every computed configuration class has nonzero
solutions mod 10009.

## What the solutions are (case198, the most constrained finite case)
Linear part: rank 14, nullity 2 (a pencil). Quartic gcd on the pencil:
(s−t)(s+t)^3 → exactly two projective solutions:
- W = x^3y^2 + x^2y^3 − x − y = (x+y)(xy−1)(xy+1)
- W = −x^3y^2 + x^2y^3 − 2x^2y + 2xy^2 − x + y = (y−x)(xy+1)^2
Both are unions of (1,1) label graphs — artifacts, not irreducible
genus-1 curves. The positive dimensions elsewhere are likewise explained
by product artifacts, e.g. W = f(x)g(y) with disc(f) = disc(g) = 0 makes
all 12 fibre discriminants vanish identically, vanishes at any J covered
by the roots of f and g, and is singular at root crossings (free nodes).

## What closing (3,3) would need
An extra layer beyond the (2,3) conditions: classify the artifact families
(unions of (1,1) graphs, fibre-line products, f(x)g(y) products) inside
each case's solution set and show nothing else occurs (primary
decomposition / saturation), or add conditions that exclude reducible W.
That is a new work item, not a finish of this one.

Status: unaudited, no credit. The middle band is unchanged. Files:
g1_33_count.py, g1_33_orbits2.py, g1_33_mk.py, cases2/case*.sing/.out,
lincheck.py, extract198.py, identify198.py.
