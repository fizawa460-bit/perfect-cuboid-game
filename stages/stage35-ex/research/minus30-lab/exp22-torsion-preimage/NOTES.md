# EXP22 — Torsion-preimage certification (Step 1A) + rank-0 family hunt (Step 1B)

Origin: the Gemini × ChatGPT relay of 2026-11-21 (packet in
~/workspace/stage35-wall-packet/: GEMINI-RELAY1.md, CHATGPT-RELAY1.md,
GEMINI-RELAY2.md). After cross-critique the two converged on ONE experiment:
ChatGPT's pick (Dem'janenko–Manin map-independence over Q(t)) was argued down
by Gemini — independence is near-automatic from the (Z/2)^4 character
decomposition, and DM height bounds h(P) ≤ c1·h(t) + c2 cannot contradict the
trivial lower bound h(P) ≥ 2h(t) + O(1) unless c1 < 2. The surviving
experiment is the repaired 2-descent route:

- Step 1A: certify over Q(t) that the preimage in C_t of a quotient's generic
  torsion subgroup consists only of degenerate points.
- Step 1B: find explicit infinite families of t (congruence/factorization
  conditions) where that quotient has rank 0, giving unconditional emptiness
  U_t(Q) = ∅ on those families.

Trap-B check (one line): finite claim = the preimage computation below for a
named quotient class; moving number = number of quotient classes with a
certified torsion preimage (0 → 1 of 3); stop condition = Step 1A complete or
refuted for class II, then reassess before 1B.

## Phase 1a — the quotient maps are coordinate projections (exact)

The five quotients of 35-08 are the forgetful projections of
C ⊂ P⁴[x:y:p:q:d] (equations x² + αd² = p², y² + αd² = q², x² + y² = βd²,
α = ((t²−1)/(t²+1))², β = 4t²/(t²+1)², α + β = 1). Each projection lands on a
(2,2) genus-1 curve in P³; its Jacobian's j-invariant was computed from the
pencil determinant det(λM₁ + μM₂) (binary quartic, cross-ratio of the four
singular members) and matched symbolically (sympy, phase1.py) against the
EXP21 classes:

- forget d        → class III {E0}
- forget x, forget y → class II {E3 ≅ E1}
- forget p, forget q → class I {E4 ≅ E2}

The E4≅E2 and E3≅E1 collapses of EXP21 are exactly the x↔y and p↔q symmetries
of the family. The quotient map used below is π = (forget x) : C → F,
F : y² + p² = d², y² + αd² = q² in P³(y,p,q,d).

## Phase 1b — generic torsion of the three classes (exact)

Upper bound: specialization at t = 2 is injective on torsion (char 0, good
reduction); PARI elltors at t = 2 gives orders 8, 4, 8 for E4, E3, E0 fibers.
Lower bound: full rational 2-torsion over Q(t) (35-08) plus the halving
criterion over Q(t) ((r,0) ∈ 2E(Q(t)) iff both root differences are squares
in Q(t); square tests by factor parity, torsion_generic.py):

- Class I {E4,E2}: (α, 0) halvable — α = ((t²−1)/(t²+1))² and α+β = 1 are both
  squares in Q(t). Generic torsion = Z/4 × Z/2.
- Class II {E3,E1}: no 2-torsion point halvable (α+1 = 2(t⁴+1)/(t²+1)² is not
  a square in Q(t); −1, −α are not squares). Generic torsion = (Z/2)².
- Class III {E0}: (1, 0) halvable — differences 1 and α² are squares.
  Generic torsion = Z/4 × Z/2.

## Phase 2 — Step 1A for class II: POSITIVE, certified

