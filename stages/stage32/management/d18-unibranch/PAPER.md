# d = 18, unibranch classes: no integral unibranch curve of geometric genus ≤ 1

Date 2026-12-13, final form of the disposal (updated 2026-12-14 with the
h⁰ = 1 containment additional disposal, §3, and 2026-12-15 with the
item-4 δ-accounting recomputation, §5.6). **The disposal is complete
(OPEN 0); the reading audit was performed 2026-12-13 and stands at all
items pass (item 2 resolved by the additional disposal of 2026-12-14,
item 4 resolved by the recomputation of 2026-12-15).** This document supersedes the 2026-12-08 draft
(`LEAF-D18-DRAFT.md`, kept for history; its open-item placeholders are all resolved here).
Companions: the audited leaves `management/d12-d16-low-genus/` (#1852, "R2") and
`management/d16-all-classes/`, whose tools and notation (PAPER-R2.md: T1–T7, Lemma G, §2.5,
Appendices A–D, G) are used throughout and are not re-proved here. Research logs: the 32R
series (32R-70, 81, 82, 83, 85, 86, 89) in `claudework/stage32_research/`, and the execution
records in `~/workspace/stage32-d18-lab/principle-track/` (file index in Appendix B).

**Scope.** Unlike the d ≤ 16 leaves, the claim below is about **unibranch** curves only. The
odd-contact filter of §1 is valid only for unibranch curves, and the conclusion's scope
changes accordingly; 32R-83 itself directs that this scope be stated in the package. The
multibranch-only classes at d = 18 were separated to 32-03 and parked by the user decision
recorded in 32R-82; they are not treated here (zero credit). Likewise this leaf does not by
itself discharge any ledger row: the formal row processing (the 32-01 census) is incomplete,
exactly as for the d ≤ 16 leaves after PR #1943, and no claim beyond the leaf predicate is
made here.

## 0. Claim

Let S̃ be the minimal resolution of the cuboid surface S, K = K_S̃, d = K·C.

**Claim D18 (unibranch scope).** Every integral unibranch non-exceptional curve C ⊂ S̃ with
d = 18 has geometric genus ≥ 2.

Status: §§3–6 establish the claim for all classes. What remains before this
leaf stands at the d ≤ 16 level is package placement (§7).
The geometric proof reserved in 32R-86 item 2 is discharged by explicit reliance on
audited results (Appendix A.3; user decision 2026-12-13), not by a new proof. Characteristic-p
computations are mod p = 10009 throughout; the directions used are those of R2 §2:
h⁰_p ≥ h⁰_0, g_p ≤ g_0 (Lemma G, T3), statements about all char-p members (§2.5).

## 1. Classes

| step | count | method |
|---|---|---|
| geometric representatives, d = 18 | 1,391,809 | split enumeration (32R-60, R2 §1), all reps |
| GLPK h⁰ judge | h⁰ = 0: 1,338,170; 1: 48,397; 2: 4,784; 3: 204; 4: 1; none: 253 | `fasth0/judge_glpk.sh` (R2 T1), 32R-70 |
| after the μ filter | 48,195 (verdict B 39,313 + C 8,882) | `mu1820/mupre.py`, 32R-81 |
| after the odd-contact filter | 21,656 | 32R-83 (`mu1820/pf18.txt`) |

Per-layer flow of the h⁰ ≥ 1 and no-decomposition populations:

| layer | judge | after μ | after odd-contact |
|---|---|---|---|
| h⁰ = 1 | 48,397 | 44,350 | 19,799 |
| h⁰ = 2 | 4,784 | 3,595 | 1,673 |
| h⁰ = 3 | 204 | 72 | 58 |
| h⁰ = 4 | 1 | 0 | — |
| no decomposition (m ≤ 3) | 253 | 178 | 126 |

- The μ filter (32R-81) is the generalisation of R2 Appendix J (route-E E05.1) to d = 18:
μ = Σ₄₈ x·E_p satisfies μ ≥ d and μ ≡ d (mod 2) for every representative (32R-81), so only the
μ = 18 layer falls (verdict A: 5,444 classes; the exclusion itself needs only μ = 18 < 20). Genus ≤ 1 needs μ ≥ 20 (g = 1) resp. μ ≥ 24
(g = 0): by Appendix A.3, r ≥ 19 resp. r ≥ 23 and r is even, and μ ≥ r since each
odd-contact branch contributes local intersection ≥ 1 and C̃·E_p ≥ 0 for all p.
- The odd-contact filter (32R-83) uses E03 (1) directly: for a unibranch curve the number r
of points of odd local intersection is computed exactly from the class,
r = odd(x) = #{p: x·E_p odd}. E03 (1) (r ≥ d − 4g + 4) together with the E04 equality
exclusion (equality holds only for the 80 curves of degree 2 or 4; d = 18 is neither)
forces odd(x) ≥ 19 (g = 1) resp. ≥ 23 (g = 0) at d = 18; see Appendix A.3 for the
audited results relied on. Classes failing either filter cannot carry a genus ≤ 1
unibranch curve and are disposed of at that point.
- The single h⁰ = 4 class has μ = 18 and is excluded by the μ filter (32R-82). The 126
no-decomposition classes surviving the filters are treated in §6.

## 2. Tools, and what "the same as d = 16" means here

The disposal machinery is R2's, applied with the same generators (the d16 reproduction gate
re-verified the enumeration, the μ filter, the GLPK judge and the disposal tallies at d = 16
before any d = 18 execution; `principle-track/GATE-D16-REPRO.md`, `gate-d16/GATE2-REPORT.md`).

"Same as 16" refers to the **proof skeleton and the predicate**: split enumeration → μ
filter → GLPK h⁰ judge at p = 10009 → member disposal of the h⁰ ≥ 1 classes (Lemma G/K/P
type arguments, pencils, nets, T7, the §4.6 scan families, the §4.7 famg families), with
the degree fixed and the genus bound on the conclusion side. The **execution** differed
substantially, and the differences are part of the record:

