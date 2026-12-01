# −30 lab ledger — tried / untried / results (started 2026-11-21)

Purpose (user, 2026-11-21): try small things against the −30 wall, failure
expected, and RECORD each attempt so the same thing is never retried as new.
This ledger is the do-not-repeat list. Entries: date, what was tried, exact
setup, result, verdict. No E1/endpoint credit is claimed by anything here.

## Ground facts (from repo, audited)
- Target: c_Cl = 0 for K (deg 105, sig (7,49), root disc ≈ 44.5), or rank
  J(Q) ≤ 9. Sel2 dim = 9 + c_Cl; −30 source forces rank ≥ 10.
- row381: c_Cl = 0 under quadratic Hecke GRH (conditional, kept conditional).
- row383: Gal(L/Q) = S_105 certified; unramified quadratic E/K ⇒ E∩L = K,
  Gal(EL/Q) = W(D_105). Unconditional explicit formula: c_Cl ≥ 1 ⇒ some
  nontrivial quadratic Hecke χ has an L-zero in 3 bands (Re > 0.562/0.572/
  0.605, |Im| < 2.12). Score ≈ +0.009886 vs threshold 49/5000, gap 29/1000.
- row384: c_Cl ≥ 2 ⇒ among χ1, χ2, χ1χ2 one has a zero in Ω2 (Re > 0.63,
  |Im| ∈ (0.26,0.77) ∪ (1.03,1.46)). Open obligations stated by the repo
  itself: ZF2 (zero-freeness in Ω2) and δ★ Sel4 non-lift. "次は ZF2 と
  δ★ の4リフトを具体的に検査する" (row384 PROOF §, final paragraph).
  [EXP16 annotation, 2026-11-21: the quoted sentence is confirmed as
  row384's statement, but as a description of the CURRENT open state
  it is superseded in part — the δ★ inspection was executed (rows
  385–387; EXP04/EXP15) and ended UNDETERMINED with a named blocker;
  only ZF2 remains untouched. See exp16-resync/NOTES.md, G4.]

## Already tried (do not redo as new)
- T1. Prime-ideal-by-prime-ideal killing of Cl/2 (R3 rows 370–393):
  878 small primes (norm ≤ 6768), formal residual 181. Generation
  certificate needs all primes < 2^94. DEAD as a finishing method.
  [EXP16 annotation, 2026-11-21: 181 (and zero count 628) are the
  AUDITED row393 endpoint. The repo's current recorded state also
  includes an owner-authorized, UNAUDITED resumption
  (2026-11-10, PR #1861, research/r3-row393-resume-20261110/,
  waves 1–6) that moved the same presentation to residual 175 /
  zero 636 and killed P_(827,0); head is now P_(953,0). Verdict
  unchanged — every wave restates generation uncertified and
  exclusions 0. Quote 181/628 only as the row393 endpoint. See
  exp16-resync/NOTES.md, D1/T1.]
- T2. Odlyzko/discriminant comparison, unconditional: root disc 44.5 vs
  unconditional bound ≈ 23.9 for this signature. DEAD (gap ~2x in constant).
- T3. Analytic score method under "uniform nonnegativity, no extra lower
  bound for unknown terms" (04-minus30 barrier): score stays < −0.000142
  even with 800k primes, in THAT normalization. (Different normalizations
  are E2/E5 below, not this.)
- T4. Single-character explicit formula (row382 rectangle → row383 three
  bands, cosine modulation, 20 weights, lengths 229/25 + 397/200×2 +
  56/125×3, support T = 7237/500, Hadamard at σ = 7/5, ε = 1/100).
- T5. Three-character average (row384: χ1, χ2, χ1χ2; odd-power uniform
  bound −1/3 at undetermined primes). Gave Ω2 for c_Cl ≥ 2.
- T6. Galois-closure genus constraint (row383 §5): consumed, output was
  the W(D_105) restriction, not c_Cl = 0.
- T7. Class-group computation algorithms (Biasse–Fieker etc.): output
  would be GRH/heuristic-conditional = same status as row381, and
  |disc| ≈ 10^173 is out of practical range. Scouted 2026-11-21, DEAD.

## Trap-B gate (added 2026-11-21, after the user's TRAPS.md / trap-B question)
- Before starting any new experiment, write down in one line: (1) the
  finite claim or range-limited theorem it aims at, stated before the
  run; (2) the certified number that must move, and by how much, for
  the run to count as progress (not a paraphrase); (3) the stop
  condition — "small side done, remainder OPEN" — at which the
  experiment is closed rather than polished further. If a run moves no
  certified number, record it as trap-B-shaped and do not re-run the
  same family with new angles. This gate does not change the freeze
  judgement; it is ledger discipline only.

## Trap-B assessment at programme level (recorded 2026-11-21, user
## judgement RESERVED — this entry records the discussion, not a stop)
- The user pressed the question: is the lab's polishing programme
  trap B after all? Quantified yardstick agreed in the discussion:
  the goal-connected number is the ratio between the deficit of the
  BINDING (weakest) necessary band and the literature zero-free
  deficit (≈1.1–1.4×10⁻⁴, EXP03). Baseline vs after EXP14:
  c_Cl ≥ 1 binding band 0.562 → 0.564, ratio ≈3130× → ≈3110×
  (0.5% movement); c_Cl ≥ 2 and ≥ 3 binding bands moved ≈3%. In
  orders of magnitude the ratio has NEVER moved — not in this lab,
  and not since row383/384 set it at ≈3000× on 2026-11-07. The
  large movements reported (gaps ×12–×200, band 3 0.605 → 0.680,
  scores, moments) are internal certificate slack or the position/
  thickness of the wall, not distance-to-goal. Exceptions that were
  NOT wall measurement: corrections of false walls (EXP05 patch,
  EXP06 band verdict, EXP14 baseline-shift conditioning).
- Muse's position after the discussion: individual experiments
  were not paraphrases (each produced new certified statements,
  false-wall corrections, or frontier closures), but the programme's
  overall shape — tractable side completed and polished, core OPEN
  and untouched — matches trap B's avoidance condition ("small side
  done, remainder OPEN"). The earlier flat verdict "not trap B"
  relied on the letter of the definition and is corrected here.
- Reporting rule adopted: every future lab report must carry the
  goal-connected yardstick (binding-band ratio) alongside internal
  metrics, and must not frame internal-metric gains as approach
  toward closure.
- The user recorded this assessment but RESERVED the decision on
  whether to stop the test-function family. This entry is not a
  stop order; the family is neither continued nor closed by it.

## Untried experiment queue
- E10. Depth-capped repulsion retry (new fixture family): change
  support/degree so a future test function meets EXP07 §5's criterion
  (−min_R Re φ < G_N/4; EXP05 7-char: min > −10.67 vs actual −19.92).
  SCOUT DONE 2026-11-21 (EXP12, float only): shortening lengths DOES
  shallow the depth (×0.85 → −9.47, passes the criterion on paper),
  but with inherited weights every shallowing variant breaks exterior
  positivity at the band-1 top edge t ≈ 0.77 (min g −0.08 at ×0.95
  … −3.08 at ×0.80), so the cheap path is DEAD — do not run the full
  verifier on length variants with inherited weights. FULL
  EXPERIMENT DONE 2026-11-21 (EXP13): LP redesign in six length
  families (×0.80–×0.95, redistribution, baseline control) — NO
  family reaches the criterion; best counting margin −10.03
  (baseline lengths) vs the > 0 needed, and every shortened family
  loses the score entirely to positivity repair (max repaired
  score < 0 from ×0.90 down). E10 CLOSED, negative, quantified —
  do not re-run E10 variants with new angles; a different
  test-function shape would be a new experiment, not a retry.
- E1. Baseline replay of row383 certificate in this environment. DONE
  (see log). Purpose: working harness for E2/E5/E6.
- E2. Test-function variations on the row383 harness: (a) Hadamard point
  σ ∈ {6/5, 8/5} instead of 7/5 — DONE, dead (EXP02a); (b) numerical
  re-optimization of the 20 cosine weights — DONE in full (EXP02b
  single-weight scout + EXP06 positivity-constrained LP with joint
  ε/threshold redesign, 2026-11-21): certified score 0.0098858898… →
  0.0103597391…, contradiction gap 29/1000 → 0.3518725 (×12.1), bands
  unchanged; ε ≲ 0.007 and band raising are dead in this family
  [the band-raising clause is SUPERSEDED by EXP11 (E9): it was an
  artifact of EXP06's relative LP form; the absolute-floor form
  certifies raised bands — see the EXP11 log entry. The ε ≲ 0.007
  clause is likewise relative-form-specific: EXP11 certifies
  ε = 1/500 at the original bands]. Do
  not retry weight re-optimization at these shifts/lengths; (c)
  different length splits at the same support — DONE (EXP08,
  2026-11-21): length multiset is essentially rigid; only a ×1.001
  support rescale helps (certified score 0.0099193768789228958…,
  gap 0.0476 in the baseline-weight configuration), the one
  score-positive split (E4) is positivity-dead with an LP frontier
  below candG at every ε, and the moment is exactly
  lengths-independent in this verifier. Nothing beats EXP06's
  candG gap 0.3518725. E2 is now FULLY DONE (a)+(b)+(c); do not
  retry length splits at these shifts/support.
