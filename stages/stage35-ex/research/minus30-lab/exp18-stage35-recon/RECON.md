# EXP18 — Stage35 (moving-fiber lane) resumption reconnaissance

Scope note: this concerns **Stage35 proper** (`stages/stage35/`, kernel
`K16-C3-MOVING-FIBER-ARITHMETIC` / receiver `R29-FIB2`), not the −30 lab line
and not stage35-ex. Written 2026-11-21 as a read-only recon; the repo was not
modified. Sources: Stage35's own bounded startup set — `MAIN-STATE.json`
(schema V15, post-35-10), `MAIN-BATCH-HANDOFF.md`, the
`current_leaf_working_set` files (35-09 decision certificate, 35-06 branch
ledger, 35-08 quotient structure, 35-10 material routing, MAIN-STATE), plus
35-04 `minimal-uniform-theorem.json`, 35-07 `finite-reduction-assessment.json`,
and the 35-09/35-10 `result.md` files.

## 1. STATE

- Status string: `AUDITED_CLASS3_RETAINED_SHARPER_PARKED`
  (`stages/stage35/MAIN-STATE.json`).
- Current unit: `PARKED_CLASS3_RETAINED_SHARPER`, owner `STAGE35_MAIN`.
- Classification: `CLASS3_RETAINED_WITH_SHARPER_MINIMAL_THEOREM`, ratified by
  ultra-hostile re-audit, review `5101690067`, verdict
  `PASS_CLASS3_RETAINED_WITH_SHARPER_MINIMAL_THEOREM`
  (35-09 decision certificate, `audit_status: ULTRA_HOSTILE_REAUDIT_PASS_5101690067`).