1. **The odd-contact filter** (§1) is new at d = 18 and is the reason for the unibranch scope.
2. **h⁰ = 1 was originally closed by containment + fast genus** (32R-85, §3), not by
Lemma K. The reading audit found the containment step to be the wrong-direction
inference R2 M1′ with no bridge in the originals, so the 8,221 contained classes are
being disposed of by the d16-type lg stage (Lemma G remainder bound; Lemma K, adapted
to d = 18 in §3, for the only-known remainder; rr for reducible remainders), running
on the izawa PC from 2026-12-14. Lemma P of d16-all-classes is not used in this leaf.
3. **Confirmation methods (Type A family)** — the largest execution change, with no d16
counterpart. Where the original jobs capped, the verdict quantity was replaced by a
cheaper sound bound (residual genus lower bounds computed without the blocking saturation
/ decomposition), each gated on already-closed cases before production use: Type A for
B4 / nr / rf / s_ (§§4.6, 5.5, 5.7), Type A-z for z_ (§5.5), Type A-ext and the sx_ direct
check for the extension-field fibres (§5.5), DCHK-ALT2 (saturation order swap) for the
D-check (§5.7), and inside B7 the caproute, bp2 base-point scheme and the E-route
principal-saturation intersect (§5.6). User decision 2026-12-09: confirmation methods take
priority over reruns.
4. **Timeout policy was reversed on measurement.** Auxiliary stages ran at 1,800 s instead
of 14,400 s (§8.2); the staged rerun at 14,400 s decided on 2026-12-07 was then measured
to close essentially nothing (the scan-family f_/x_ jobs capped again at 14,400 s with
partial outputs no further than at 1,800 s; the s_ rerun closed exactly one additional
job), and was abandoned in favour of item 3. Capped jobs were never counted as closed at
any point; every capped job is accounted for in §§4.6, 5.5–5.7.
5. **Stages skipped because they were not needed:** gx in the pencil chain (§4.3, as at
d = 16); the deg-4 extension factors closed by val accounting alone (§5.5); match
identification replacing 10 w_ computations (§5.5). Corroboration queues (y_, w_, the
izawa-PC share) were stopped once the confirmation methods superseded them; their outputs
are preserved and were used only as cross-checks where recorded.
6. Two generators had to be constructed for d = 18 (§8.3): `gen_cgs.py` (the stage-2b
genus-sum jobs; no cgs generator existed) and `mkfam_scan_d18.py` (the §4.6-type family
jobs of §5.5; the d16 fam/famc generator files do not survive). Both are recorded with
their verification gates in the execution STATE files. Further generators for the
confirmation methods and B7 are recorded in their design documents (Appendix B).

## 3. h⁰ = 1 (closed; 32R-85 + containment additional disposal 2026-12-14)

| step | count | record |
|---|---|---|
| judge h⁰ = 1 | 48,397 | 32R-70 |
| μ filter (μ ≥ 20, all x·E ≥ 0) | 44,350 | 32R-82 inventory, `prep_h1.py` |
| odd-contact filter (odd(x) ≤ 17 removed) | 19,799 | 32R-83 |
| containment (unique mod-p member contains a known curve) | −8,221 | `stoll/d18/h1_cont.json` (all 44,350 classes), `jobs.txt` |
| fast-genus jobs | **11,578, all with bound ≥ 2** | 32R-85 |

Every h⁰ = 1 class is accounted for: 11,578 / 11,578 jobs give a fast genus bound ≥ 2 (no bound
≤ 1, no give-up, after one redo round); all 11,578 `.out` files are present. The bound
applies under the R2 §2.4 (T3) premise that the mod-p member is integral: then a char-0
integral curve in the class would reduce to that member and have genus ≥ bound ≥ 2.
The containment step as originally recorded was incomplete: at d = 16 containment was
only a prefilter and the contained classes were closed by the Lemma G remainder bound
(lg tally), since containment mod p alone is the wrong direction (R2 M1′). The reading
audit (`AUDIT-REPORT-D18.md` item 2) confirmed from the home-PC originals
(32R-82/83/85) that no bridge exists there. The 8,221 contained classes are therefore
disposed of by the d16-type lg stage (`h1-containment/DESIGN.md`, final accounting
`h1-containment/STATE.md`; generator gate: byte-identical regeneration of three
d16all lg jobs, re-verified on the izawa PC 2026-12-14 before production): known
curves are saturated out of the residual Bp of the unique mod-p member; an integral
remainder with bound ≥ 2 closes by Lemma G, a reducible remainder goes to the rr
stage (component genus sum), and an empty remainder ("only-known") closes by Lemma K
adapted to d = 18 as follows. Cap-hits and bound ≤ 1 / gave-up remainders are not
counted as closed. **Results (izawa PC, 2026-12-14; tally recomputed from the
`.out` files): all 8,221 classes determined, no cap-hit, no error — integral
4,554 (remainder bounds 2–9, all ≥ 2; Lemma G), only-known 3,651 (Lemma K),
not-a-curve 2 (keys 672481, 921056: Bp itself is the unit ideal, i.e. the member
scheme is supported on the D-curves, a stronger form of only-known; Lemma K),
reducible 14, all closed with GENUS-SUM 6: 13 by the rr stage
(minAssGTZ + component genus) and one (key 29818; remainder degree 16,
p_a 5) by individual disposal on the home PC 2026-12-14 after hitting the
1,800 s cap in minAssGTZ — the plane image (degree 16, checked equal to the
remainder degree in the lg tail) factors as two degree-8 factors of
multiplicity 1, so exactly one component maps birationally onto each factor
(component degrees sum to 16 = Σ multiplicity × factor degree) and the
component genera equal the plane-factor genera 3 + 3 (gate: the same method
reproduces GENUS-SUM 6 on three rr-closed classes). The h⁰ = 1 closure
therefore stands for all 8,221 classes; the Lemma K adaptation itself is
settled by the argument below and does not depend on those results.**

**Lemma K at d = 18 (only-known remainder).** Let x be one of the 8,221 classes, so
h⁰_p(x) = 1 with unique member M_p, and suppose the lg job returns LG-ONLY-KNOWN.
Then |x|_0 contains no integral curve. *Proof.* The lg job saturates the D-curves of
the judge decomposition out of the member scheme to form Bp, then saturates out each
of the 92 known curves contained in Bp; remainder of dimension < 2 means Bp has no
curve component outside the known curves. The D-part components are known curves
(decomposition labels ≤ 92) or exceptional curves E_p over the nodes (labels > 92).
Hence M_p is supported on the 92 known curves and the 48 E_p, which is exactly the
hypothesis of Lemma K of d16-all-classes §2. That proof is degree-independent except
its final step: specialization preserves intersection numbers, the Gram matrix of the
140 known classes is non-degenerate, Pic(S̃_0) is torsion free and equals Num, so
x = Σ a_i[Γ_i] (a_i ≥ 0) and D₀ = Σ a_iΓ_i is the unique member of |x|_0
(h⁰_0(x) ≤ h⁰_p(x) = 1). The degree accounting at d = 18: 18 = K·x = Σ a_i(K·Γ_i)
with K·Γ_i ∈ {0, 2, 4} (0 exactly for the E_p, which contribute nothing to the degree
and only increase Σ a_i; the known curves have degree 2 or 4). Hence Σ a_i ≥ 5
(already the positive-degree terms satisfy Σ a_i ≥ 18/4), and in particular D₀ is not
integral: an integral D₀ would be a single term with a_i = 1, of degree ≤ 4 ≠ 18, so
the exceptional case of Lemma K (x the class of a single known curve) cannot occur at
d = 18. Thus |x|_0 = {D₀} contains no integral curve. □

## 4. h⁰ = 2 (1,673 classes after the filters)

### 4.1 Fixed components (371)

The fixfilt rule splits the 1,673 classes into 371 with a fixed component and 1,302
pencils. The characteristic-0 check (T2′, `mkfix0.py` unmodified; (m, h, D) supplied from
`fasth0/j18_glpk.txt`) gives **371 / 371 `fixed-in-char0 1`**: the component (known curves
191, nodes 180; all rows h = 2) is fixed in |x|_0, so |x|_0 has no integral member.
(`principle-track/fix0-cg/STATE.md` §1.)