- E3. ZF2 reality check: collect the best EXPLICIT zero-free regions for
  Hecke/Dedekind L-functions at log-conductor ≈ 400 (literature), compute
  the exact Re they reach at height ≤ 2.12, record the gap to 0.63.
  Expected outcome: negative (gap huge) — recorded so nobody retries.
- E4. δ★ 4-lift, place by place: SUPERSEDED by EXP04 (see log and
  exp04-delta-lift/NOTES.md). No single place can witness non-lift:
  the lift is a global Cassels–Tate condition, reduced by row385 to
  one class q★ ∈ Cl(O_K)/2Cl(O_K). Do not run place-by-place checks.
  [EXP16 pointer, 2026-11-21: EXP15 further superseded EXP04's
  step-(i) framing — δ★-first is provably blocked (row386), the
  η-first route is the live one (row387). See E12 / EXP15.]
- E5. More-character averaging: generalize row384 from 3 characters
  (−1/3) to 7 characters of a (Z/2)^2 subgroup... note: for c_Cl ≥ 3 use
  the 7 nontrivial characters of (Z/2)^3, odd-power bound −1/7 at
  undetermined primes. Expected: narrower necessary-zero bands for the
  c_Cl ≥ 3 case. Does not close −30 alone; shrinks the hard core to
  c_Cl ∈ {1, 2}. DONE (see log, EXP05): score 0.0524 → 0.0912, region
  narrowed to Re > 0.64 / 0.68 per band.
- E6. Deuring–Heilbronn repulsion variant: assume one χ HAS a band zero;
  derive widened zero-free regions for the others and feed back into the
  row384 average. DONE, NEGATIVE (EXP07, 2026-11-21): no repulsion is
  available from the row383/row384 test functions — the average couples
  characters only through one scalar budget (cannot localize the
  others' zeros), one deep zero orbit supplies 1.9x–2000x the whole
  budget (counting fails), and the classical full-group channel is
  vacuous (pole term 2φ(1/2) ≈ +90.7 > group budget ≈ 36.6). Do not
  retry with these test functions; the exact criterion a future
  depth-capped test function would need is recorded in EXP07 §5.
- E7. Tail extension: recompute first-degree prime counts for p up to
  10^7 (repo tail stops at 1,982,760) and re-run E2 with the longer tail;
  measures how much of the score is tail-limited. (Compute-heavy; the
  row383 verifier's --recount style path recounts only the stored range,
  so this needs new counting code: factor f mod p for ~664k primes.)
  DONE (EXP09, 2026-11-21): counting code reproduced the stored table
  byte-identically, extension to 10^7 counted (516,851 primes), and the
  gain is moment-only: moment 99.186384435239… → 98.455001521382…,
  score/bands exactly unchanged (structurally: score primes satisfy
  log p < support, all already tabulated). Via threshold redesign the
  certified gaps become base 0.029 → 0.039 and candG 0.3518725 →
  0.357165. The direction is within ≈0.248 of its absolute ceiling
  (LIMIT < B² caps the residual Chebyshev term at ≥ 0.5594); do not
  extend further.
- E8. Combination: apply EXP06's redesign machinery (LP weight
  re-optimization + ε/threshold redesign) to the row384/EXP05
  averaging test function φ384, 7-char first, then the original
  3-char fixture; compose EXP09's extended tail if clean. DONE
  (EXP10, 2026-11-21): certified on both targets — 7-char gap
  0.45 → 5.8983 at EXP05's bands and bands narrowed to
  0.65/0.76 (Pareto frontier); 3-char gap 0.7 → 3.98265 and Ω2
  narrowed to Re > 0.64/0.68. The EXP05 "genuine patch" was
  weight-dependent, not family-intrinsic. Do not re-run this LP
  family at these shifts/lengths: ε-frontier, Σ|b| saturation
  and the band-1 cap (c1 ≈ 0.16) are all mapped in EXP10.
- E9. φ383 band narrowing via EXP10's absolute-floor LP (the
  c_Cl ≥ 1 case; EXP06's relative form declared band raising
  dead — the verdict EXP10's φ384 finding reopened). DONE
  (EXP11, 2026-11-21): certified narrowings — band 3 threshold
  0.605 → 0.680, band 2 0.572 → 0.580 (0.585 in one point),
  band 1 0.562 → 0.564, joint points (0.562, 0.580, 0.680) and
  (0.564, 0.580, 0.640); at the original bands the gap rises to
  0.51708 (tail composed) at ε = 1/500, at a LOWER score than
  candG (0.006967 vs 0.010360 — same bands, more slack, not a
  stronger statement). Frontier mapped (band 1 caps c1 ≈
  0.066–0.067 at the deep patch; band 2 ≈ 0.09–0.095 alone;
  band 3 ≈ 0.18–0.20 alone; fixed-band ε-ladder plateaus at
  ε ≈ 0.0015–0.002, collapses at 0.001 under the tail-ratio
  cap; Σ|b| saturation ≈ 1.70). Do not re-run this LP family
  at these shifts/lengths.
- E11. New SHIFT SETS for φ384/φ383: every prior experiment
  (EXP06/08/10/11/13) kept the baseline shift set fixed; shifts
  are the one never-varied axis. DONE (EXP14, 2026-11-21):
  shifts are NOT verifier-locked (any rationals with a_0 = 0,
  0 < a_j < tail_height, Σb = 1, dominance, d_upper > 0 are
  legal), and the axis is real — the uniform step-1/5 respread
  over [0, 6] (F5, 31 shifts) beats EVERY EXP10/EXP11 record,
  all certified by full verifier runs: φ384 7-char fixed-band
  gap 5.8983 → 6.21855 and (0.65, 0.76) gap 0.3066 → 1.09065;
  3-char gap 3.98265 → 4.21365 and Ω2 (0.64, 0.68) gap
  1.3653 → 1.72230; φ383 fixed-band gap 0.51708 → 0.53283 (at
  a higher score) and the (0.562, 0.572, 0.680) point
  0.120915 → 0.147165. Frontier mapped: F4-sparse (11 shifts)
  is dead (max feasible score ≈ −0.445); the fixed-band
  ε-frontier (0.0325) is a (1/2, 12)-corner effect and does
  not move with shifts; (0.67, 0.72)/(0.66, 0.76) and the
  φ383 joint point (0.564, 0.585, 0.680) stay past the LP
  frontier in all families. Do not re-run these shift
  families; the only untried point left on this axis is a
  step-1/10 dictionary on [0, 6], with diminishing returns
  expected.
- E12. The q★ programme (row385 §7): decide δ★'s Selmer-4 lift
  via q★ ∈ Cl(O_K)/2Cl(O_K). DONE AS A FEASIBILITY AUDIT
  (EXP15, 2026-11-21): NOT executable from recorded data, and
  the blocker is sharper than EXP04 recorded. Rows 386–393
  restructured the programme: δ★-first CT computation is
  provably blocked at 2 (row386), the η-first route works
  (row387: 55-unit correction operator + one norm equation
  per basis η in the degree-10,920 root-pair field + Shukla
  Algorithm 2 + formula (7) decides q★ in BOTH directions),
  and the recorded relation closure provably contains no
  η (row388 theorem Γ̄ ∩ ℋ_nr = {0}, extended through
  row393). All downstream machinery was re-verified live in
  EXP15 (four-lift replay exact; unit-correction operator
  PASS; row387 certificate PASS; frontier388 reproduced
  488/332; verify_row388 recomputed the integer kernel
  certificate EQUAL to the recorded one — 4,143 × 4,966,
  rank 4,044, saturated, Principalizer exercised on the
  full even-valuation lattice basis). The single missing
  input: a certified exhaustive basis of Cl(O_K)[2] with
  witnesses I_i² = (α_i), equivalently an unconditional
  generation certificate for Cl/2 on a finite factor base.
  Generation is proved only for norm < 2⁹⁴ (~3×10²⁶ prime
  ideals vs 878 processed); on the 878 base, 181 formal
  directions remain (row393) and residual 0 there would
  still not certify generation. This is T1's wall in dual
  form. q★ remains UNDETERMINED; δ★ lift status unmoved;
  the ≈3100× ZF yardstick is not this programme's variable
  and is also unmoved. Do not re-run the machinery checks;
  the only continuation is the missing input itself.
  [EXP16 annotation, 2026-11-21: two scope corrections. (1) The
  "181 formal directions" and "(827, j=0) first remaining
  direction" are row393-scoped; the unaudited resume waves
  (see T1 annotation) killed (827,0) and moved the recorded
  presentation to residual 175 / zero 636, head P_(953,0).
  The missing-input verdict is unaffected. (2) The closure
  statement Γ̄ ∩ ℋ_nr = {0} is proved through row393 only;
  the waves added 4,619 independent relations afterwards and
  the intersection was not re-examined for the enlarged
  closure — do not quote it beyond row393 data. See
  exp16-resync/NOTES.md, D2/D4.]