Chart on F (d = 1): s = p/(1+y), Q = q(1+s²). Then
Q² = (1−s²)² + α(1+s²)² = (1+α)(s⁴+1) + 2(α−1)s², with rational point
O_F = (s,Q) = (1, 2γ), γ = (t²−1)/(t²+1), the image of the degenerate section
(y,p,q,d) = (0,1,γ,1). An explicit Weierstrass model with origin O_F was built
by Riemann–Roch: φ = (Q + 2γs)/(s−1)² ∈ L(2O_F) and
ψ = [Qs + P₂(s)]/(s−1)³ ∈ L(3O_F), P₂(s) = (2/(t⁴−1))·[(t⁴+1)(s³+s) − (t²+1)²s²]
(basis of L(3O_F) from the vanishing conditions at the conjugate point
O_F' = (1,−2γ); scripts phase2d–2h). Elimination gives, with
Y = ψ − (4φ + 8(t⁴+1)/(t⁴−1))/8:

    Y² ∝ φ · (φ + γ) · (φ + 2(t⁴+1)/(t⁴−1))        (up to a square factor),

and the model's j-invariant equals j(E3) exactly (sympy check in phase2h), so
this is E3 in an affine-equivalent model. The nonzero 2-torsion points sit at
φ ∈ {0, −γ, −2(t⁴+1)/(t⁴−1)}.

Pullback (phase2i): for each torsion φ-value c, solving Q = c(s−1)² − 2γs,
Q² = f(s) over Q(t) factors as (s−1)²(s+1)² (c = 0, −γ) resp. (s−1)⁴
(c = −2(t⁴+1)/(t⁴−1)). The genuine preimages in F:

- φ = 0:            (y,p,q,d) = (0,−1, γ,1),  Y = 0 ✓
- φ = −γ:           (y,p,q,d) = (0,−1,−γ,1),  Y = 0 ✓
- φ = −2(t⁴+1)/(t⁴−1): (y,p,q,d) = (0,1,−γ,1) = O_F', verified by series
  expansion at s = 1 (φ(O_F') = c₃, Y(O_F') = 0; phase2j + numeric check at
  t = 2,3,5 to 1e-12).

Together with the origin O_F = (0,1,γ,1): **the four torsion points of F are
exactly the four y = 0 points (0,±1,±γ,1).** The fiber of π over an F-point is
{x : x² = βd² − y²} (the remaining equation E1 then follows from α+β = 1), so
over each torsion point y = 0 gives x² = β, x = ±2t/(t²+1):

**π⁻¹(E3(Q(t))_tors) in C consists of exactly the 8 degenerate sections
[±β' : 0 : ±1 : ±γ : 1] (β' = 2t/(t²+1)) — all with y = 0, over Q̄(t) already,
hence with no other points in any specialization. Step 1A for class II is
PROVED.**

Consequence (the usable form): for every rational t0 > 1 such that
E3_{t0}(Q) is exactly (Z/2)² (rank 0 and no torsion growth), every rational
point of C_{t0} is one of those 8 sections, i.e. U_{t0}(Q) = ∅ unconditionally.

Torsion growth analysis for E3_{t0} (t0 > 1, smooth fiber):
- Order 4: by the halving criterion at t0, an order-4 point exists iff
  2(t0⁴+1) is a square in Q, i.e. t0⁴ + 1 = 2w². By Fermat's classical theorem
  (x⁴ + 1 = 2y² has only the solutions x = ±1; equivalently 1 is not a
  congruent number) this happens only at t0 = ±1 — singular/excluded.
  Growth to Z/2×Z/8 is thereby also excluded.
- Order 3: NOT excluded by this analysis. By Mazur, the only remaining
  possible growth is (Z/2)² → Z/2×Z/6. Any Step 1B family must exclude
  3-torsion growth separately (e.g. a rational 3-torsion point forces
  3 | #E3_{t0}(F_p) at every good prime p — a checkable congruence condition).

## What remains

- Step 1A for classes I and III: same programme, but the generic torsion is
  Z/4×Z/2 (8 points), so the order-4 points and their preimages must also be
  computed. Not done.
- Step 1B (not started): 2-descent on the integer model of E3_{u/v},
  Y² = X(X − (u²−v²)²)(X + (u²+v²)²). Root differences are (u²−v²)²,
  (u²+v²)² and 2(u⁴+v⁴), so the Selmer square classes are generated by prime
  divisors of (u²−v²), (u²+v²), 2(u⁴+v⁴) — as Gemini predicted from the branch
  locus. Target: explicit congruence classes (mod small primes, with parity /
  factorization side conditions) forcing dim Sel⁽²⁾ = 2, hence rank 0, plus a
  3-torsion-growth exclusion, verified numerically on the first dozens of
  primes per class.

Scope honesty: this does not move the wall T35-R3-PHYS-EMPTY and meets no
Stage35 reopen condition. It converts "rank 0 of one quotient at t0" into
"U_{t0}(Q) = ∅" with no further per-fiber work, and Step 1B — if it succeeds —
would give the first unconditional emptiness theorem for an explicit infinite
set of parameters t0 > 1. No credit claimed.

## Step 1B — rank-0 families

### Class II (E3): IMPOSSIBLE, proved

The x=0 degenerate sections of C map under forget-x to sections of E3 over
Q(t). For the section from [0 : β' : γ : 1 : 1], the Phase-2 model and the
isomorphism X = γφ + α, Y_E3 = 2γ²·Y (check: γ³/d = 4γ⁴ is a square for the
model's twist d = (t²+1)/(4(t²−1))) give the specialization at t = 2 as
(12/5, −102/25) ∈ E3_2(Q), verified on the curve. E3_2(Q)_tors = (Z/2)² has
only Y = 0 points, so this specialization is non-torsion; hence the section
has infinite order and rank E3(Q(t)) ≥ 1. E3 is non-isotrivial, so by
Silverman's specialization theorem rank E3_{t0}(Q) ≥ 1 for all but finitely
many t0. Rank-0 fibers of E3 are finite in number: **no infinite rank-0
family exists for class II, and Step 1B is dead for E3** — not for lack of
technique but because the degenerate sections themselves are non-torsion in
this quotient. Scout consistency (PARI ellrank, 1965 fibers u,v ≤ 80):
rank ≥ 1 certified for 1685, rank 0 certified for none, 280 uncertain.
Consequently the Step 1A consequence for class II is moot in family form.

### Classes I (E4) and III (E0): generic rank 0 indicated; torsion growth impossible

Scouts (PARI ellrank, i.e. the 2-Selmer bound): E4 has 1512/4385 certified
rank-0 fibers (u,v ≤ 120), E0 has 89/277 (u,v ≤ 30). Every degenerate-section
image tested at t = 2 is torsion (class I: (24/25, ±24/25) of order 4,
(−6/25, ±6/25) the order-4 generator, the origin, a 2-torsion point;
class III: (34/25, 306/625) of order 4). No non-torsion section is known for
E4 or E0; generic rank 0 is indicated but not proved here.

**Torsion growth is impossible for both classes, for all t0 > 1 (proved).**
Generic torsion is Z/4×Z/2. By Mazur, growth would require Z/4×Z/4, Z/8×Z/2,
or an extra 3-part (e.g. Z/12×Z/2 — not in Mazur's list). Z/4×Z/4 needs a
second halvable 2-torsion point; for E4 the points (0,0) and (−β,0) have a
root difference equal to −1 times a square, and for E0 the same −1 occurs —
never halvable. Order 8 needs the order-4 point halved: for E4 this forces
γ0 = (t0²−1)/(t0²+1) ∈ Q², i.e. t0⁴ − 1 ∈ Q², and w² = t⁴ − 1 has only
t = ±1 in Q (Fermat); for E0 it forces 2α0 ∈ Q², impossible since α0 is a
square in Q and 2 is not. Hence E4_{t0}(Q)_tors = E0_{t0}(Q)_tors = Z/4×Z/2
for every t0 > 1. So for these classes a rank-0 certificate at t0
(dim Sel⁽²⁾ = 2) gives E_{t0}(Q) = generic torsion exactly, with **no**
side conditions — unlike class II, where Z/2×Z/6 growth remains a caveat.

The E4 2-descent (integer model Y² = X(X − (u²−v²)²)(X + (2uv)²)) has all
root differences ±squares, so after rescaling the homogeneous spaces are the
universal system d1Z1² − d2Z2² = 1, d2Z2² − d3Z3² = −1, d3Z3² − d1Z1² = 1,
with (d1,d2,d3) squarefree, d1d2d3 = □, supported on primes dividing
2uv(u²−v²)(u²+v²). At an odd prime ℓ dividing exactly one di, local
solubility is equivalent to Legendre conditions: ℓ|d1 ⇒ (d3/ℓ) = (−d2/ℓ) = 1;
ℓ|d2 ⇒ (d1/ℓ) = (d3/ℓ) = 1; ℓ|d3 ⇒ (−d2/ℓ) = (−d1/ℓ) = 1. The torsion image
is spanned by (−1,−1,1) and (A(A+C), AC, C(A+C)) with A = u²−v², C = u²+v².

**Why no explicit infinite family is proved.** Rank 0 is not
congruence-controlled: in the u,v ≤ 120 grid, every class of t mod 32
(v odd), every parity class and every tested parametric line
(u = 2v±1, 3v±1, 3v+2, v = 1) contains both rank-0 and rank-≥1 fibers, at
~35% rank-0 density. The separating conditions are the Legendre conditions
above at the varying prime divisors of uv(u²−v²)(u²+v²). Parametrizations
forcing those primes into a finite set are S-unit-finite; parametrizations
forcing primality-type conditions have unprovable infinitude. Status:
Step 1B is effective per fiber (PARI Selmer bound) but its explicit-family
form remains OPEN for classes I and III.

## Step 1A for classes I and III: POSITIVE, certified (2026-11-21)

Same programme as class II, with explicit models built directly (the
conjugate-point vanishing is solvable in closed form because the quartics
are even in the chart parameter).

Class I (pi = forget p). Chart (d = 1): s = y/(x + beta'), Q = q(1 + s^2),
Q^2 = alpha s^4 + (2 alpha + 4 beta) s^2 + alpha, origin (0, gamma) = image
of (beta', 0, gamma, 1). With A_I = gamma (alpha + 2 beta)/alpha:
phi = (Q + gamma)/s^2 in L(2O), psi = (Q + A_I s^2 + gamma)/s^3 in L(3O).
Model Y^2 = d * cubic(phi), d = (t^2 + 1)/(2(t^2 - 1)), j = j(E4) exactly.
2-torsion phi-values {gamma, -gamma, -(t^4 + 6t^2 + 1)/(t^4 - 1)},
corresponding to the F_I points (-beta', 0, gamma, 1), (-beta', 0, -gamma, 1),
(beta', 0, -gamma, 1) (the origin is (beta', 0, gamma, 1)). Order-4
phi-values gamma +- 2, pulling back to s^2 = 1, i.e. the four points
(0, +-beta', +-1, 1). Lifts (p^2 = x^2 + alpha = 1 or alpha, both squares):
pi_I^{-1}(E4(Q(t))_tors) = exactly the 16 degenerate sections
([+-beta' : 0 : +-1 : +-gamma : 1] and [0 : +-beta' : +-gamma : +-1 : 1]).
Method note: the third 2-torsion root also has square difference-product,
but its halves' fibers give s^2 = -(t+1)^2/(t-1)^2 and -(t-1)^2/(t+1)^2 --
the class -1 blocks rational points, consistent with tors = Z/4 x Z/2.
The gamma-halves were confirmed by an explicit duplication at t = 2
(X(2P) = 3/5 = gamma(2)).

Class III (pi = forget d). Chart (p = 1): lines through the origin's conic
point give m with x = -2 beta' gamma m/(1 + alpha m^2),
y = beta'(1 - alpha m^2)/(gamma (1 + alpha m^2)), Qt = gamma q (1 + alpha m^2),
Qt^2 = (1 - alpha m^2)^2 + 4 alpha^3 m^2, origin (0, 1). With
A_III = alpha (2 alpha^2 - 1): phi = (Qt + 1)/m^2, psi = (Qt + A_III m^2 + 1)/m^3,
j = j(E0) exactly. The four 2-torsion points are (0, +-beta', gamma, +-1)
in (x, y, p, q); the halvable root is phi = alpha, its halves pull back to
m^2 = (t^2 + 1)^2/(t^2 - 1)^2, i.e. the four points (+-beta', 0, 1, +-gamma).
Lifts (d^2 = (x^2 + y^2)/beta = 1): pi_III^{-1}(E0(Q(t))_tors) = exactly the
16 degenerate sections. Scripts: phase3b/3c/3d (class I), phase4 (class III).

### The resulting emptiness theorem

For classes I and III, torsion growth at specializations is impossible
(Step 1B section), pi is finite flat of degree 2, and torsion specialization
is injective in characteristic 0 with equal groups (Z/4 x Z/2) at every
t0 > 1. Hence the generic preimage computation specializes: **for every
rational t0 > 1 with rank E4_{t0}(Q) = 0, and likewise for E0_{t0}, one has
U_{t0}(Q) = empty, unconditionally.** Rank 0 at a given t0 is certified by
dim Sel^(2) = 2 (PARI ellrank bound 0); 1512 such t0 for E4 (u, v <= 120)
and 89 for E0 (u, v <= 30) are already certified. This is the first
unconditional emptiness criterion for this family that covers an explicit,
individually certifiable set of parameters of positive density (~35%).
Whether the certified set is infinite is expected (generic rank 0 plus
thinness of the rank-jump locus) but is NOT proved here; generic rank 0 of
E4/E0 over Q(t) remains open. The wall T35-R3-PHYS-EMPTY (all t at once) is
untouched, no Stage35 reopen condition is met, and no credit is claimed
toward it.

## Goal decomposition of T35-R3-PHYS-EMPTY (recorded 2026-11-21, at the user's request to split the goal)

The goal "U_t(Q) = empty for all t > 1" splits by the ranks of the two
usable quotients (class II never splits anything: rank E3(Q(t)) >= 1):

- Piece S (settled by EXP22): rank E4_t = 0 or rank E0_t = 0 (each
  certifiable per t). On the common scout grid (u, v <= 30, 277 fibers):
  E4 rank 0 in 43.0%, E0 rank 0 in 32.1%, settled by either in 61.4%.
- Piece H (hard core): rank E4_t >= 1 AND rank E0_t >= 1 (30.0% certified
  on the same grid; ~9% undecided by the scouts). Here quotient points
  exist; emptiness requires showing they do not lift to C_t. Every further
  split attempted so far fails to shrink H in kind: congruences do not
  control rank (Step 1B), single-prime obstructions cannot be witnesses
  (EXP20), the class-II quotient has generic rank >= 1 (Step 1B).
- What a further split of H requires: a point of C_t is a compatible tuple
  of quotient points (fiber-product / (Z/2)^4-character structure). The
  candidate next piece is to write the compatibility condition explicitly
  as a finite Selmer-type condition, then look for subfamilies of H where
  it fails for a visible reason. This is a reformulation of H, not yet a
  reduction of it; the missing uniform theorem is exactly a tool that
  would split H. The goal value (the missing theorem) is unmoved by the
  S/H split; the split only shrinks the unsettled share of parameters.