### 4.2 Production and stage 2 (1,302 pencils)

| stage | jobs | result |
|---|---|---|
| critical (`crit_tail_v6`) | 2,493 (+ 22 redo) | — |
| Möbius | 1,191 (+ 11 redo) | MOBCOUNT = 1 |
| stage2m | 1,302 | status ok for all; 11,036 fibre classes, 3,005 member jobs (32 pencils have need = 0 and are closed by stage2m itself) |
| sx (members) | 3,005 | FASTGENUS ≥ 2: **1,202** (closed); MEMBER-REDUCIBLE: 1,089; FASTGENUS ≤ 1: 714 |

The 1,803 members not closed at sx (1,089 + 714) go to the cg chain. (Population and
production counts: `principle-track/PENCIL-TALLY-D18.md`, recounted from the p18 originals.)

### 4.3 The cg chain (1,803 members; open 0)

| stage | jobs | result |
|---|---|---|
| cg (component genus sums, `mkcg.py`) | 1,803 | GENUS-SUM ≥ 2: **875** (Lemma G); ≤ 1: 582 → NC; no result (capped): 346 → lg_sx |
| NC (`mknc.py`) | 582 | NC-OK **179** (closed); NC-BAD 403 → T7 |
| T7 (analyzer, `mkt7.py`) | 403 | OK **336**; Lemma G (SIGMAG ≥ 2) **67** |
| lg_sx (`mklg_d18.py`, §8.3) | 346 | all closed: LG-REMAINDER-INTEGRAL with bound ≥ 2 (bounds {4: 4, 5: 206, 6: 58, 7: 33, 8: 45}) |

Member accounting: 3,005 = 1,202 (sx) + 875 + 179 + 336 + 67 + 346 (chain). **Open 0; gx
was not used** (as at d = 16, the chain left nothing undecided). The cg stage ran at the
reduced 1,800 s cap (§2 item 4); every capped job is in the 346 and was closed by lg_sx.
(`principle-track/fix0-cg/STATE.md`, final accounting 2026-12-06.)

### 4.4 The audit-round chains

The chains that at d = 16 answer the reading audit's round-1 questions (R2 §2.5(i),
d16-all §§4.2, 4.4–4.7) were run on the 1,302 pencils
(`principle-track/h2h3-exec/H2H3-TALLY-D18.md`, machine-readable form `RESULT-H2H3.json`):

- **Removed fibres (rf).** The 628 members of fibres removed whole by v6: genus sum ≥ 2:
86; NC-OK 109; T7 OK 405; T7 Lemma G 6 — 606 closed at 1,800 s; the 22 capped are closed
in §4.6.
- **Hidden set and hidden points.** hidden: EMPTY 181 / NONEMPTY 1,121. The 1,121
hidden-point factor jobs: FACTORS 1,075 (8,200 special-factor lines),
HIDDEN-MOVING-BASEPOINT 46, **OPEN 0**.
- **Base points (bp).** BASE-OK 1,231 / BASE-NONSIMPLE 71.
- **Node charts (n, nt).** 1,112 jobs (556 node instances × 2 charts); NODE-OPEN 36, all
redone with the direct version (nt) and **all 36 closed**.
- **Stage 2b (sb chain).** 10,699 special-member jobs over 1,276 pencils (9,423 special
factors; every pencil has special factors, open pencils 0): fast ≥ 2: 9,716 (including 29
quadratic-factor members recomputed over F_p(w)); known curves removed, remainder genus
≥ 2 (lgs): 346; genus sum ≥ 2 (cgs, §8.3): 265; NC-OK (sbnc): 63; T7 OK (sbt7): 264;
T7 Lemma G (sbt7): 45. **Open 0.**
- **Identification (idc).** 3,559 jobs (cg 582 + rf 520 + nr 2,457): ID-ALL-KNOWN 3,382;
177 with an unknown component, all from nr members with verdict LEMMA-G, closed by Lemma G.
- **Generic-member checks (EXG).** The (f) check of d16-all §4.7 rerun on the main-chain
T7 jobs (t7f): 403 = OK 336 / Lemma G 67, agreeing with §4.3; and on the nr-OK members
(nrchk): **1,762 / 1,762 EXG-CHECK OK**. (For the same check inside B7 see §5.6.)

### 4.5 Non-reduced members (scan / nr / c0)

`scan.py` over the 1,302 pencils × 140 components gives 9,727 entries for this layer
(plain 1,841 + cap 7,886; families 0 — the 10 families of §5.5 are net-row entries of the
same scan run). Member jobs (nr): NOMEMBER 7,668; LEMMA-G 553; analyzer OK 1,416;
UNFINISHED (capped) 90, closed in §4.6. No entry has MEMBERDIM ≥ 2.

The c0 check (order of the generic member equals D_k) agrees on 9,726 / 9,727 entries. The
single mismatch is recorded here in full because it is the only anomaly of the layer:

> **Anomaly m_663087_126** (pencil row, h = 2, scan entry type 'cap'): C0 = 4 ≠ Dk = 3,
> not a timeout (time 0). Investigation (2026-12-07): rerunning the original `.sing`
> reproduces C0 = 4 exactly (seed 2718, deterministic); both basis elements vanish to
> order ≥ 4 at the prime ideal of component 126, and random members also give 4, while
> component 126 alone imposes order 3 (= Dk). The conditions of the other components
> jointly raise the minimal vanishing order from 3 to 4; neither the scan side nor the c0
> side is a computation error. The nr verdict for this entry is NOMEMBER, so there is no
> member to dispose of and the disposal accounting is unaffected. (At d = 16 all 441
> entries agreed; this anomaly has no d16 precedent. Investigation scripts were run
> from the home PC `/tmp/c0inv/` and are not preserved in the lab records; the
> investigation record is `h2h3-exec/STATE.md`.)

### 4.6 The capped nr / rf jobs (112 + 24): closed by Type A

The 1,800 s run left nr UNFINISHED 90 (h⁰ = 2) + 24 (h⁰ = 3, §5.4) and rf capped 22.
These were not closed by raising the cap (§2 item 4) but by the **Type A confirmation
method** (`h2h3-exec/INDIVIDUAL-ARG-SPEC.md`, `INDIVIDUAL-ARG-STATE.md`): a sound genus
lower bound LB for the residual member computed from the job header data without the
blocking minAss decomposition, gated before production (d16 m16u gate; a 7-job pilot on
completed d18 jobs, SOUND; one cross-check against an independently completed original
job, m_673345_116: Type A LB 5 = original SIGMAG 5).

- **rf 22 / 22 CLOSED** (total job time 839 s).
- **nr 113 / 113 CLOSED** (total 2,036.5 s). The 114th nr item, m_672533_137, is not a
capped job at all: it had terminated in 0 s with "member not unique (nsz = 2)" and was
misclassified as UNFINISHED by the parser; it is determined and outside the Type A target
set (single-member premise). Accounting: 114 = 113 closed + 1 determined non-target.
- Two generator defects found and fixed on the way are recorded for the audit: the
`int b1` shadowing in nr headers (a d16 d_-lineage bug; containment silently annihilated
without `kill b1;`) and the member-degree input (32, not mult(B) = 18).