## Experiment log
- 2026-11-21 EXP01 (E1): copied row383 to exp01-baseline/, decompressed
  row378_exact.json + tail CSV, ran verify_spectral383.py with
  python-flint 0.9.0 (venv /tmp/flintenv). Runtime 13 s. Result: replay
  output matches spectral383.json EXACTLY on all 14 certified values
  (score_lower 0.0098858898430937020…, moment 99.186384435239…, bands,
  rectangles). tail_recounted=false (stored tail table used, hashes
  checked by the harness). Verdict: harness works locally; E2/E5/E6
  variations can be run and compared against this baseline.
- 2026-11-21 EXP03 (E3): ZF2 reality check against published explicit
  zero-free regions (full write-up: exp03-zfr/ZFR-CHECK.md). Applied the
  best Dedekind-zeta regions to ζ_E (E/K unramified quadratic, n_E = 210,
  log d_E = 797.05; zeros of L(s,χ) are zeros of ζ_E). Best source:
  Das–Gaba–Lee–Savalia–Wong 2025 (arXiv:2506.19319), Thm 1.2 (small
  ordinate, A = 11.51910) and Thm 1.1 (C = 12.21124, 9.54177, −11.59548,
  4.57803); Kadiri 2012 and Lee 2020 are slightly weaker at these
  parameters. Result: literature boundary at band heights is only
  Re s ≥ 0.99986–0.99989 (deficit ≈ 1.1–1.4×10⁻⁴), vs ZF2's required
  Re s > 0.63 (Ω2) / 0.562 (row383 weakest band). Gap ≈ 0.370 in Re;
  deficit shortfall factor ≈ 2.7×10³–4.0×10³. Even the conditional
  Deuring–Heilbronn region (Das Thm 1.3) reaches only 0.99931, and
  Kadiri's Dirichlet R = 5.60 generously misapplied reaches only
  0.99955–0.99978. Exceptional-zero caveat checked and immaterial: the
  allowed exceptional zero is real (Im = 0), all band points have
  |Im| ≥ 0.26, and non-real small-ordinate zeros are excluded outright
  down to the computed boundary. Verdict: ZF2-from-literature is DEAD;
  do not retry unless constants improve by orders of magnitude.
- 2026-11-21 EXP02a (E2a): Hadamard point σ varied, everything else in
  fixture383.json identical to baseline (σ = 7/5: score_lower
  0.0098858898430937020…, moment 99.186384435239… < 100, bands Re >
  281/500, 143/250, 121/200). Copies in exp02a-sigma65/ and
  exp02a-sigma85/; only "hadamard_real_abscissa" edited; runtime ~9 s
  each.
  - σ = 6/5: verifier ABORTS, exit 1, no output JSON. AssertionError at
    verify_spectral383.py line 267: certified moment upper bound
    133.2333448343481425486… exceeds the fixture moment_threshold 100.
    Score and bands are never computed. Verdict: certificate breaks —
    σ = 6/5 badly worsens the Hadamard moment bound (99.19 → 133.23);
    dead as a drop-in variant.
  - σ = 8/5: verifier ABORTS the same way, exit 1, no output JSON.
    Moment upper bound 107.9495764860553089217… > 100. Verdict:
    certificate breaks — σ = 8/5 also worsens the moment bound
    (99.19 → 107.95), though less than 6/5; dead as a drop-in variant.
  - Note: baseline σ = 7/5 passes the moment threshold with only
    0.81 to spare, and BOTH neighbours fail, so 7/5 is at/near a local
    optimum of the moment bound in this fixture; the σ direction of E2
    is exhausted for single-field changes. (The threshold 100 is not a
    free knob: it pairs with ε = 1/100 in the contradiction
    −ε·Mχ > −1, so rescuing a variant would mean redesigning ε and the
    band rectangles together — that would be a different experiment,
    not E2a.)