Completed leaves (one line each, from MAIN-STATE `completed_units` and the
35-09 certificate's `completed_exact_reductions`):

- **35-01** PASS — Stage29 kernel/model/source locks frozen; source and model
  inventory only.
- **35-02** PASS_SELECTED_ROUTE — selected `TS-S-R3-Q1`, one Q-defined direct
  full-endpoint genus-5 fibration covering every physical endpoint (all-28 /
  all-15 ledgers not required for this route).
- **35-03** PASS_DIRECT_FULL_ENDPOINT_RECONSTRUCTION — exact point-level
  fiber-point ↔ endpoint reconstruction; no extra K3 residual squareclass
  condition on the selected route.
- **35-04** PASS_TARGET_LOCKED_NOT_PROVED — receiver-matched replacement
  target `T35-R3-PHYS-EMPTY` frozen under workflow S34-WF01; statement locked,
  not proved.
- **35-05** PASS — bad-parameter divisor
  `T*U*(T^2-U^2)*(T^2+U^2)*(T^4+U^4)` computed; its intersection with Q_{>1} is
  empty, so the exceptional locus is discharged for the selected route and
  every physical rational parameter fiber is smooth.
- **35-06** CLASS3_WALL_RETAINED_SHARPER — source-locked methods/literature
  checked (Stoll 2019 diagonal genus-5; specialization-injectivity
  literature); no applicable uniform closure theorem found; the
  injectivity-vs-surjectivity quantifier mismatch certified.
- **35-07** NO_CERTIFIED_GLOBAL_FINITE_REDUCTION — no globally exhaustive
  finite-fiber reduction from current inputs; S34-W02 stays locked; not
  reduced to Class-2.
- **35-08** NEW_EXACT_STRUCTURE_NO_CLOSURE — five elliptic quotient Jacobians
  over Q(t) made explicit (full rational 2-torsion, Jac(C) isogenous to their
  product), ≥16 explicit generic Q(t) sections (all physically degenerate
  boundary sections); no uniform closure, no counterexample.
- **35-09** Decision certificate: `CLASS3_RETAINED_WITH_SHARPER_MINIMAL_THEOREM`;
  park decision; ultra-hostile re-audit passed after bounded repairs
  (discriminant terminology, aggregate verifier + CI, PR-body scope,
  literature-negative scope).
- **35-10** MATERIAL_INPUT_ASSESSED_ROUTE_TO_SIBLING_NO_STAGE35_REOPEN —
  Peschmann material (arXiv:2605.00573, 2604.28072, 2604.09328) assessed
  against the exact Stage35 receiver; the E1 target routed to sibling kernel
  `K16-C3-PESCH-EXPONENT-ONE` (stage35-ex lane); no Stage35 reopen.

What "PARKED" concretely means here: Stage35's own main process parked the
lane through the 35-09 decision unit, the park was ratified by the
ultra-hostile re-audit, and 35-10 confirmed it (`stage35_park_remains_valid:
true`). The state's recorded reason (`current.why`) is:

> "35-01 through 35-09 passed ultra-hostile re-audit. 35-10 assessed
> Peschmann material and routed its strongest new target to sibling
> K16-C3-PESCH-EXPONENT-ONE; no theorem matched the remaining
> all-rational-t>1 Stage35 quantifier. Reopen only on a new material
> condition not already resolved."

No calendar date for the park is recorded in the state files (the only date
inside the working set is the 35-06 literature snapshot, 2026-09-03). All
credit flags remain false: `R29_FIB2_closed`, `J12_PARAMETRIC_closed`,
`stage35_closed`, both perfect-cuboid claims.

## 2. NEXT

There is **no numbered next leaf**. The recorded next step, verbatim from
`MAIN-STATE.json` (`current.next_exact_leaf`), the 35-09 certificate, and the
35-10 routing decision, is:

> `MATERIAL_REOPEN_ONLY`

Reopening is gated on the six material reopen conditions recorded in the
35-09 decision certificate (`material_reopen_conditions`):

1. a theorem giving uniform control of specialization-new rational points for
   the exact TS-S-R3-Q1 diagonal genus-5 family or a proof-capable
   elliptic/cover quotient;
2. a proof that the relevant elliptic quotient specialization maps are
   sufficiently surjective / no-new-point in exactly the receiver sense for
   every rational t>1;
3. an exact uniform local, Brauer, descent, or receiver-intersection
   obstruction valid for every rational t>1;
4. a globally exhaustive theorem reducing every receiver point to finitely
   many t-values / fibers / quotient branches;
5. an audited contradiction to any Stage35 source/model/coverage/
   reconstruction/bad-locus certificate;
6. new literature evidence materially outside the bounded source-locked
   Stage35 check.

Pre-registered S34 Arsenal routes (MAIN-START-HERE / MAIN-STATE `arsenal`)
and their trigger status:

- **S34-WF01** (receiver replacement theorem pipeline; trigger 35-04/35-06/
  35-07): **USED / consumed.** It was the workflow under which 35-04 replaced
  the broad named uniform theorem with the exact target T35-R3-PHYS-EMPTY.
  Not a pending route.
- **S34-W01** (successive exact factor squareclass descent; trigger 35-03/
  35-07): trigger leaves are complete, but the route was assessed at 35-07
  and found **not applicable**: the selected direct endpoint model has no
  remaining receiver condition of factored-square form whose squareclasses
  would force t into finitely many fibers. State:
  `NOT_APPLIED_NO_EXACT_FINITE_SQUARECLASS_PARAMETER_REDUCTION`.
- **S34-W03** (receiver-restricted intersection exclusion; trigger 35-03/
  35-06/35-07): trigger leaves are complete, but its substantive trigger —
  appearance of a uniform receiver-intersection obstruction — has **not**
  occurred. It is branch B5 in the 35-06 ledger:
  `OPEN_NO_UNIFORM_WITNESS`; state:
  `FUTURE_CANDIDATE_IF_UNIFORM_RECEIVER_INTERSECTION_OBSTRUCTION_APPEARS`.
- **S34-W02** (global MW congruence exclusion; trigger: downstream of 35-07
  only after a globally exhaustive finite reduction plus certified full MW /
  torsion data): **LOCKED.** 35-07 found no such reduction. State:
  `LOCKED_NO_GLOBAL_FINITE_REDUCTION`; the anti-loop rules forbid unlocking
  it without global finite exhaustiveness.

## 3. BLOCKER

The receiver R29-FIB2 closes if the minimal uniform theorem locked at 35-04
is proved:

> **T35-R3-PHYS-EMPTY** — for every t ∈ Q with t>1, the physical open
> U_t(Q) of the exact smooth diagonal genus-5 fiber C_t is empty
> (equivalently: every rational point on every fiber has at least one
> forbidden zero/degenerate physical coordinate; the fiber is the diagonal
> intersection of three quadrics in the equations recorded in
> `35-04/minimal-uniform-theorem.json`, physical open x·y·p·q·d ≠ 0).

In plain terms: the family and all the adapters around it are finished —
one Q-defined fibration provably covers every physical endpoint (35-02),
fiber points reconstruct endpoints exactly (35-03), and no rational t>1 is a
bad fiber (35-05). What is missing is a **theorem**, specifically uniform
control of *specialization-new* rational points: points that exist on an
individual fiber C_τ but do not come from generic Q(t) sections. Every
source-locked method fails exactly this quantifier (35-06 branches B1–B4,
all `HYPOTHESIS_MISMATCH_CERTIFIED`): fixed-fiber covering/Chabauty settles
one fiber at a time; Q(t) Mordell–Weil classifies generic sections only;
specialization results (Silverman / Gusić–Tadić style) give injectivity of
specialization, not surjectivity — and 35-08 records explicitly that even
complete knowledge of C(Q(t)) would not exclude specialization-new points.

So the blocker is **a named missing theorem** (uniform specialization-new-
point control for this exact family, or equivalently a receiver-restricted
obstruction valid for all rational t>1 — 35-06 branches B6/B5), with one
alternative shape: a globally exhaustive finite-fiber reduction, which 35-07
showed does not follow from current inputs. It is **not a computation** —
enumerating more individual fibers is explicitly anti-loop and
non-credit-bearing — and **not an adapter** between existing results: the
adapter/reconstruction side is complete.

## 4. CONSISTENCY

Unusually clean, in contrast to the stale-state problems found elsewhere
today:

- **Source locks verify exactly.** `git hash-object` on the local clone's
  copies reproduces all three Stage29 lock SHAs recorded in MAIN-STATE —
  `29-16/active-kernel-ledger.json` = `5d6d4c77…39550`,
  `29-08/fibration-crosswalk.md` = `de360854…899`,
  `29-14/theorem-dependency-ledger.json` = `3978633f…f649` — and also the
  S34-WF01 arsenal card SHA `1ebba4ec…cec` cited by 35-04/35-06.
- **Handoff agrees with state.** `MAIN-BATCH-HANDOFF.md` contains exactly
  `EMPTY`, which is what the startup contract prescribes for transient delta
  memory; there is no handoff narrative contradicting the state.
- **State, 35-09 certificate, and 35-10 routing agree** on the status string,
  the classification, `next_exact_leaf = MATERIAL_REOPEN_ONLY`, and every
  credit flag (all false).

Caveats, in descending order of importance:

1. The local clone is checked out at a stale head (`f69f2b5a`, the
   minus30-lab-batch1 branch), so the lock verification above is against the
   clone's on-disk copies (stage35 tree clean in `git status`), not against
   current remote main. The audit's `exact_head` `742daf8a…` is a historical
   PR head, not the local HEAD. A fresh fetch would be needed to assert the
   on-disk stage35 equals remote main's stage35 byte-for-byte; nothing found
   suggests drift.
2. Framing friction with the sibling lane: 35-10 and MAIN-STATE describe
   `PESCH-CONJ-E1-BASIS-NONSQUARE` as a "weaker replacement target" that
   "would suffice for the sibling global blocker receiver if proved". That is
   Stage35 speaking about the *sibling's* receiver logic; stage35-ex's own
   audited position is that E1 is equivalent to perfect-cuboid nonexistence,
   not weaker. Not an internal contradiction inside Stage35, but the wording
   is a known confusion source.
3. Historical label residue: `35-09/result.md`'s header still reads
   `AUDIT_STATUS=REPAIR_AFTER_HOSTILE_AUDIT_5100964131…`, i.e. the
   pre-repair label; the authoritative final record is the V3 decision
   certificate and MAIN-STATE (re-audit PASS, review 5101690067). Cosmetic
   and historical, not a live inconsistency.

## 5. RESUMPTION COST — recommended first work unit

Stage35's own rules leave exactly one legal first move. New fiber
computation is anti-loop; no Arsenal route is pending; the only reopen
condition that can have changed since the park is #6 (new literature), and
the state itself records that the 35-06 literature check was bounded
(snapshot 2026-09-03) and that "broad external literature search is not
declared exhausted".

**First work unit (bounded, finite claim):** a fresh, dated literature scan
targeted *only* at the six reopen conditions — concretely (i) uniform
specialization-new-point control for diagonal genus-5 / elliptic-quotient
families, (ii) uniform local/Brauer/descent/receiver-intersection
obstructions over a rational parameter base, (iii) globally exhaustive
finite-reduction theorems for moving families — covering material after the
2026-09-03 snapshot and after the three arXiv papers already assessed at
35-10 (2604.28072, 2605.00573, 2604.09328), each candidate checked against
the exact T35-R3-PHYS-EMPTY quantifier (all rational t>1, receiver-matched),
not by analogy.

- **Success** (≥1 source matches a named reopen condition): Stage35 reopens
  legitimately, with a named material input and a concrete next leaf —
  source-lock and hypothesis-check that theorem against TS-S-R3-Q1.
- **Failure** (no match): the park is reconfirmed as of the new date, and
  the scan becomes the refreshed bounded-check record superseding the
  2026-09-03 snapshot — the map gets more accurate and nothing is spent on
  forbidden fiber enumeration.

Either outcome is cheap, finite, and is the only first step the lane's own
anti-loop and reopen rules permit.