**The h⁰ = 2 layer is closed, open 0.**

## 5. h⁰ = 3 (58 classes after the filters: 5 fixed + 53 nets)

### 5.1 Fixed components (5)

Rows 666683 (k = 2), 666718 (k = 2), 667030 (k = 114), 672272 (k = 7), 673978 (k = 105).
The same `mkfix0.py` procedure as §4.1 (h = 3 for all five) gives **5 / 5
`fixed-in-char0 1`**: the component is fixed in characteristic 0 and the class carries no
integral member.

### 5.2 The net jobs and their candidate points (e_)

The 53 nets give 94 jobs (`net_plan.py`; 41 nets with 2 decompositions, 12 with 1).
**All 94 jobs are complete** (verdict line present, final time ≠ 86,401, dp file present;
tally recounted from the `.out` originals, `principle-track/d18-nets/NETS-TALLY.md`):

- CANDIDATES in 74 jobs, NO-CANDIDATES in 20 jobs.
- **Candidate points: 202 in total** (183 in the original run + 19 in the resumed jobs);
38 of the 53 nets have candidate points, **15 nets have none and are closed at this
stage**. Degree distribution: deg 1: 197, deg 2: 1, deg 3: 3, deg 4: 1. No job has a
positive-dimensional candidate locus. `always_hidden` is empty for every net.
- 13 jobs that had never run and 2 jobs that had hit the original 24 h cap were completed
in the 2026-12-04/05 resumption; the 2 capped jobs needed the recorded adaptation of §8.4.

The candidate points are the output of this stage; their disposal is §5.3.

### 5.3 Disposal of the candidate members (B1–B5) and the finite bad members

| stage | jobs | result |
|---|---|---|
| B1 (m, candidate-point members) | 202 | REDUCIBLE 140; closed by fast genus ≥ 2: 8; 194 on to B4 (140 reducible + 18 FG-LOWER ≤ 1 + 36 not-finite) |
| B2 (D-check, d_) | 94 | completed 30 at 1,800 s (POSDIM 29, FINITE 1); capped 64, determined in §5.7. Positive-dimensional families → §5.6; finite bad members → B3 and §5.6 |
| B3 (dm, finite bad members, deduplicated by ideal) | 233 | REDUCIBLE 87; closed by fast genus ≥ 2: 140; 93 on to B4 |
| B4 (Lemma G recomputation, genus sums) | 287 (= 194 + 93) | genus sum ≥ 2: 92 closed; < 2: 145 → B5; capped 50, closed in §5.7 |
| B5 (T7, HH = 3) | 145 | OK 141; Lemma G 4; **open 0** |

The 466 finite bad-member lines printed by the partial B2 outputs were the provisional
form only. The final finite bad-member population, from the completed D-check (§5.7) and
the B7 block completion (§5.6), is **1,539, all closed**: 233 already disposed above
(B3 → B4 → B5 plus the B4 capped part via Type A), 1,282 in the B7 production
(dm2 1,062 / b42 128 / b52 65 / Type A 27), and 24 increments from the completed blocks
(dm2 20 / b42 2 / b52 2). One record discrepancy of a single member (final unique count
1,353 in the inventory vs 1,354 in the normalised reconstruction; deg-1 count 796 vs 797)
could not be localised; disposal was performed on the **superset** of 1,130 undisposed
members, so if the inventory is right the extra disposal is harmless and nothing is
missing. This is stated here rather than silently absorbed (`B7-BUILD-STATE.md` §10).

### 5.4 Non-reduced members of the net rows (nr / c0)

The same scan as §4.5 gives 682 entries for the net rows (plain 470 + cap 212):
NOMEMBER 170; LEMMA-G 142; analyzer OK 346; UNFINISHED (capped) 24, closed with the
h⁰ = 2 nr items in §4.6. The c0 check agrees on **682 / 682** entries.

### 5.5 The scan families (R2 §4.6 type): 10 / 10 closed

The scan of §§4.5/5.4 produced 10 entries with hh ≥ 2, all on net rows, all with a node
component (row, component k): 666565 (96), 666885 (108), 666949 (108), 667067 (103),
667438 (130), 667438 (131), 672431 (122), 672657 (122), 672860 (122), 673590 (135) — the
family of pencils through the net member containing 2E_p. These are one-parameter families
of non-reduced members, disposed of by the §4.6 + Appendix G procedure (generic member by
Lemma G; special members via the two representations, critical scheme, hidden points, node
charts, base points; extension-field fibres by conjugate-sum genus or direct check), with
the reconstructed generator `mkfam_scan_d18.py` (§8.3; regression gate on the d16 family
28246_121: generated f_ / c_ byte-identical to the originals with outputs agreeing,
x_ FIXC/FIXE lines agreeing, collector special lists reproduced 12 / 9).

**First five (closed 2026-12-07):** 666565_96, 667438_130, 667438_131, 672860_122,
673590_135 — each with all 20 accounting items closed: generic by Lemma G (SIGMAG 5);
rep1 special members 10 / 10; rep2 special members 9 / 9 (5 by Σg(Y) = 2 in the second
representation, 4 low-genus members identified with already-closed rep1 members by
linear-condition matching; 2 of these needed the additional ideal-ratio test plus
full-decomposition comparison recorded in `scanfam-exec/STATE.md`). No base points
(y² = 0), no extension-field factors, hidden points all NONE.

**Type B five (closed, declared 2026-12-11):** 666885_108, 666949_108, 667067_103,
672431_122, 672657_122. Their f_ and x_ jobs capped at 1,800 s and again at 14,400 s
(partial outputs no further), so the generic member and the Fix data were obtained by the
Type B route instead. Stage evidence (`scanfam-exec/STATE.md`, "Type B 5 family 閉鎖宣言"):