- 2026-11-21 EXP04 (E4): δ★ 4-lift inspection. Full details:
  exp04-delta-lift/NOTES.md. (1) Replayed verify_four_lift_target384.py:
  output matches four_lift_target384.json EXACTLY (δ★ mask
  0x4125e122ae5103, local code 0x44b88774c94772d6bc5c8f05827, real
  signature 0x1e, dyadic obstruction 0, NOT_DETERMINED). (2) E4's
  premise is VOID: no single place can witness non-lift. The
  Bockstein obstruction ∂_v vanishes on local Kummer classes at
  every v, and b_v ∘ κ_{4,v} = κ_{2,v} implies every local
  Selmer-2 class lifts to a local Selmer-4 class; row385 §6 indeed
  proves the global H^1(Q, J[4]) lift of δ★ exists unconditionally.
  Place-by-place lift checks should NOT be run. (3) The decision is
  purely global (row385, audit PASS_SCOPED_DEPENDENT per row386):
  CT pairing b has rad(b) = im(Sel4 → Sel2), b ≡ 0 on the 9-dim
  unit Selmer 𝒰, and lift ⟺ q★ = 0 for a single class
  q★ ∈ Cl(O_K)/2Cl(O_K) defined by χ(q★) = (−1)^{b(δ★, η_χ)}.
  Non-lift would give rank ≤ 7 + c_Cl (−30 ⇒ c_Cl ≥ 3).
  (4) Independent check done here: row385 §3's finite certificate
  recomputed from scratch — alternating forms on F_2^9 (36 comps),
  radical conditions from the 8 known classes (cf, a1, 49, 0e, a8,
  6b, f6, 51) have rank 36, only solution b = 0; rank(known) = 8,
  rank(known + δ★) = 9. Confirms b|_𝒰 = 0. (5) Exact blocker
  (row385 §7's own programme, not yet done): construct q★'s
  representative ideal 𝔞★ from the CT functional λ★ (needs an
  explicit cocycle for the H^1(J[4]) lift + local corrections),
  then test [𝔞★] in the recorded relation lattice. Asymmetry: the
  lattice can only PROVE q★ = 0 (δ★ lifts, route closes with no
  gain); proving q★ ≠ 0 needs an explicit unramified class
  η ∈ ℋ_nr with b(δ★, η) = 1, i.e. the dual of T1's generation
  wall. Obligation NOT discharged; no credit claimed.
- 2026-11-21 EXP05 (E5): row384 averaging generalized from 3 characters
  to 7 (c_Cl ≥ 3 case). Full write-up: exp05-avg7/NOTES.md. Baseline
  row384 replayed byte-identical (45 s, --recount-tail 4). Change: only
  the fixture field number_of_nontrivial_characters_in_average 3 → 7
  and the verifier's assert (lab copy only); the odd-power bound at
  undetermined primes improves −1/3 → −1/7 (if the F2³ pattern w ≠ 0,
  exactly 3 of the 7 nontrivial characters give +1 and 4 give −1).
  New certified score ≥ 0.0911527542420397790… (was
  0.0523946411808995256…), prime term ≥ 0.4079279534386562419…, moment
  unchanged 99.186384435239… < 100. Narrowing (6 candidates): uniform
  Re raises c = 3/20, 17/100, 1/5, 1/4 all FAIL in band 1 (subdivision
  depth 42 near u → c, t ≈ 0.71–0.75); pointwise diagnostic (not a
  certificate) shows a genuine Re φ < 0 patch at t ≈ 0.55–0.65 for
  u ≥ 0.15, so band 1 caps at c = 7/50 and band 2 at c = 9/50 for this
  test function. Mixed candidates PASS: cand6 certifies, for c_Cl ≥ 3,
  at least one of the 7 characters has a zero with Re > 16/25 = 0.64 on
  |Im| ∈ (13/50, 77/100) or Re > 17/25 = 0.68 on |Im| ∈ (103/100, 73/50)
  (threshold and ε raised to 9/100, contradiction gap 9/20; outputs
  exp05-avg7/avg7_result.json, fixture_avg7_narrowed.json). |Im| bands
  unmoved — shrinking them is blocked by the same φ patch. Verdict:
  real but modest sharpening of the c_Cl ≥ 3 necessary condition;
  −30 NOT closed, no exclusion; hard core remains c_Cl ∈ {1, 2} plus
  ZF-type zero-freeness in every case.
- 2026-11-21 EXP02b (E2b): cosine-weight re-optimization scout. Full
  write-up: exp02b-weights/NOTES.md. Harness reproduced the baseline
  exactly (score 0.009885889843093703, moment 99.186384435239). Findings:
  (1) the score is affine in the weights (dscore(+delta) = -dscore(-delta)
  exactly in every tested move), so score-only optimization is degenerate
  -- it points toward killing the modulation (w0 -> 1); the weights are
  chosen against exterior positivity, not score. (2) Dominance margin
  w0 - sum|b_i| = 0.001998 at baseline, so +0.01 on any positive weight
  breaks the verifier's dominance assert. (3) Best score candidate
  (shift 51/20, delta=-1/50, score-only 0.066658) passed score/moment in
  the FULL verifier but FAILED check_exterior at depth 42, u->1/2,
  t~=1.70 (top of the gap below band 3). Uniform scaling x0.9 / x0.8
  raised the score only +0.00227 / +0.00454; x1.1 / x1.2 break dominance.
  Coverage: single moves delta in {+-1/100, +-1/50} for idx 1-11 only
  (scout killed by 280 s timeout before idx 12-19). Verdict: single-weight
  direction EXHAUSTED, do not retry; a positivity-constrained
  optimization remains unattempted and is a different experiment.
- 2026-11-21 EXP06 (E2b, full): positivity-constrained LP re-optimization
  of the row383 weights + joint ε / threshold redesign. Full write-up:
  exp06-e2b-weights/NOTES.md. Method: exact affine gradient extracted
  with the verifier's own interval arithmetic (score = C + Σ g_j b_j,
  all g_j < 0; affine recon matched certified score to 7e-17); float
  φ evaluator validated vs phi0_series (worst err 1.8e-15); LP
  (HiGHS) maximizing score subject to pointwise-relative positivity
  vs baseline-at-ε, dominance ≥ 0.001, tail ratio ≤ 0.95ε; candidates
  rationalized to 1e-6 and judged ONLY by the full rigorous verifier.
  CERTIFIED PASSES (bands unchanged in all): candC (ε=9/1000) gap
  0.13629, candC2 gap 0.14679, candD (ε=17/2000) 0.191135, candD2
  0.201635, candE (ε=1/125) 0.24598, candF (ε=3/400) 0.306075, candF2
  0.316575, candG (ε=29/4000, score_thr 51/5000, moment_thr 9919/100)
  score_lower 0.0103597391213032410…, gap 140749/400000 = 0.3518725
  (baseline 0.029, ×12.1). ε and moment_threshold are legitimate
  redesign knobs (PROOF §4: ε is a free constant policed by exactly
  the verifier's asserts; 99.1863844352390… < 9919/100). FAILURES:
  candA/candB (grid-v1 LP, ε=0.0075/0.007) died in check_exterior at
  depth 42, band-1 top edge u→0.062, t≈0.687–0.689 — grid v1 never
  sampled u=0.062 (flaw found and fixed in grid v2); candH (ε=0.007,
  v2, slack 8e-4) died at u→1/2, t≈3.3077 in the [2.12,8] gap
  rectangle. LP frontier (v2): ε=0.007 infeasible at slack ≤4e-4,
  ε=0.0075 needs slack ≥4e-4. BAND RAISING DEAD: float scan goes
  negative immediately past each u_max (cliff at t≈0.68/1.37/2.01),
  and LP with all bands +0.01 is infeasible at slack 5e-5 and 2e-4.
  Verdict: E2(b) DONE with a real certified improvement (score +4.8%,
  gap ×12.1, same bands); the remaining headroom in this fixture
  family is negligible (float score ceiling ≈0.0104 under rigorous-
  plausible positivity). −30 NOT closed; no exclusion; hard core
  unchanged. [SUPERSEDED IN PART by EXP11 (E9, 2026-11-21): the
  "BAND RAISING DEAD" verdict above and the ≈0.0104 ceiling were
  artifacts of the relative LP form + grid v2 resolution. The
  absolute-floor form on a 742,597-point grid certifies raised
  bands (0.562/0.572/0.605 → up to 0.562/0.572/0.680 and
  0.564/0.580/0.640) and a fixed-band gap of 0.51708 at ε = 1/500.
  See the EXP11 log entry and exp11-phi383-bands/NOTES.md.]
- 2026-11-21 EXP07 (E6): Deuring–Heilbronn repulsion variant. Full
  write-up: exp07-e6-repulsion/NOTES.md. The assumed zero can only
  enter through the derived budget Σ_{χ∈X} Z_in(χ) ≤ −G_N (the
  verifier has no slot for it). Certified budgets G_N: row383 per-char
  0.046155 (baseline) / 0.368671 (candG); row384 G_3 = 6.089742;
  EXP05 7-char G_7 = 42.696610 (base ε=7/200) / 4.509852 (cand6).
  Three obstructions, all quantified. (1) STRUCTURAL: one scalar
  budget cannot localize the other characters' zeros — for any proper
  subregion R' with inf Re φ < 0 outside it, unbounded multiplicities
  at one deep point satisfy the budget with the others zerofree in R';
  the only localization the formalism gives is the positivity region,
  which is assumption-independent. φ383/φ384 negative patches coincide
  (both minima at (u,t)→(0.5,0.44)), so two functions do not rescue
  it. (2) COUNTING FAILS: min Re φ over the band regions (arb point
  evaluations, verifier's own phi0; rigorous at sampled points) is
  −19.920 for φ384 on Ω2 (at u=0.5, t=0.435; band 2 only −1.742) and
  −24.191/−24.203 for φ383 baseline/candG, so one zero orbit supplies
  c_max = 79.68 (φ384) / 96.8 (φ383) of negativity vs budgets above:
  ratios G/c_max = 0.0005 (383 base), 0.0038 (candG), 0.076 (row384),
  0.536 (EXP05 base — closest), 0.057 (cand6), all < 1. Assumed-zero
  shift c1 = −4 Re φ(ρ1) ranges over [−18.9, +79.7] on Ω2 and never
  localizes. (3) CLASSICAL DH CHANNEL VACUOUS: full-group average
  {1,χ1,χ2,χ1χ2} (odd bound −1/3 → 0, diagnostic with repo prime
  machinery, arch/moment stand-ins flagged) gives S_G ≈ 0.120221,
  G_group ≈ 36.6, but the ζ_K pole term 2φ384(1/2) ≈ +90.7 exceeds
  it: the group inequality forces Σ Z_in ≤ +54.1, i.e. nothing; and
  Z_in(ζ_K) has no available lower bound anyway (EXP03). Criterion
  for any future attempt: −min_R Re φ < G_N/4 (EXP05 config would
  need min > −10.67 vs actual −19.92). Verdict: E6 DONE, negative;
  do not retry with these test functions. −30 NOT closed; no
  exclusion; no credit.
- 2026-11-21 EXP08 (E2c): length-splitting variants of the row383
  test function. Full write-up: exp08-e2c-lengths/NOTES.md.
  Baselines (original fixture; EXP06 candG) replayed EXACTLY.
  Structural finding first: in verify_spectral383.py the moment is
  EXACTLY lengths-independent (prime_bounds' log_deriv never touches
  f; the certified moment string 99.1863844352390573896… is identical
  for n=6, n=12 and rescaled length sets at σ=7/5), so lengths move
  only score / positivity / tail ratio, and σ retries cannot be
  rescued by lengths (σ=8/5 / 6/5 joint gaps ≤ 0.2568 / 0.0735 at
  the best certified score — dominated, not run). Float screen
  (validated to 1e-10 on both baselines; its n=12 arch value is a
  cancellation artifact — arb gives E3 score −0.334114128000016…)
  over 19 variants: splitting or shrinking the big component
  (229/25), merging smalls, redistributing, equalizing, n=2/3/12
  are all ≤ baseline or strongly negative; tiny components
  (≤0.115) explode the tail ratio (D4: 22.69, F1: 1.618). Only two
  non-negative directions. (1) E4 = split one mid component
  (397/200 → 397/400×2, n=7): float score 0.010653 (base w) /
  0.010987 (candG w), but positivity screen min g = −0.0294 at
  (0.5, ~2.52) and the FULL verifier with candG weights FAILS
  check_exterior at depth 42, u→1/2, t≈4.0878 ([2.12,8] gap).
  Absolute-LP frontier (grid, slack 0) vs the candG-beating score:
  ε=0.00725: 0.009578 vs 0.010200; 0.0075: 0.009751 vs 0.010436;
  0.008: 0.010094 vs 0.010908; 0.009: 0.010775 vs 0.011853; 0.01:
  0.011447 vs 0.012810 — shortfall grows with ε; relative-form
  feasibility needs slack s* = 0.00292. E4 DEAD. (2) A4 = uniform
  rescale ×1.001 (T = 14.488474 < log LIMIT): CERTIFIED PASS with
  baseline weights (candA4base2/; fixture383-A4.json,
  result-A4.json): score_lower 0.0099193768789228958… (+3.35e-5
  over baseline), tail ratio 0.0077811469051161555… < 1/100,
  moment identical, bands identical; gap 119/2500 = 0.0476 at
  thresholds (99/10000, 9919/100), ε=1/100 (0.0371 at
  (49/5000, 9919/100)). A4 + LP weights at ε=29/4000: predicted
  0.010431–0.010462 but grid min g ≈ 0 along the u=1/2 edge in
  [2.12,8]; FULL verifier FAILS twice at depth 42, u→1/2,
  t≈4.1786 and t≈4.1918 (grids up to 823,776 pts with surgical
  patch). Also recorded: the pure relative LP form without
  EXP06's floor is unsound at ε<1/100 (min g −5.0e-4 at slack
  1e-4). Verdict: E2(c) DONE — one small certified improvement
  (A4 rescale, baseline-weight configuration only), no variant
  beats candG's 0.3518725, lengths are rigid at these
  shifts/support. E2 fully exhausted. −30 NOT closed; no
  exclusion; no credit.
- 2026-11-21 EXP09 (E7): tail extension to 10^7. Full write-up:
  exp09-e7-tail/NOTES.md. Semantics: c(p) = deg gcd(f mod p,
  x^p − x) = # distinct roots of the degree-105 stem polynomial
  in F_p, for primes 5003 < p ≤ LIMIT (row382_inputs
  .degree_one_count = original row379 C++ roots379.cpp).
  VALIDATION: new counting code (count_roots.py, python-flint)
  reproduced the stored table on all 147,058 primes
  BYTE-IDENTICALLY (sha256 572183b2…, sum 147,527; 28.4 s,
  3 workers). EXTENSION: 516,851 primes in (1982760, 10^7] in
  8 checkpointed chunks (124 s), sum 516,809; assembled
  tail_roots_10m.csv: 663,909 rows, sum 664,336, 6,551,781
  bytes, sha256 e5c2e2bed583ed3ac20c4ceb956a2a62438e558a679746aada89889c61735644.
  CERTIFIED (full verifier, lab copies with LIMIT = 10^7):
  score_lower IDENTICAL in both fixtures (base
  0.0098858898430937020…, candG 0.0103597391213032410…) —
  structurally forced, since score primes need log p < 7237/500
  (p ≲ 1.93·10^6), all already tabulated; bands, rectangles,
  tail ratio identical. moment_upper 99.1863844352390574… →
  98.4550015213825703… (Δ = 0.7313829138564871, both fixtures):
  Chebyshev cutoff term 1.5424274344666490 → 0.8074447222926290
  minus the exact sum over newly covered primes
  0.0035997983175329. Gap is threshold-defined, so as-is it is
  unchanged; with EXP06-style threshold redesign, extra FULL
  runs certify base (moment_thr 99) gap 39/1000 = 0.039 and
  candG (moment_thr 9846/100) gap 71433/200000 = 0.357165.
  CEILING: residual Chebyshev term at 10^7 is 0.8074447222926290
  and LIMIT < B² = 25,030,009 caps it below at 0.5594076547027249,
  so ≤ ≈0.248 more moment is ever buyable this way. Verdict:
  E7 DONE — a real but one-dimensional (moment-only) gain;
  the whole E-queue is now exhausted. −30 NOT closed; no
  exclusion; no credit.
- 2026-11-21 EXP10 (E8): EXP06 machinery (affine gradient + float φ
  evaluator + LP + rationalize + full-verifier adjudication) applied
  to φ384. Full write-up: exp10-combo/NOTES.md. Baselines replayed
  exactly (7-char score 0.0911527542420397790…, 3-char
  0.0523946411808995256…). Gradient cc=7: g_0 = +0.168, g_1 = +0.159
  (the (0, 1/40) pair is a near-free dial, g_1 − g_0 ≈ −0.009);
  float evaluator validated vs transform_series to 3.3e-14. KEY
  METHOD FINDING: EXP06's relative LP form chains the LP to the
  baseline weights (~44k near-baseline constraints) and cannot
  raise bands at all (even c1 = 0.145 infeasible); the ABSOLUTE
  form (g_new ≥ FLOOR = 2e-4 on the whole required region — honest
  because baseline min g is 5.6e-4 at the weight-independent
  (1/2, 12) corner) unlocks the family. CERTIFIED, 7-char
  (c_Cl ≥ 3): threshold-only redesign at baseline weights already
  gives gap 0.6384 (thr 911/10000, M_thr 9919/100); relative ladder
  A–D gaps 1.18685 / 1.48442 / 1.6828 / 1.75574 (ε 0.085 → 0.079,
  frontier set by the (0.140, 0.652) band-1 edge, LP-infeasible
  ≤ 0.0785 at FLOOR 5e-4); absolute ladder at bands (0.64, 0.68):
  candE (ε=0.06) score 0.1053145701385321485… gap 5.08935, candH
  (ε=13/400) gap 234983/40000 = 5.874575, +EXP09 tail (moment
  98.4550015213825703…, M_thr 9846/100) gap 58983/10000 = 5.8983.
  CERTIFIED narrowings (ε=0.06, Pareto): (0.65, 0.70) 2.5326,
  (0.65, 0.71) 2.22285, (0.65, 0.72) 1.8816, (0.65, 0.73) 1.51935,
  (0.65, 0.74) 1.13085 → 1.17465 with tail, (0.65, 0.76) 0.3066,
  (0.655, 0.70) 1.4406, (0.655, 0.71) 1.1466, (0.66, 0.70) 0.33285.
  CERTIFIED, 3-char (c_Cl ≥ 2): candR3 (ε=7/200, bands 0.63/0.63)
  score 0.0709356122343433040… gap 3.9571 → 3.98265 with tail;
  candS3 (0.64, 0.66) gap 1.6212; candT3 (0.64, 0.68) gap
  1.33245 → 1.3653 with tail. FAILURES: candF (coarse grid) died
  at depth 42, (u→1/2, t≈2.5788) — grid hole, fixed by
  densification to 164,322 pts (candF weights show min gap
  g = −5.7e-6 at (0.5, 2.575) on the dense grid); first LP version
  falsely infeasible (equality-tight capped-floor rows; HiGHS) —
  every recorded infeasibility was cross-checked. FRONTIERS:
  fixed-band ε ≥ 0.0325 at FLOOR 2e-4 (ε=0.030 LP-infeasible:
  corner εW < FLOOR); Σ|b| saturates ≈ 10.62; band-1 c1 caps
  ≈ 0.16–0.165 at any ε. Verdict: E8 DONE with certified gains
  on both averages; −30 NOT closed, no exclusion, no credit;
  the bite still needs ZF-type zero-freeness (EXP03 gap ≈ 0.37
  in Re from literature).
- 2026-11-21 EXP11 (E9): EXP10's absolute-floor LP form applied to
  φ383 band narrowing (c_Cl ≥ 1). Full write-up:
  exp11-phi383-bands/NOTES.md. Pipeline as EXP06/EXP10 (affine
  gradient from EXP06, float evaluator revalidated to 1.8e-15,
  baselines replayed exactly); LP form is ABSOLUTE (g_new ≥ FLOOR
  on the whole required region; FLOOR capped by the (1/2, 8)
  corner, εW = 0.01373ε there) on a tagged grid built out to
  u = 0.22/0.24/0.30 in the bands. CERTIFIED narrowings (all
  ε = 29/4000 except candC at 27/4000; |Im| windows unchanged):
  K-narrow-d bands (0.562, 0.572, 0.680) score
  0.0081125003351975160… gap 46249/400000 = 0.1156225, with
  EXP09 tail (moment 98.4550015213825703…, M_thr 9846/100) gap
  24183/200000 = 0.120915; K-narrow-a (0.562, 0.580, 0.660)
  score 0.0080622749120922782… gap 0.1103725 → 0.115665 with
  tail; K-narrow-b (0.564, 0.580, 0.620) gap 0.0946225;
  K-narrow-f (0.562, 0.585, 0.660) gap 0.0473725; K-narrow-c
  (0.564, 0.580, 0.640) gap 0.0549675; K-narrow-e (0.562,
  0.580, 0.680) gap 0.0263725. CERTIFIED fixed-band: K-fixed-a
  (ε = 1/500, FLOOR 6e-6) score 0.0069670144039762558… gap
  25781/50000 = 0.51562 → 12927/25000 = 0.51708 with tail —
  above candG's 0.3518725/0.357165 on the gap metric, but at a
  LOWER score (0.006967 vs 0.010360): same bands, more slack,
  not a stronger statement. FRONTIER (LP diagnostics, viability
  = gap > 0, cross-checked at ≥ 2 ε): band 1 caps at c1 ≈
  0.066–0.067 (score falls ~0.0014 per +0.002 near the cap; the
  deep patch at (0.5, 0.44) is the obstruction); band 2 caps
  ≈ 0.09–0.095 alone, ≈ 0.085 combined; band 3 caps ≈ 0.18–0.20
  alone; joint points (0.062, 0.09, 0.16) and (0.066, 0.08,
  0.12) are past the frontier (LP gap < 0 at ε = 0.00725).
  Fixed-band ε-ladder (LP): gap rises to a plateau ≈ 0.51 over
  ε ∈ [0.0015, 0.002] and collapses at ε = 0.001 (score
  −0.0266); at ε ≤ 0.0065 the tail-ratio cap 0.95ε is the
  binding constraint. Σ|b| saturation ≈ 1.70 (= baseline total;
  cap ∈ {1.7, 2.5, 4.0} identical at ε ≥ 0.0065 — unlike
  φ384's ≈ 10.62). FAILURES: K-fixed-a died at depth 42 three
  times before passing — (i) 1e-6 rationalization (rounding
  moved g by −1.7e-5 at the (0.5, 3.295) dip, swamping FLOOR
  6e-6; fixed by a 1e-7 grid), (ii) grid v1 (141,975 pts):
  continuum dip at (0.5, t ≈ 2.4586) between t-step-0.01 edge
  samples, (iii) grid v2 (268,200 pts): band-1 top edge dip
  −1.79e-5 at (0.062, 0.686), ~0.002 wide in t (EXP06 candA/B's
  site; cliff |g″| ≈ 31 ⇒ sag ≈ 31h²/8). Grid v3 (742,597 pts,
  cliff windows at t-step 0.0005) passes everything. Verdict:
  E9 DONE — EXP06's "band raising is dead" is superseded (it
  was the relative form + grid resolution, exactly as EXP10's
  φ384 finding predicted); the c_Cl ≥ 1 necessary region is
  now as small as (0.562, 0.572, 0.680) / (0.564, 0.580,
  0.640) on the certified Pareto frontier. −30 NOT closed; no
  exclusion; no credit; the bite still needs zero-freeness in
  the narrowed bands (EXP03: literature reaches Re ≈ 0.99986,
  deficit shortfall ~3×10³, unchanged).
- 2026-11-21 EXP12 (E10 scout, float only): depth-capped fixture family
  by changing lengths, inherited weights (EXP05 cand6 / EXP10 candH).
  Full write-up: exp12-e10-scout/NOTES.md. Evaluator validated by
  reproduction (baseline depth −19.920 = EXP07; exterior min g
  +0.000557 = EXP10's 5.6e-4). Shortening lengths shallows the depth
  (×0.95 → −15.89, ×0.90 → −12.32, ×0.85 → −9.47, ×0.80 → −7.20;
  redistributing at fixed T=14.4 → −2.91; dropping the 0.35 components
  changes nothing — the longest length sets the depth), but every
  shallowing variant breaks exterior positivity at the band-1 top edge
  t ≈ 0.77 (min g −0.078 at ×0.95 … −3.08 at ×0.80), i.e. the negative
  lobe widens in t and spills into the gap. Verdict: E10's cheap path
  (change lengths, keep weights) is DEAD — do not run the full
  verifier on these variants. Only live path is a full LP redesign in
  a new length family (EXP10/EXP11-scale work, outcome unknown).
  −30 NOT closed; no exclusion; no credit. All numbers float
  diagnostics, not certified.
- 2026-11-21 EXP13 (E10 full experiment): LP redesign inside six
  length families (baseline control; uniform ×0.95/×0.90/×0.85/×0.80;
  redistribution [4,4,3,2,1.4]), EXP10 absolute-floor form + a depth
  cap on the band rectangles R, ε ∈ {0.09, 0.06, 0.045, 0.035},
  470 sign-fixed LP solves + free-sign and Σ|b|-cap-25 relaxations.
  Trap-B line and full frontier: exp13-e10-lp/NOTES.md. Verdict:
  NEGATIVE, quantified — the criterion margin G_7/4 + min_R Re φ
  (needs > 0) peaks at −10.03 (baseline lengths, ε=0.035, score
  +0.0887, depth −20.20) and degrades monotonically with shortening
  (×0.95: −17.96; ×0.90: −36.86; ×0.85: −79.53; ×0.80: −140.65;
  redistribution: −103.15). Two failure modes: (A) at baseline/×0.95
  lengths positivity is affordable but the depth under positivity is
  floored (−13.76 at score ≥ 0, −16.40 at score ≥ 0.065, ε=0.09)
  vs the ≤ 5.9 the criterion tolerates at those scores; forcing
  depth = 10.674 exactly (free signs, cap 25) leaves score −0.112.
  (B) from ×0.90 down, positivity repair consumes the whole score —
  max repaired score < 0, so G_7 < 0 and no budget exists at all —
  even though the raw depth is shallow (redistribution −1.80).
  Mechanism: the R-depth dip and the band-1-top-edge exterior lobe
  are one boundary layer of φ_0 at u → 1/2; shortening shallows the
  first and deepens the second, and the LP exchange rate never
  favors the criterion. Machinery note: the affine score model
  needs the exact d_upper correction (C_m·Δd_upper, C_m ≈ 5.09e-7)
  — validated to 2.8e-17 against candH's certified score; moment
  confirmed lengths-independent by the verifier itself
  (99.186384435239… in all six families); LP optima spot-checked
  against the verifier's own score code (agreement ≤ 3.3e-6).
  No candidate passed the LP screen, so no full-verifier
  certification was run and no new certificate exists. E10 DONE —
  do not retry in these families. −30 NOT closed; no exclusion;
  no credit.
- 2026-11-21 EXP14 (E11): new shift sets for φ384 and φ383.
  Full write-up: exp14-shifts/NOTES.md. Shifts are NOT
  verifier-locked (fixture cosine_weights are read directly;
  constraints are only a_0 = 0, 0 < a_j < tail_height, Σb = 1,
  dominance, d_upper > 0). The moment is exactly
  shift-independent (log_deriv never touches f), so the 10^7
  tail and M_thr = 9846/100 compose unchanged. Machinery: exact
  affine score model score = C + Σ h_j b_j − C_tail·(K0 +
  Σ|b_j|a_j²) with per-shift unit-modulation extraction in the
  verifier's own arithmetic (C_tail = 32/62853135 ≈ 5.091234e-07,
  EXP13's correction; K0 = +0.071548128650 φ384 / +0.079169205031
  φ383), validated to ≤ 8e-17 on assembly and to 1.4e-17 against
  candH's certified score; EXP10 absolute-floor LP in a FREE-SIGN
  form (no inherited sign pattern exists for a new shift set).
  Families: F0 baseline control, F1 step-1/10 on [0,4] (41),
  F2 step-1/5 on [0,4] (21), F3 baseline + {4.4,…,6} (26),
  F4 step-2/5 on [0,4] (11), F5 step-1/5 on [0,6] (31), G5 = F5
  pattern on φ383. CERTIFIED (full verifier, tail composed) —
  F5 wins every target: 7-char (0.64, 0.68) gap 124371/20000
  = 6.21855 (score 0.0898783530560583442…, ε = 13/400; F1 also
  passes at 6.13455); 7-char narrowings (0.65, 0.74) 1.86765,
  (0.65, 0.76) 21813/20000 = 1.09065, (0.66, 0.70) 0.83865
  (all ε = 3/50); 3-char (0.63, 0.63) gap 84273/20000
  = 4.21365 (score 0.0731051205933053291…, ε = 7/200; F3 also
  passes at 4.13490) and (0.64, 0.68) gap 17223/10000
  = 1.72230 (ε = 9/200); φ383 G5 fixed-band gap 53283/100000
  = 0.53283 (score 0.0071055083602527473…, ε = 1/500 — above
  EXP11's K-fixed-a on both gap and score) and (0.562, 0.572,
  0.680) gap 29433/200000 = 0.147165 (ε = 29/4000). Every new
  family also beats the F0 baseline-shift control under the
  same free-sign LP, so the gain is the shift axis itself;
  F5's optima use Σ|b| ≈ 1.7–1.9 (vs ≈ 10–12 cap-bound at
  baseline shifts). FRONTIER: F4-sparse dead (max
  positivity-feasible score ≈ −0.445); ε = 0.030 infeasible in
  all families (the (1/2, 12) corner εW ≈ 1.85e-4 < FLOOR
  2e-4, shift-independent); (0.67, 0.72), (0.66, 0.76) and
  the φ383 joint point (0.564, 0.585, 0.680) are LP-negative
  in every family. FAILURES RECORDED: the first ladder batch
  failed two ways — FLOOR 3e-4 is infeasible at ε ≤ 0.045
  (corner cap εW; floors must be per-ε), and three F5
  narrowing candidates died at depth 42 (u → 1/2, t ≈ 6.99)
  because the LP thinning inherited from EXP10's lp384.py
  (integer-t only above t = 6) hid a genuine g dip at
  (0.5, ≈6.21) — full-grid LP fixed it and all re-laddered
  candidates passed. Verdict: E11 DONE, positive — every
  EXP10/EXP11 record beaten and certified. −30 NOT closed;
  no exclusion; no credit; the bite still needs ZF-type
  zero-freeness (EXP03 gap unchanged).
