# EXP21 — Elliptic quotient isogeny check (Stage35 family TS-S-R3-Q1)

Date: 2026-11-21. Trigger: multi-AI wall packet — ChatGPT prioritised "check isogeny
relations among the five elliptic quotients"; Gemini computed an isomorphism collapse
E^(2) ≅ E^(3) in its Q3 while claiming "pairwise non-isogenous" in its Q1.
Question: what are the isomorphism / isogeny classes over Q(t) of the five quotients
in the repo's source-locked models (35-08, González-Jiménez 2015 formulas)?

## Models (repo 35-08, α=((t²−1)/(t²+1))², β=4t²/(t²+1)², α+β=1)
E4: Y²=X(X−α)(X+β)   E3: Y²=X(X−α)(X+1)   E2: Y²=X(X−β)(X−1)
E1: Y²=X(X−(α+1))(X−1)   E0: Y²=X(X−(1−α²))(X−1)
Transcription verified: Δ=16·disc(f) reproduces all five discriminants in
35-08/elliptic-quotient-structure.json exactly (quotient_check.py).

## Result (exact)
Three isomorphism classes over Q(t) itself:
- A = {E4 ≅ E2}, isomorphism X ↦ X+β (exact polynomial identity in Q(t)).
- B = {E3 ≅ E1}, isomorphism X ↦ X+1.
- C = {E0}.
j-invariants are nonconstant rational functions; the two identities above were
verified symbolically, and fiber traces at t=2 agree within each pair at all
10 test primes (control).

The three classes are pairwise NON-isogenous over Q̄(t). Proof: a Q̄(t)-isogeny
implies a cyclic one of some degree n; it gives a rational map P¹ ⇢ Y_0(n) that
extends to a morphism P¹ → X_0(n) (properness), nonconstant since j is
nonconstant; evaluating at t=2 (finite j, smooth fibers, hence a non-cuspidal
point) yields a Q̄-isogeny of the t=2 fibers, forcing equal Frobenius traces
a_p at every good prime. Computed a_p at t=2 for p ∈ {7,11,13,19,23,29,31,37,41,43}
(iso_and_isogeny.py): every cross pair differs at 5–8 of the 10 primes. Contradiction.
Independent confirmation: Φ_ℓ(j_i,j_k) ≢ 0 in Q(t) for all prime ℓ ∈ {2,3,5,7,13}
and all cross pairs (PARI polmodular; these are exactly the primes with
genus(X_0(ℓ))=0).

## Consequence
With 35-08's Jac(C) ∼ E0×E1×E2×E3×E4 (up to isogeny), the true decomposition is
Jac(C_t) ∼ A² × B² × C over Q(t). Specialization ranks obey
rank Jac(C_t0) = 2·rank A(t0) + 2·rank B(t0) + rank C(t0).
35-08 recorded "five exact elliptic quotient families" without the pairwise
isomorphisms; this completes/corrects that structure record.

## Adjudication of the AI claims
- Gemini "a collapse exists": CONFIRMED in substance — two pairs collapse, over
  Q(t) itself (stronger than an isogeny collapse). Its label pairing does not map
  1:1 onto repo labels (different derivation); repo-label collapses are (E4,E2), (E3,E1).
- Gemini Q1 "pairwise non-isogenous over Q(t)": REFUTED.
- ChatGPT's suggested direction (quotient isogeny structure) was the right pointer;
  its hoped-for payoff (a simultaneous-lifting obstruction) is NOT delivered by
  this computation — the decomposition constrains such an argument's shape but
  rank jumps of A, B, C under specialization remain uncontrolled.

## Scope / credit
Exact structure fact about the family. No uniform control of specialization-new
points; T35-R3-PHYS-EMPTY untouched; no Stage35 material-reopen condition met;
no theorem credit. Scripts: quotient_check.py, iso_and_isogeny.py, modular_check.py.