- generic member: genus exactly 7, closed (Type B audit, 2026-12-09; the member at
u = 9091 is non-special in both representations, irreducible of degree 12 with
δ_total = 0 and Fix genus 0, so the generic genus is exactly 7, not only ≥ 7);
- rep1 special members s_ **138 / 138 closed**: 20 completed in the first pass, 118 by
Type A (LB 5–7, total job time 78.2 s; gate on the 19 completed jobs, no contradiction —
the gate jobs were all ALLKNOWN, so the LB ≥ 2 path rests on the same tail already
exercised for B4 / nr and on the Type A inequality, not on this gate);
- rep2 special members **143 / 143 closed**: z_ determined for all 143 by Type A-z
(gate 46 / 46 agreement; CLOSED 123 + CLOSED-EXACT 10 + EXACT-LOW 9, plus 1 previously
determined). The 46 gate jobs were all ALLKNOWN with excess 0, so the pa − δ path
(123 production jobs) and the excess > 0 branch (5 jobs) first fired in production.
Determination was accepted under the same standard as s_ — gate passed plus internal
checks (V-A2Z degree identity) — by user decision 2026-12-10, replacing the initial
condition of corroboration against the original z_ reruns; that corroboration continues
as backing and any contradiction reopens the determination (`TYPEA-Z-DESIGN.md` §4, §6).
The 10 low members (EXACT-LOW 9 + the previously determined one)
identified with closed rep1 members by match, **10 / 10 MATCH** (gate: byte-identical
regeneration of a closed family's match jobs; identified s_ members all analyzer OK);
- hidden points: HIDPT all NONE; base points y² = 0 for all five;
- extension-field fibres: **all 140 factors closed** — deg-2 93 by Type A-ext
(LB2 min 10 / median 14 / max 14 against threshold 4, no cap-hits), deg-4 16 by val
accounting (no computation), deg-3 23 + deg-4 8 by the sx_ direct check (λ max 2 against
criterion 5, longest 46 s, no cap-hits). The val accounting is the factor-wise form of
the extbound apparatus: for a factor α, val(α) = (critical per-fibre length, or 1) +
Σ (node length // d) bounds δ(Y_α) together with the partner representation's maximum
val, the critical-length part by R2 Appendix G item 6 (δ ≤ critical-scheme length);
closure needs val(α) + partner max ≤ allowed = g(Y) + g(Fix) − 2 = 5. All 16 factors
have val = 2 (critical length 2, node contribution 0) and partner max 3, sum 5
(`EXT-CONFIRM-DESIGN.md` §8).

Correction of record: an earlier tally line read "e_ 10 / 10 complete" for the
extension-fibre jobs of these families. That was wrong: all 10 e_ jobs hit the 1,800 s cap
with **0 verdicts** (verified from the `.out` originals, 2026-12-11). The ext stage was
closed by the confirmation route above, not by e_. The y_ / w_ corroboration queues were
stopped by user decision on 2026-12-11 once superseded (outputs preserved).

### 5.6 B7: positive-dimensional families of the D-check — 121 / 121 closed

The completed D-check (§5.7) returns positive-dimensional bad families. The provisional
count in the 2026-12-08 draft (140 (job, curve) pairs, 110 line families + 1 exception,
from partial outputs) is superseded. Final inventory, after completing the 34 unprocessed
curve blocks (§5.7): **121 families — 116 line families + 5 non-line families — 151
(job, curve) pairs over 70 jobs, all closed, OPEN 0** (`h2h3-exec/B7-BUILD-STATE.md` §10,
collating workstreams A–F; verdicts counted from output content, never from file counts).
The non-line families are irreducible curves in the net P²: three of degree 10
((672770_1, G55, mult 2), (672798_1, G86), (672798_1, G90)) and two of degree 12 found only
when the 34 blocks were completed ((663071_1, G55, mult 2), (663086_1, G55, mult 2)). The
block completion also added one curve to an existing line family (pair count +1, family
count unchanged). There is no non-line precedent at d = 16.

Disposal of the 116 line families follows the famg apparatus of R2 §4.7 + Appendix G
(pipeline mkfam2_d18 → gen_famg_d18 → milp2 (rep 2) → base points → collect/mkmem
(special members) → hgen → nodegen → extbound/mkext/mksx), with the following recorded
deviations, each gated before production (`B7-CAPROUTE-DESIGN.md`,
`B7-BASEPOINT-DESIGN.md`, `B7-PROD-*-STATE.md`):

- f_ / x_ capped for 90 of the 116 families at the reduced cap. The **caproute**
confirmation route determined all 90 (generic genus exact for 85, Type A lower bound 10
for the remaining 5, used as the conservative generic-genus input downstream
(allowed = LB − 2 in the recorded instance); 450 jobs, no cap-hits), and xb_ supplied
the Fix data downstream.
c_ capped for 5: 2 closed by rerun at 7,200 s, 3 by a criteu superset synthesis (sound
over-approximation) whose true per-fibre value 1 was then forced by length accounting,
giving extbound OK; the 183 capped sx jobs of those 3 families are thereby unnecessary
and are **not** used as closure evidence (kept on record as capped, no verdict).
- Downstream (milp2 / r / n / n2 / hidden) determined for all 115 families reaching it
(116 − 1 Fix-skip); the 2 no-rep2 families (672798_0_2, 672798_0_3) recovered their alt
after a fasth0 table gap was found and fixed, and completed every downstream stage.
- Special members: **9,465 / 9,465 verdicts** (direct jobs capped for the cap families,
so the Type A route was used: cap 600 s, median 112 s).
- extbound: OK 92, CHECK 21 resolved (sx verdicts 477) over the first 113 downstream
families, and OK for both no-rep2 families (rep1/rep2 sums 5 ≤ 9 and 4 ≤ 7), covering
all 115 downstream families; 672770_1_0 closed by Fix-skip
after its sx anomaly was traced to an unidentified fixed component C8 (degree 8, genus 3).
- Base points: the direct nb computation did not confirm simple base points (87 of 156
jobs capped; verdicts often had local-length sum > y²). Measurement showed the excess
was chart duplication plus buried fixed-component length, not non-simple base points. The
**bp2 confirmation scheme** (residual-pencil intersection; gate: agreement on all 35
closed y² = 0 families and one d16 family against PAPER-R2 §4.7) resolved all 80
families (75 verdicts + 3 anomalies disposed individually, plus bp2 verdicts for the
2 no-rep2 families): simple base points, total y².

The 5 non-line families are closed by **δ-accounting** with individual disposal of the
special orbits (`B7-EXCEPTION-SPEC.md`, `B7-PROD-C/F-STATE.md`): degree-10 three with
Σg ≥ 4 (G55, δ ≤ 10) resp. Σg ≥ 2 (G86 / G90, δ ≤ 12); degree-12 two with δ_total ≤ 5,
Σg ≥ 8. Orbit disposal for the degree-12 pair: 52 jobs, all CLOSED. The premises of the
accounting, and what they rest on:

- **λ_p ≥ δ_p off DL/node**: λ_p is the local length of the critical scheme at a reduced
point of the member Bp, i.e. the Milnor number μ_p, and δ_p ≤ μ_p for reduced germs is
R2 §2.5(i) (Deligne, SGA 7 XVI), part of the audited R2 apparatus this leaf builds on
(§2). This λ is not the Tjurina length of R2 Appendix G.6. The add-back scheme lengths
(ab2c etc.) were originally counted as the same λ_p in the workstream records; an
external audit (2026-12-14) showed that identification is false in general (a hyperplane
section length can fall below δ_p), so the degree-10 three families were recomputed
without added equations (2026-12-15, `h2h3-exec/izawa-delta4-results/STATE.md`):
saturating by generic node forms g3 instead of fnode = b1b2b3c puts the c = 0 critical
points into the finite part at full length μ_p (lengths 657 / 508 / 508 against the
fin0 gate 584 / 464 / 464), and every undisposed q orbit has μ-sum ≤ 4 (G55 ≤ 2);
the fibre > 4 orbits are exactly the individually disposed ones (cn, sp, high-fibre
sxa). The designed gap check turned out vacuous (the g3 forms span only a 2-dimensional
space) and was repaired with 27 independent random forms (rank 29/29, all gap schemes
empty), forcing any missed point to be a node (the all-monomials scheme contains
NODEGEN), which the node channel already accounts for. Hence DL/node-exterior δ ≤ 4
rests on full lengths μ_p alone (`AUDIT-REPORT-D18.md` item 4, resolved).
- **Enumeration completeness**: a non-reduced member gives a positive-dimensional
critical component, which lies in the E-fibre or in one of the saturation channels
(DL / node / contains / base / LC0 / s0); the finite-part lengths after saturation
(464 / 584 / 580), the 795 empty gap schemes and the empty eadd2 schemes certify that
no positive-dimensional critical component lies outside these channels
(`B7-CAPROUTE-DESIGN.md` §10.13, `B7-PROD-F-STATE.md`).
- **y·DL_i class values** (DL channel intersection bounds) are class arithmetic of the
R2 apparatus, not independently measured (dlq0 measurement was stopped as too heavy);
recorded as a premise in `B7-PROD-F-STATE.md`.

Two implementation incidents inside B7 are part of the record
(`B7-PLUSPLUS-AUDIT.md`):

- A generator bug (`gen_sxa.py` emitting `++` syntax errors on positive-coefficient
terms) caused all 40 cap-hits of the exception-side sxa queue — compute weight was not
the cause (closed 5 = no error, capped 40 = all error). Fixed and regenerated as sxaf;
gate: the closed 5 reproduced in full agreement; **sxaf 45 / 45 CLOSED**. A full scan of
the A/B/C trees and sibling patterns found the bug confined to the old sxa files; no other
queue was affected.
- The EXG audit (f) check (generic member not special along the D curve, NN ≠ F0) had
silently never run in the b52 jobs (65) or the original b5 jobs (145): the generator
inserted a block assuming F0/F1 definitions the dm-lineage headers do not provide. The
verdict rule does not use EXG, so no closure depended on it; both sets were nevertheless
rerun with the definitions inserted (b52 2026-12-12, b5 2026-12-13 by user decision):
**EXG-CHECK OK 210 / 210, verdict lines in complete agreement with the original outputs.**
A third defect (C-side t7, 2 jobs, undeclared `int js`) was likewise fixed, rerun, and
reproduced byte-identical output.

### 5.7 The capped D-check and B4 jobs: determined

- **B4 capped 50 / 50 closed** by Type A (pilot 5 + remaining 45; LB 5–10,
2–48 s each; gate PASS before production). The B4 50 were never in the staged rerun queue.
- **D-check capped 64 / 64 determined** by DCHK-ALT2 (saturation order swap; gate 30 / 30
on completed jobs): the 63 production jobs give POSDIM 31 + cap-but-POSDIM-determined 9 +
FINITE 23, and the separate probe job is POSDIM. Together with the 30 completed at
1,800 s this determines all 94 D-check jobs and fixes the B7 inventory of §5.6.
- **The 34 unprocessed curve blocks** in 9 cap-hit D-check jobs (the reason the inventory
was a lower bound) were completed by the **E-route**: the blocking saturation replaced by
principal saturations intersected coordinate-wise, using the identity
Z : I^∞ = ∩_i Z : f_i^∞ — the resulting ideal is mathematically identical. Gate: all 25
verdict blocks reproduced exactly (kind, finite bad-ideal sets, POSDIM Q), plus the
cap-but-determined block; then the 8 cap-no-verdict blocks all reached verdicts
(POSDIM 2 — the degree-12 families of §5.6 — and finite 6, whose 24 new finite bad
members are disposed in §5.3). Blocks 34 / 34 determined; the inventory is no longer a
lower bound.

**The h⁰ = 3 layer is closed, open 0.**

## 6. h⁰ = 4 and the no-decomposition classes (closed)

- h⁰ = 4: the single class has μ = 18 and is excluded by the μ filter (32R-82).
- No decomposition with m ≤ 3: 253 classes; after the filters 126 remain, and all 126
were recomputed with m = 4: **h⁰ = 0 for all 126** (32R-89; the same method as d16-all
§1, rep 50489). The other 127 were removed by the μ / odd-contact filters.

## 7. Status: what remains

The disposal is complete: every layer (h⁰ = 1, pencils and the cg
chain, nets, fix0, nr, rf, B4, D-check, scan families, B7) is closed, in unibranch
scope, OPEN 0. Remaining, in order:

| # | item | state |
|---|---|---|
| 1 | audit package assembly (Appendix A) | not started; repository write requires user approval |
| 2 | geometric proof of 32R-86 item 2 (Appendix A.3) | discharged by explicit reliance on audited E03 (1) + E04 (user decision 2026-12-13); no new proof |
| 3 | reading audit under the owner's audit standard (#1851) | performed 2026-12-13 (`AUDIT-REPORT-D18.md`): items 1, 3, 5–11 pass or pass after wording fixes applied; item 2 (h⁰ = 1 containment) resolved by the additional disposal of 2026-12-14 (§3, 8,221/8,221 closed); item 4 (δ-accounting premises) resolved by the recomputation of 2026-12-15 (§5.6, DL/node-exterior δ ≤ 4 at full length μ_p) |
| 4 | individual disposal of key 29818 | done 2026-12-14 on the home PC (plane-factor genus 3 + 3, GENUS-SUM 6; §3) |

Until package placement is done, this leaf does not stand at the d ≤ 16 level
(PR #1943) and Claim D18 should be cited as disposal-complete, audit-pass,
placement-pending. Multibranch classes remain separated
to 32-03 and parked (32R-82); the ledger census remains incomplete (see Scope).

## 8. What the reading audit should check

1. The two filters of §1 at d = 18: the μ generalisation (32R-81) and the odd-contact
filter (32R-83, E03 (1)), including the scope statement (unibranch only) and the
reliance statement discharging 32R-86 item 2 (Appendix A.3).
2. The h⁰ = 1 chain of §3 (containment over all 44,350 classes; 11,578 jobs, all
bound ≥ 2).
3. The confirmation methods and their gates (§2 item 3): Type A soundness (the LB
quantity and its premises) and gate coverage for B4 / nr / rf / s_; Type A-z (gate 46 / 46)
and the standard under which z_ determination was accepted; Type A-ext (LB2 definition,
threshold 4) and the sx_ criterion (λ ≤ 5); DCHK-ALT2 (gate 30 / 30; the 9
cap-but-POSDIM-determined jobs and what their partial finite counts do and do not feed);
B7 caproute, bp2 (gate: 35 closed families + 1 d16 family), and the E-route identity
Z : I^∞ = ∩ Z : f_i^∞ with its 25-block reproduction gate.
4. The non-line δ-accounting premises (§5.6): λ_p ≥ δ_p, completeness of the critcurve /
E-fibre / contains enumerations, and the orbit disposals.
5. The parameter changes and constructed generators of §8.2–8.3, and the nets resumption
and Z1 adaptation (§8.4).
6. The c0 anomaly m_663087_126 (§4.5): the conclusion rests on the rerun reproduction and
the vanishing-order computation recorded in `h2h3-exec/STATE.md`.
7. The cgs construction (§8.3): GENUS-SUM measured by the spliced jobs must be the same
quantity as the cg jobs of §4.3 compute.
8. The scan-family generator reconstruction (§8.3) and its regression gate; the Type B
generic-genus-7 determination (§5.5).
9. The B7 inventory arithmetic (§5.6): 119 + increments = 121 families / 151 pairs; the
finite bad-member superset disposal and the unlocalised record discrepancy of 1 (§5.3);
that the 183 capped sx jobs and the capped h_ parts are nowhere used as closure evidence.
10. The implementation incidents (§5.6): the `++` generator bug confinement scan, the
EXG audit (f) reruns (210 / 210), the t7 `js` fix, and the nr-header `b1` shadowing (§4.6).
11. That capped jobs are nowhere counted as closed, and that the open-0 accounting of
§§3–6 matches the tallies (`RESULT-H2H3.json`, `TALLY.json`, B7 accounting JSONs) when
counted by verdicts, not files.

### 8.1 (reserved)

### 8.2 Timeout parameter changes (user decisions, recorded)

- cg stage: 14,400 s → 1,800 s (2026-12-06). One word in `runone.sh` (original kept as
`runone.sh.orig14400`); generators unchanged. Rationale recorded in `fix0-cg/STATE.md`:
the stage is bimodal (jobs finish in ≤ 10 s or run to the cap), and no-result jobs have
the sanctioned lg_sx route, which closed all 346. NC / T7 / lg_sx kept 14,400 s.
- h⁰ = 2 / h⁰ = 3 auxiliary stages (nr, rf, scan-family f_/x_, B2, B4, …): run at
1,800 s (2026-12-06, generalising the nr decision to stages jamming the same way). Capped
jobs were carried as open items, not closures.
- Staged rerun at 14,400 s (decided 2026-12-07 for nr / rf / D-check and the scan
families): measured to close essentially nothing (§2 item 4) and abandoned; confirmation
methods took priority by user decision 2026-12-09. The rerun lists and partial outputs are
preserved as insurance records.
- Inside B7 production, caps were set from measured verdict-time distributions (f_/x_
unstarted 1,800 → 300 s: verdicts max 22 s / 42 s, no verdicts in 300–1,800 s, avoiding
≈270,000 CPU-seconds of cap tail; c_ kept 1,800 s since verdicts reach 1,069 s; b42
300 s; sxaf kept 1,800 s, verdicts to 1,290 s). Recorded in `B7-BUILD-STATE.md` §10.

### 8.3 Constructed generators

- `mklg_d18.py` (lg_sx): variant of `p16all/mklg.py` differing only in the docstring and
the target list, read from `cg_noresult.txt` (346 jobs) instead of the 4 hard-coded d16
jobs. Q definitions and PRE taken from the d16 originals as in the original generator.
- `gen_cgs.py` (stage-2b genus sums): d18 had no cgs generator. The cgs jobs were
constructed by splicing the genus-sum block of the cg jobs (self-contained given Bp) into
the sb job headers plus the LIB lines, so that GENUS-SUM is measured for the sb members in
the same way as in §4.3. Recorded in `h2h3-exec/STATE.md`; the same splice at d = 16
reproduced the original cgs outputs 55 / 55 (`gate-d16/GATE2-REPORT.md` §2).
- `mkfam_scan_d18.py` (scan families, §5.5): the d16 fam/famc generator files do not
survive (only the `.sing` originals). The generator was reconstructed from the structure
of the originals plus the isomorphic parts of `famg/gen.py`. Regression gate, passed
before any d18 job ran: for d16 family 28246_121 the generated f_ / c_ are
byte-identical to the original `.sing` files and their outputs agree completely
(f_: MEMBERDIM 2, SIGMAG 5); for x_ the FIXC/FIXE output lines agree down to the
seed-dependent coefficients (byte identity of the x_ job file itself is not recorded);
and the collector reproduces the original special-member job lists (rep1: 12, rep2: 9).
- Confirmation-method and B7 generators (Type A / A-z / A-ext / sx_, DCHK-ALT2, caproute,
bp2, E-route `gen_e.py`, famg pipeline) are recorded with their gates in the design
documents of Appendix B; each was gated on already-closed cases before production use.
- `stage2m_map.py` was rerun with DIR=p18 to produce `sxmap.json` for mkt7.py (only the
map was taken; the regenerated sx files were not used). The 3,005 keys agree with the sx
job list.
- The (m, h, D) supply for `mkfix0.py` was rerouted through a same-name path shim
containing rows generated from `fasth0/j18_glpk.txt` (the d18 analogue of the d16 h0pos
file does not exist). `mkfix0.py`, `mkcg.py`, `mknc.py`, `mkt7.py` are unmodified.

### 8.4 The nets resumption and the Z1 adaptation

The 15 unfinished net jobs were rerun from the original scripts (2026-12-04/05,
`d18-nets/STATE.md`). The 2 jobs that had hit the 24 h cap (e_666075_0, e_672421_0) had
stalled in the Z1 saturation itself (script lines 120–121; the z1 file is written at line
145, so no z1 existed), not in step C. With the user's explicit approval (2026-12-04),
these two jobs — and only these — were rerun with a variant forcing the script's own
else-branch (the original triple-saturation definition of Z1, the path the script itself
uses when its v3 check fails) for the Z1 step only: one inserted line (`okh = 0` before
`ideal Z1;`). Diffs are saved as `d18-nets/adapt_e_666075_0.diff` and
`d18-nets/adapt_e_672421_0.diff`; both outputs carry the ADAPT marker and completed
(e_666075_0: NO-CANDIDATES; e_672421_0: CANDIDATES 1, the point (u+3850v, s0−4666v)).
Everything downstream of Z1 is the original script.

### 8.5 Implementation incident (found and repaired)

The hp generation of the h⁰ = 2 audit chains was first launched under `/usr/bin/python3`,
which lacks scipy, and failed with the hp stage producing 0 jobs (master5). It was redone
under the venv python (`/root/venv_flint/bin/python`, which has scipy/flint) as master5b:
1,121 jobs generated and run, OPEN 0 (§4.4). No result of master5 was used. (Recorded in
`h2h3-exec/STATE.md`.) Further incidents found by audit and repaired — the `++` generator
bug, the EXG audit (f) non-execution, the t7 `js` declaration, the nr `b1` shadowing —
are recorded in §§4.6 and 5.6.

## Appendix A. The audit package: contents and reproduction

Modelled on `management/d16-all-classes/` (CONTRACT / PAPER / RESULT / AUDIT-REQUEST /
MANIFEST). The package will be assembled in the repository only with the user's approval;
this appendix is the table of contents of what it must contain.

### A.1 Files

| package file | content | d18 source (this lab) |
|---|---|---|
| CONTRACT.md | claim, status, scope (unibranch), audit history | this document §§0, 7 |
| PAPER.md | the leaf paper | this document |
| RESULT.json | counts and status, machine-readable | `h2h3-exec/RESULT-H2H3.json` (h⁰ = 2/3), `pencil-tally-d18/TALLY-P18.json`, `d18-nets/tally-inputs/tally.json`, `scanfam-exec` TALLY.json, B7 accounting JSONs (`b7prod-{a,b,c,d,d2,e,f}/`), 32R-85/89 records (h⁰ = 1, no-decomposition) — to be merged into one RESULT.json |
| AUDIT-REQUEST.md | reading-audit request with the check list | this document §8 |
| MANIFEST-sha256.txt | sha256 of every package file | to be generated at assembly; input/output hash lists already kept per stage (e.g. `d18-nets/n18_SHA256SUMS.txt`, `results15_SHA256SUMS.txt`) |
| code/ | the generators as run, incl. the d18 variants of §8.3 and the adaptation diffs of §8.4 | home PC `claudework/stage32_research/stoll/` (originals) + the working trees `/root/d18-fixcg/`, `/root/d18-h2h3/`, `/root/d18-nets-work/` |
| results/ | tallies and small result files for every count quoted | the STATE / TALLY files of Appendix B |
| logs/ | the research logs | 32R-70, 81, 82, 83, 85, 86, 89 + the execution STATE files |

Generated data (Singular inputs/outputs, the all-representative shards) stay local, as in
the d16 leaves.

### A.2 Reproduction

- The d16 reproduction gate (`principle-track/gate-d16/`: enumeration, μ and judge
byte-identical; disposal tallies reproduced 105 / 105) is the standing verification that
the machinery used here computes what the audited leaves computed.
- Every d18 stage above names its generator, its input files and its verdict markers;
rerunning a stage from the working trees reproduces its `.out` files (fixed seed 2718
where the scripts use one). Per-job `.sing` / `.out` pairs are preserved for all d18
stages.
- The constructed generators carry their own gates (§8.3): byte-identical reproduction of
the d16 family 28246_121 (scan families), the d16 regression on job 27882 (famg pipeline,
`B7-FAMG-D18-SPEC.md`), and the confirmation-method gates of §8 item 3.

### A.3 32R-86 item 2: reliance on audited E03 (1) and E04

32R-86 records, for this audit package ("Keep 2 … for the d=18 audit package"), item 2:
**a geometric proof of the per-projection bound r ≥ 2 max N_i − 4g + 4**. That proof is
not written anywhere in the d18 records. By user decision (2026-12-13) this package
takes the alternative form: it states explicitly which audited results the filter layer
of §1 rests on, and no new geometric proof is supplied.

What §1 actually uses, and what is relied on:

- **E03 (1)**: for an integral non-exceptional curve of degree d ≥ 1 and geometric genus
g ≤ 1, r ≥ d − 4g + 4, r > 0 and r even, where r is the number of points of the
normalisation over ∪E_p with odd local intersection. Relied on for: the odd-contact
thresholds and, via μ ≥ r, the μ thresholds of §1. The statement with full proof is
PAPER-R2 Appendix K (Lemma K), reproduced there for re-audit with the d12–d16 package;
that package's reading audit passed (round 5, 2026-11-06, conditional on wording
should-fix items answered in PAPER-R2 §R.6; CONTRACT.md of d12-d16-low-genus, BUILDS ON
line). The proof's only hypothesis on the curve is the standing one (integral, not an
E_p, d ≥ 1), which Claim D18's scope (integral unibranch non-exceptional, d = 18)
satisfies; the unibranch hypothesis is used only to compute r from the class
(r = odd(x), §1), not in E03 (1) itself.
- **E04 equality exclusion**: equality r = d − 4g + 4 holds only for 80 curves, all of
degree 2 or 4 (route-E, executing audit PASS; cited in PAPER-R2 Appendices J–K).
Relied on for: the +1 in the §1 thresholds. E03 (1) alone gives r ≥ 18 (g = 1) resp.
r ≥ 22 (g = 0) at d = 18; since d = 18 ∉ {2, 4}, equality is excluded, so r ≥ 19 resp.
r ≥ 23, and r even then gives μ ≥ r ≥ 20 resp. μ ≥ 24. The thresholds as computed
(odd(x) ≥ 19 / 23, μ ≥ 20 / 24) therefore rest on E03 (1) + E04 + parity, not on
E03 (1) alone.

The per-projection bound r ≥ 2 max N_i − 4g + 4 itself is not used anywhere in this
leaf: no step of §§1–6 invokes it (the Appendix K proof of E03 (1) sums the two
projections and does not pass through the per-projection form). Item 2 is therefore
discharged for this leaf by the reliance above. If the auditors require the
per-projection proof itself as a package deliverable beyond what the leaf uses, that
remains a separate item requiring the 32R-86 definitions from the home-PC originals;
it is not claimed here.

## Appendix B. Source records for this document

All counts above were checked against these final accountings (not copied from summaries):

- h⁰ = 1: `principle-track/D18-REMAINING.md` §1 (32R-82/83/85 collation, with the home-PC
originals `stoll/d18/`).
- Population flow, h⁰ = 4, no-decomposition: `D18-REMAINING.md` §§0, 4
(32R-70/81/82/83/89).
- Nets: `principle-track/d18-nets/NETS-TALLY.md` (recounted from all 94 `.out` files;
hash-verified against `n18_SHA256SUMS.txt` and `results15_SHA256SUMS.txt`); resumption
and adaptation: `d18-nets/STATE.md`, `adapt_e_666075_0.diff`, `adapt_e_672421_0.diff`.
- Pencils (population, production, sx classification): `principle-track/PENCIL-TALLY-D18.md`
with `pencil-tally-d18/TALLY-P18.json`.
- fix0 and the cg chain: `principle-track/fix0-cg/STATE.md` (final accounting 2026-12-06).
- h⁰ = 2 audit chains, h⁰ = 3 B-chain: `principle-track/h2h3-exec/H2H3-TALLY-D18.md`
(incl. 2026-12-11 / 2026-12-13 addenda) and `RESULT-H2H3.json`; execution detail and the
c0 investigation: `h2h3-exec/STATE.md`.
- Confirmation methods (B4 / nr / rf / D-check): `h2h3-exec/INDIVIDUAL-ARG-SPEC.md`,
`INDIVIDUAL-ARG-STATE.md`.
- Scan families: `principle-track/scanfam-exec/STATE.md` (incl. the Type B closure
declaration, 2026-12-11), `TYPEA-Z-DESIGN.md`, `EXT-CONFIRM-DESIGN.md`, `SX-DESIGN.md`;
specification: `h2h3-exec/SCAN-FAMILY-D18-SPEC.md`.
- B7: `h2h3-exec/B7-BUILD-STATE.md` §10 (final accounting), `B7-PROD-A/B/C/D/D2/E/F-STATE.md`,
`B7-PLUSPLUS-AUDIT.md`, `B7-CAPROUTE-DESIGN.md`, `B7-BASEPOINT-DESIGN.md`,
`B7-EXCEPTION-SPEC.md`, `B7-SPEC.md`, `B7-FAMG-D18-SPEC.md`.
- d16 model documents: repo `stages/stage32/management/d16-all-classes/` (PAPER.md,
CONTRACT.md) and `d12-d16-low-genus/` (PAPER-R2.md, CONTRACT.md).
- Superseded draft and update checklist: `leaf-d18/LEAF-D18-DRAFT.md` (2026-12-08),
`leaf-d18/LEAF-D18-UPDATE-CHECKLIST-20261212.md` (all items applied 2026-12-13).