- 2026-11-21 EXP15 (E12): q★ programme feasibility audit.
  Full write-up: exp15-qstar/NOTES.md. Stage 1 inventory of
  rows 384–393 found the programme restructured beyond
  EXP04's account (δ★-first blocked, η-first viable, closure
  ∩ ℋ_nr = 0). Stage 2 executed every recorded check on
  copies: four-lift replay EXACT (NOT_DETERMINED);
  unit_correction387 PASS (operator live, self-reports
  basis NOT_CONSTRUCTED); verify_row387 PASS (good-class
  classification, norm-equation degree 10,920);
  verify_frontier388 PASS (878 base: 488 zero / 332 formal,
  generation NOT_CERTIFIED — row388 snapshot; row393's
  recorded endpoint is 628 / 181); verify_row388 PASS —
  integer kernel certificate recomputed from raw profiles
  and equal to the recorded certificate (rank 4,044,
  pivots ±1, kernel 99, 44 square relations), Principalizer
  verified on the whole even-valuation lattice basis.
  Verdict: steps (ii)/(iii) machinery is real and ready;
  the programme is blocked on ONE named input — a certified
  exhaustive Cl(O_K)[2] basis with I_i² = (α_i) witnesses
  (unconditional Cl/2 generation certificate). Proved
  generation range is norm < 2⁹⁴ (~3×10²⁶ prime ideals);
  181 formal directions remain on the 878 base and killing
  them would still not certify generation. q★ UNDETERMINED,
  no exclusion, no credit; the binary lift variable did not
  move and neither did the ≈3100× yardstick. E12 DONE;
  continuation = the missing input only (= T1 dual).
- 2026-11-21 EXP16 (resync audit): lab premises vs current
  repo state. Full write-up: exp16-resync/NOTES.md. Every
  Ground-facts claim (4), Tried claim (T1–T7), queue/log
  repo-state claim (6), and the V74/Goal4AK authority
  assumption was checked against the clone with file
  pointers. Tally: CONFIRMED — G1, G2, G3, T3, T4, T5, T6,
  D5 (2⁹⁴ generation range, D-1 gate PASS), D6 (LOW 9/16),
  A1 (V74/Goal4AK), T2/T7 as lab-internal scout verdicts,
  and all lab verdicts. CORRECTED — 1: EXP15's Γ̄ ∩ ℋ_nr
  = {0} is proved through row393 only, not over the
  post-wave enlarged closure. SUPERSEDED — 3: (i) T1's
  numbers as current state; (ii) the ground-facts row384
  obligation pair as current-state description (δ★ half
  executed → UNDETERMINED, ZF2 half still open);
  (iii) E12's "(827, j=0) first remaining direction" as
  the live head. HEADLINE: the repo did not stop at
  row393 — an owner-authorized UNAUDITED resumption
  (2026-11-10, PR #1861, research/r3-row393-resume-
  20261110/, waves 1–6, never cited by the lab) moved the
  878-base presentation residual 181 → 175 and individual
  Cl/2 zeros 628 → 636, killed P_(827,0), and left
  P_(953,0) as head with a dual certificate; 4,632 new
  algebraic integers, exclusions still 0, generation still
  uncertified, no formal row394 adopted anywhere. No lab
  verdict or queue item changes; T1, the row384 ground
  fact, and E12 were annotated in place (original text
  preserved) with dated pointers to exp16-resync/NOTES.md.
  Standing rule from this audit: quote 181/628/(827, j=0)
  only as "audited row393 endpoint" and Γ̄ ∩ ℋ_nr = {0}
  only through row393. Yardstick unmoved, as expected;
  no credit.
- 2026-11-21 EXP17 (stage29 inventory): full inventory of
  stages/stage29 (38 subdirectories + 8 top-level files =
  46 units, 319 files), read-only on the repo. Full
  write-up: exp17-stage29-inventory/INVENTORY.md. Trap-B
  line stated up front (finite claim = every unit
  classified with evidence pointers; map work, yardstick
  unmoved). Tally: AUDITED 43 (every sub-area carries an
  audit record with PASS, most after bounded/material
  repairs), SUPERSEDED 3 (29-num-import, absorbed by
  numerical-ledger R04; roadmap.md as state description;
  controller.json), KILLED 0 at sub-area level (kills live
  inside the 29-05 registry and the 29-15/29-16 class
  system by design), OPEN-ALIVE 0 as work packages (stage
  CLOSED at 29-17, PASS_AFTER_BOUNDED_STATE_TRANSITION),
  UNKNOWN 0. HEADLINE 1: the E1-equivalence premise of
  the whole stage35-ex programme rests on ONE audited
  item — 29-08's coverage theorem (R29-PESCH-COV =
  DISCHARGED in route-registry-audited.json; audit
  independently re-derived arXiv:2604.28072 Thm 2.4,
  PASS_AFTER_MATERIAL_POSITIVE_REPAIR). Citation check:
  35-ex's CONTINUATION-JUDGEMENT §Q5 matches 29-08's
  current state exactly. Caveat: the source papers
  contradict each other on scope (29-08 itself records
  PESCHMANN_SOURCE_CONTRADICTION_PRESENT=true), so the
  theorem stands on the audit's re-proof, not the
  literature — strong but a single point of failure.
  HEADLINE 2: of the 13 kernels frozen at 29-17, only
  ONE (K16-C3-PESCH-EXPONENT-ONE = R29-PESCH-E1 = 35-ex's
  E1) was ever picked up downstream; the other 12 —
  including all four executable Class-2 kernels — plus
  the 16 dormant Class-4 receivers with reactivation
  triggers (29-16/inactive-inventory.json) and the OPEN
  R29-PESCH2 inside 29-08 itself are unclaimed assets
  (treasure list in INVENTORY.md). STALE flags: root
  controller.json still presents status/current_item =
  29-07 with no pointer to the 29-17 close (EXP16 failure
  mode); result.md header blocks in 29-02/02a/02b/13/14/
  16 still say PENDING though their audits PASS; 29-01's
  certified map still quotes P(B)=0 only through 5e8
  (ledger extends to 1e9); 35-ex-side, MAIN-START-HERE
  still calls E1 a "weaker replacement theorem" though
  35-ex's own 2026-11-12 audit flagged the wording.
  Restart-condition answers: (1) non-indexed -> indexed
  reduction — NOT in stage29 ("indexed" vocabulary
  absent; 29-08 §4 MW fibration and 29-07's discharged
  KUM bridges are adjacent but different objects);
  (2) uniform HIGH correlation bound — NOT in stage29
  in that form (population-side interaction results
  exist: Stage27 corridor via 29-01, sole GREEN route
  J12-POP-INTERACTION, F4 cross-quotient correlation,
  29-09 local densities — but different receiver, and
  stage29's own firewalls forbid cross-measure promotion
  without an exact adapter; population terminal kernels
  M3-LOCAL-TO-GLOBAL and TERMINAL-P-OVER-M3 themselves
  still OPEN, P/M3 scale unknown); (3) Cl(O_K)[2]
  generation certificate (EXP15 blocker) — NOT in
  stage29 (the degree-105 stem field / genus-52 curve
  never appears; its Selmer material is genus-two twist
  families, 29-11 recording a parallel negative: no
  uniform Selmer closure found). Weakest audit trail:
  num2 (no in-dir audit.md; quoted as canonical in the
  ledger). No lab verdict changes; yardstick unmoved;
  no credit.
- 2026-11-21 EXP19 (Stage35 W03 formulation + feasibility scout;
  Stage35 work recorded here for continuity, not the -30 line):
  exact intersection problem for route TS-S-R3-Q1 written down
  from source-locked objects (35-02/03/04/06/07 + S34-W03 card).
  Fiber: three diagonal quadrics in (x,y,p,q,d) over t in Q>1;
  receiver condition on this route is ONLY the physical-open
  filter (35-03: no residual squareclass condition), which
  collapses on C_t(Q), t>1, to x!=0 and y!=0 (p,q,e,z nonzero
  automatic from d!=0; d=0 gives no projective point), plus
  the non-algebraic order condition t>1. Classification per
  the Trap-B gate: (C) NOT W03-SHAPED. Reasons: (1) no B/K
  split exists -- the fiber model IS the receiver-side family,
  no auxiliary factor cover (35-03 already recorded W03
  NOT_APPLIED for exactly this); (2) the intersection is
  geometrically NONEMPTY, so elimination can decide nothing:
  sympy probes verify rational degenerate Q(t)-sections
  (x=0 and y=0 families; t-projection Q-surjective, elimination
  ideal in Q[t] = (0)) and an explicit Qbar point in the open
  at t=2, (sqrt7, 3, 4, 3sqrt2, 5); Q-emptiness is pure
  specialization-new-point arithmetic (= 35-06 branch B6);
  (3) the card's single-prime residue-witness shape would need
  a uniform local obstruction for all t>1 at once = branch B5,
  OPEN_NO_UNIFORM_WITNESS. No new residual R produced (not B);
  no elimination run (answer predetermined, not A). W03 in
  elimination form is closed for this route, joining W01
  not-applicable and W02 locked. Full text:
  exp19-stage35-w03/FORMULATION.md. No credit; yardstick
  unmoved.
- 2026-11-21 EXP20 (Stage35 B5 uniform local obstruction witness
  scout; Stage35 work recorded here for continuity, not the -30
  line): for every prime p <= 50, the t-classes in P^1(F_p)
  admitting an F_p point with x!=0 and y!=0 were computed exactly
  (diagonal system linearized in squared coordinates; b+c=1;
  brute-force cross-check at p=5,7,11 and EXP19 degenerate-section
  checks all PASS). Scout candidates (all non-degenerate classes
  obstructed): p = 7, 11, 19 only. p = 3 is ALL-DEGENERATE with
  NO class admitting an open point at all; p = 5 is ALL-DEGENERATE
  with every class admitting one. p = 1 mod 4 primes: all good
  classes survive (D=0 mechanism, -1 a square). p = 3 mod 4 splits:
  23/31/43/47 partially survive (worst p=23, 12/20). Strata check
  (exact Hensel exhibits mod p^K, rational t0 > 1 in every
  stratum): ALL candidates KILLED -- at t0=2 an open Q_p point
  hides with v_p(x)=1 (reduces to the boundary), and near
  t = +-1, 0, inf the explicit identities (x=3e/4 etc.) give open
  Q_p points; p=3 likewise killed (t = 4,5,6,4/3). Structural
  reason recorded: for every odd p the same Hensel patterns give
  open Q_p points in every stratum, so a single-prime residue
  obstruction cannot be a B5 witness for this family; what a
  completed B5 witness still needs is a t-uniform Brauer/torsor
  obstruction, a regular-model 2-adic obstruction, or a global
  reciprocity argument -- none source-locked. 35-06 B5 status
  OPEN_NO_UNIFORM_WITNESS unchanged, but its prime/residue
  sub-shape is now closed. Full text: exp20-stage35-b5/NOTES.md.
  No credit; yardstick unmoved.

## EXP21 (2026-11-21) — Stage35 elliptic quotient isogeny check: DONE, exact structure result
The five quotients of 35-08 fall into exactly 3 isomorphism classes over Q(t):
{E4 ≅ E2} (X↦X+β), {E3 ≅ E1} (X↦X+1), {E0}; the three classes are pairwise
non-isogenous over Q̄(t) (specialization-at-t=2 Frobenius argument + Φ_ℓ checks,
ℓ ∈ {2,3,5,7,13}). Hence Jac(C_t) ∼ A² × B² × C. Gemini's collapse claim confirmed
in substance, its "pairwise non-isogenous" claim refuted. No wall movement:
rank jumps of A, B, C remain uncontrolled; no reopen condition met; no credit.
Full record: exp21-quotient-isogeny/NOTES.md.

## EXP22 (2026-11-21) — Stage35 torsion-preimage certification, Step 1A (class II): DONE, POSITIVE
From the Gemini x ChatGPT relay (both cross-critiqued; ChatGPT's DM
map-independence pick was argued down by Gemini: independence is
near-automatic from the character decomposition and DM height bounds
h(P) <= c1 h(t) + c2 cannot beat the trivial h(P) >= 2h(t) lower bound
unless c1 < 2). The converged experiment: (1A) certify over Q(t) that the
preimage of a quotient's generic torsion is only degenerate points;
(1B) find explicit rank-0 families via 2-descent.
Phase 1: the five 35-08 quotients are the forgetful coordinate projections;
pencil-determinant j-invariants match them exactly to the EXP21 classes
(forget d -> {E0}; forget x/y -> {E3,E1}; forget p/q -> {E4,E2}).
Generic torsion (t=2 specialization + PARI elltors for the upper bound,
halving criterion over Q(t) for the lower bound): {E4,E2} = Z/4 x Z/2
((alpha,0) halvable: alpha and alpha+beta=1 are squares in Q(t));
{E0} = Z/4 x Z/2 ((1,0) halvable); {E3,E1} = (Z/2)^2 (nothing halvable).
Phase 2 (class II, pi = forget x): explicit Weierstrass model of the
quotient F via Riemann-Roch coordinates phi, psi on the quartic
Q^2 = (1-s^2)^2 + alpha(1+s^2)^2; j matches E3 exactly; 2-torsion at
phi in {0, -gamma, -2(t^4+1)/(t^4-1)}. Pullback over Q(t): the four
torsion points of F are exactly its y=0 points (0,+-1,+-gamma,1), and
pi^{-1}(E3(Q(t))_tors) in C is exactly the 8 degenerate sections
[+-beta' : 0 : +-1 : +-gamma : 1], over Qbar(t) already. Hence for any
t0 > 1 with E3_{t0}(Q) = (Z/2)^2 exactly, U_{t0}(Q) = empty
unconditionally. Torsion growth at t0: order 4 iff t0^4+1 = 2*sq
(Fermat: only t0 = +-1, excluded); order 3 (growth to Z/2 x Z/6) NOT
excluded -- Step 1B families must exclude it separately. Step 1A for
classes I/III (8 torsion points each) and Step 1B (2-descent on
Y^2 = X(X-(u^2-v^2)^2)(X+(u^2+v^2)^2); Selmer classes from divisors of
u^2-v^2, u^2+v^2, 2(u^4+v^4)) remain open. Wall unmoved, no reopen
condition, no credit. Full record: exp22-torsion-preimage/NOTES.md.

## EXP22 Step 1B (2026-11-21) — rank-0 families: class II IMPOSSIBLE (proved); classes I/III open in family form
Class II (E3): the x=0 degenerate sections map to a section of E3(Q(t))
whose t=2 specialization (12/5,-102/25) is non-torsion (tors = (Z/2)^2),
so rank E3(Q(t)) >= 1; by Silverman specialization rank E3_{t0} >= 1 for
all but finitely many t0. No infinite rank-0 family exists for E3; the
Step 1A result for class II is thereby moot in family form. Scout:
1965 fibers, 1685 rank>=1, 0 certified rank 0, 280 uncertain.
Classes I/III: opposite picture. E4: 1512/4385 fibers certified rank 0
(PARI Selmer bound); E0: 89/277. All tested degenerate-section images at
t=2 are torsion. Torsion growth at t0 > 1 is IMPOSSIBLE for both classes
(proved: Mazur + halving exclusions; E4 order-8 would need t0^4-1 a
square -- Fermat; E0 order-8 would need 2 in Q^2). Hence for E4/E0 a
rank-0 certificate at t0 gives E(Q) = Z/4 x Z/2 exactly, no side
conditions. E4 descent recorded in universal form with explicit Legendre
local conditions at primes dividing exactly one descent class. No
explicit infinite rank-0 family proved: rank 0 is not congruence
controlled (~35% density in every mod-32 class and parametric line);
support-forcing parametrizations are S-unit-finite or have unprovable
infinitude. Step 1B family form OPEN for classes I/III; per-fiber
decision effective. Details: exp22-torsion-preimage/NOTES.md.

## EXP22 Step 1A classes I/III (2026-11-21) — DONE, POSITIVE; emptiness theorem for rank-0 fibers
Class I (forget p): explicit model via phi = (Q+gamma)/s^2,
psi = (Q + A s^2 + gamma)/s^3 on Q^2 = alpha s^4 + (2a+4b) s^2 + alpha
(j = j(E4) exactly). Torsion points of F_I: (beta',0,+-gamma,1),
(-beta',0,+-gamma,1) (2-torsion + origin) and (0,+-beta',+-1,1)
(order 4, phi = gamma +- 2, s^2 = 1). All lifts exist (p^2 = 1 or alpha)
and pi_I^{-1}(E4(Q(t))_tors) = exactly the 16 degenerate sections.
Class III (forget d): same shape; phi = (Qt+1)/m^2 etc., j = j(E0);
2-torsion (0,+-beta',gamma,+-1) in (x,y,p,q), order-4 (+-beta',0,1,+-gamma);
d^2 = 1 for all lifts; preimage = the 16 degenerate sections.
Combined with the Step 1B torsion-growth exclusion (E4/E0 torsion is
Z/4 x Z/2 at EVERY t0 > 1) and finite-flat specialization: THEOREM --
for every rational t0 > 1 with rank E4_{t0}(Q) = 0 (certified by
dim Sel^(2) = 2; 1512 examples with u,v <= 120) or rank E0_{t0}(Q) = 0
(89 examples, u,v <= 30), U_{t0}(Q) = empty unconditionally. First
unconditional emptiness criterion for this family covering an explicit
positive-density certifiable parameter set. Infinitude of the certified
set expected but not proved; generic rank of E4/E0 over Q(t) still open.
Wall unmoved, no reopen condition, no credit toward the full statement.
Full record: exp22-torsion-preimage/NOTES.md.
