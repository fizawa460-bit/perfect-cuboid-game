# Stage32 goal and stop contract

Status: ACTIVE prospective execution guardrail for Stage32 mainline, integrated by the active `stages/stage32/controller.json`.

## Authority split

The hostile-audited Stage32-00 roadmap / PR #1339 is authoritative for the **finite mathematical target and receiver semantics**: the frozen unibranch `d<=176 / d<=192` windows, separation of numerical census from effectivity, and the separate multibranch ledger.

The choice of **b16 as the default final d16 calibration bound**, the no-automatic-b18 rule, and the mandatory post-b16 feasibility gate are new operational guardrails introduced by PR #1418. They are not claimed as already audited by #1339 and grant no mathematical, theorem, receiver, or endpoint credit.

The post-b16 literature-receiver reduction audit is a later operational priority. It does not alter the inherited finite target by assertion: it may reduce the production population only where independently source-locked published results are exactly adapted and hostile-audited against the Stage32 population.

The active controller must obey this guardrail for Stage32-main execution. If an older controller field such as `next_norm_wall=TO_BE_SELECTED_BY_RESOURCE_PROFILE` conflicts with this contract, the stop-contract restriction controls d16 calibration: selection is bounded by b16 unless the explicit post-b16 exception below is satisfied.

## Final Stage32 goal and dependency DAG

Stage32 is not complete when one d16 norm bound closes. The inherited audited finite target is the Stage29/Stage32 low-genus Picard production contract.

The dependency structure is **not** a strict 32-01 -> 32-02 -> 32-03 chain:

- `32-01`: complete and retained. It fixed the frozen `d<=176 / d<=192` windows and the population (178 is a row count, not a degree), and there is no separate 32-01 work left to run. `FULL_D176_D192_NUMERICAL_ORBIT_CENSUS=false` below refers only to the formal discharge of ledger rows; what remains is binding the 32-02 leaf evidence to those rows once 32-02 reaches the top of the windows, at which point that flag and only the numerical component of `R29-LG2` can be set complete.
- `32-03`: complete the separately firewalled multibranch-at-node ledger `R29-LG2-MB`. This unit may run after or in parallel with `32-01` when resource and evidence safety permit, exactly as the active controller allows.
- `32-02`: after `32-01`, rigorously dispose every numerical survivor by effectivity / boundary / explicit-carrier evidence until `UNKNOWN_EFFECTIVITY_SURVIVOR_COUNT=0`; only then may `R29-LG2` and `R29-LG2-EFF` be discharged.
- `32-04`: blocked until **32-02 and 32-03 are complete** (32-01 is already complete and retained, above); then synthesize the low-genus carrier result and final certificate required by the active controller.
- `32-05`: after 32-04, hostile audit the integrated result. Only after all required closure criteria pass may `STAGE32_CLOSED=true`.

None of these steps by itself proves Perfect Cuboid existence or nonexistence.

## d16 calibration stop rule

The active d16 Aut-canonical exact route is a production-engine calibration route, not an unbounded mathematical objective.

`b16` is the default final d16 calibration bound.

The current Stage32-18X..18AB chain must finish the exact b16 real-leaf tail experiment and, if needed, refine only unresolved resource-wall descendants until the selected b16 pilot geometry is exact. Closed components must never be recomputed merely to increase the split modulus.

After that, Stage32 may run the resource-safe **full b16 exact production census and hostile audit** needed to characterize the production engine. Once audited b16 is available, the next mandatory Stage32-main item is the literature-receiver reduction audit below; the feasibility gate follows only after that audit has produced an exact residual population.

### No automatic b18 rule

Do **not** advance automatically to `b18`, `b20`, or any larger d16 calibration bound.

A larger d16 bound is permitted only if the feasibility gate itself identifies one narrowly specified missing empirical quantity that is necessary to decide reachability of the frozen `d<=176 / d<=192` target, and the new bound is the cheapest way to measure that quantity. "It is the next bound" or "more confidence would be useful" is not sufficient.

## Post-b16 literature-receiver reduction gate — highest priority

After audited d16/b16 calibration closes, and before a large 183-window production campaign or the resource feasibility gate, Stage32-main must execute `stages/stage32/archive/legacy-root/POST_B16_LITERATURE_RECEIVER_ROADMAP.md` under `stages/stage32/archive/legacy-root/post-b16-literature-receiver-contract.json`.

The four receiver families are:

- `LIT32-FSM`: Freitag--Salvati Manni box-variety low-genus bound and its exact hypotheses/refinements;
- `LIT32-GF`: García-Fritz / García-Fritz--Urzúa nodal-surface and symmetric-differential bounds, with explicit local-node hypothesis adapters;
- `LIT32-BTVA`: Bruin--Thomas--Várilly-Alvarado symmetric-differential/node-incidence special-locus constraints;
- `LIT32-TS`: Testa--Stoll low-degree classification plus K3/Picard/Aut compression machinery.

The gate is not a bibliography exercise. It must source-lock exact statements and produce a hostile-auditable theorem mask over **all 183 frozen `(genus,degree)` rows**. Every row must be marked as fully discharged/classified, partially reduced, unchanged, or applicability-unknown, with exact residual subpopulation definitions where a theorem covers only part of a row.

Critical semantic rules:

- `smooth at a surface node` must not be silently identified with `unibranch at that node`;
- a theorem applying only to a certified subpopulation cannot delete an entire row;
- a bounded low-degree classification cannot be extrapolated above its proved range;
- overlapping restrictions cannot be double-counted;
- discovery of a plausible paper grants no theorem or receiver credit until the Stage32 adapter and hostile audit pass.

Required aggregate output includes the initial row count `183`, fully discharged/classified row count, partially reduced row count, unchanged row count, unknown-applicability row count, exact residual row list, finer residual masks, and the revised residual production target.

If a credible literature theorem could remove a large part of the target but its Stage32 applicability adapter remains unresolved, Stage32-main must stop the comparable brute-force escalation and resolve that bounded adapter first.

This priority does not change the Stage32 dependency DAG: `32-03` may still run in parallel with `32-01` when safe.

## Post-b16 feasibility gate

The feasibility gate is run **after** the literature-receiver audit and against the exact residual production population, not blindly against all 183 rows if audited theorem reductions have already removed or restricted some of them.

Use the audited b10/b12/b14/b16 evidence, including measured descendant-work skew, adaptive split depth, resource-wall pattern, exact survivor growth, artifact sizes, and concurrency/storage behavior, together with the audited residual literature mask, to answer one question:

> Can the current exact production architecture be turned into a finite, auditable execution plan that reaches the residual frozen `d<=176 / d<=192` numerical census under the repository's current execution policies?

The gate must produce a compact machine-readable certificate with:

- exact target population/window definition inherited from the audited Stage32-00 / Stage29 contract after source-locked hostile-audited literature reductions;
- conservative projected heavy-job count or packet count, including rescue work;
- maximum required adaptive split depth justified from evidence, or an explicit statement that no justified bound is known;
- projected peak artifact/storage usage under the 500 MB operating ceiling;
- effective concurrent heavy jobs under the Stage ceiling of 18;
- projected wall-clock/work envelope stated separately from mathematical credit;
- assumptions and extrapolations, each identified explicitly;
- the sensitivity of the projection to tail growth and survivor growth;
- a concrete execution architecture if feasible.

The gate has exactly four allowed outcomes:

### `PASS_FEASIBLE_TO_FROZEN_CENSUS`
A conservative finite production plan exists under current policy, with no unresolved algorithmic wall hidden behind unsupported extrapolation. Proceed to the actual 32-01 residual production plan; do not return to d16 calibration by default.

### `BLOCKED_RESOURCE_NOT_PRACTICAL`
The route is mathematically finite but the conservative projection is not practically executable under current resource policy. Stop Stage32 main execution and report the estimated scale plainly to the user before any new heavy route is armed.

### `BLOCKED_ALGORITHM_OR_UNBOUNDED_TAIL`
The evidence does not justify a finite split-depth/work bound, or tail growth makes the present architecture unreliable. Stop bounded escalation. The next work must change the algorithm/compression/pruning architecture, not merely increase d16 `b`.

### `UNKNOWN_FEASIBILITY`
The available measurements are insufficient to decide. Stop and identify the single missing measurement or theorem. Do not launch a larger d16 bound unless it satisfies the narrow exception in the no-automatic-b18 rule.

For every non-PASS outcome, the next user-facing report must explain in ordinary language: what failed, approximately how large the obstruction is, why more of the same computation will not solve it, and what the smallest credible alternative is.

## Firewalls

Until the corresponding audited closure step is actually complete:

```text
POST_B16_LITERATURE_RECEIVER_AUDIT_COMPLETE=false
LITERATURE_REDUCED_WINDOW_MASK_AUDITED=false
FULL_D176_D192_NUMERICAL_ORBIT_CENSUS=false
R29_LG2_NUMERICAL_COMPONENT_COMPLETE=false
R29_LG2=NOT_DISCHARGED
R29_LG2_EFF=NOT_DISCHARGED
R29_LG2_MB=NOT_DISCHARGED
STAGE32_CLOSED=false
THEOREM_CREDIT=false
RECEIVER_CREDIT=false
PERFECT_CUBOID_EXISTENCE_CLAIM=false
PERFECT_CUBOID_NONEXISTENCE_CLAIM=false
```

## Addendum 2026-12-10 — low-genus leaf evidence as 32-02 disposal evidence (degrees ≤ 16)

Status: owner-decision addendum (2026-12-10). This addendum is an operational/semantic clarification in the same category as the PR #1418 guardrails above: it does **not** alter the audited finite target or receiver semantics of PR #1339, does **not** change any firewall flag above, and does **not** discharge `R29-LG2` or `R29-LG2-EFF`. It records a correspondence that the pre-existing documents left unwritten, which had made the audited low-degree geometry invisible to the 32-02 closing rule.

### The correspondence

The fixed-degree low-genus leaves — `management/d8-low-genus` (#1844), `management/d10-low-genus` (#1845), `management/d12-d16-low-genus` R2 (#1852), and `management/d16-all-classes` — dispose, for every class representative in their enumeration inventory at degrees `d = 8, 10, 12, 14, 16`, the integral members of that class (degree `<= 6` is the Stoll–Testa classification). Where a 32-01 survivor class is represented in a leaf inventory, the leaf's per-class disposal is 32-02 disposal evidence for that class, with the following status correspondence to the three audited statuses of ROADMAP §32-02-L:

- **h⁰_p = 0 at the leaf's prime.** By semicontinuity `h⁰_0 = 0`: the class has no member in characteristic 0. This is exactly the content of `INEFFECTIVE_PROVED`, and the computation is an exact linear-system computation of a kind §32-02-L allows as evidence.
- **Lemma K branch (h⁰ = 1, unique member supported on the known curve configuration).** The leaf exhibits the characteristic-0 member explicitly as a reducible divisor supported on known curves. Such a class is recorded as `EXPLICIT_EFFECTIVE_CARRIER`, with the exhibited divisor as the carrier and its integrality status recorded as reducible / supported on the known configuration, as §32-02-L requires for every explicit carrier. (No earlier document fixed this assignment; this addendum fixes it.)
- **Genus-bound branch.** Where a leaf disposal rests only on the conclusion that every integral member has geometric genus `>= 2` (for example a Lemma G lower bound), it does **not** by itself determine an effectivity status: it records no characteristic-0 member classification for the class. Such a disposal must not be mechanically converted into one of the three §32-02-L statuses; the class's status is assigned only when member-level evidence of one of the two kinds above, or other §32-02-L evidence, is available.

Scope: the correspondence applies to survivor classes represented in the leaf inventories (split enumeration at the stated degrees; an integral curve satisfies `e <= 6*min(n1, n2) <= 3d`, which bounds the leaf inventory). It is a statement about 32-02 effectivity disposal only; it does not touch the separate multibranch ledger `R29-LG2-MB` (32-03).

### Factual state at degrees ≤ 16

The geometric exclusion at degrees `<= 16` is established and reading-audit PASS: there is no integral curve of degree `<= 16` and geometric genus `<= 1` on S̃ except the known ones (the leaf CONTRACTs cited above). Formal discharge of the degree `<= 16` rows under the §32-02 close criterion nevertheless remains outstanding, for two reasons that are both census-side, not leaf-side:

1. The 32-01 census is incomplete, so no final survivor ledger exists yet to which per-class statuses could be attached (`FULL_D176_D192_NUMERICAL_ORBIT_CENSUS=false`). The rows cannot be formally discharged before the population they range over exists.
2. The (genus, degree) rows range over e-layers beyond the leaf inventory bound (row e up to `floor(19d/5)`, about `3.8d`; leaf inventory up to `3d`). No integral curve lies in the outer layers, but the row predicate is effectivity of classes, not existence of integral curves; whether survivor classes exist in the outer layers is unconfirmed until the census reaches them.

Accordingly `R29-LG2=NOT_DISCHARGED` and `R29_LG2_EFF=NOT_DISCHARGED` remain in force. What this addendum removes is only the false impression that the degree `<= 16` geometry is missing or unproven: it is proved and audited; the open items are the census and the outer-layer confirmation, both owned by 32-01.

### Prospective rule for degree 18

A degree-18 low-genus leaf, once complete and reading-audit PASS in the same form as the degree `<= 16` leaves, receives the same correspondence above, without a further definitional decision being required at that time.

## Addendum 2026-12-14 — degree-18 unibranch leaf placed; correspondence conditional on audit item 4

Status: owner-decision addendum (2026-12-14), same category and limits as the 2026-12-10 addendum above: it does not alter the audited finite target or receiver semantics, does not change any firewall flag, and does not discharge `R29-LG2` or `R29-LG2-EFF`.

The degree-18 fixed-degree leaf in unibranch scope, `management/d18-unibranch`, is placed in the same package form as `management/d16-all-classes`. Its disposal is complete, OPEN 0: every integral unibranch non-exceptional curve `C` on the resolved cuboid surface with `K·C = 18` has geometric genus `>= 2` (PAPER §§3–6 of the leaf). The reading audit of 2026-12-13 passed items 1, 3, 5–11; item 2 (the `h⁰ = 1` containment layer, 8,221 classes originally closed by an inference R2 had recorded as wrong-direction M1′) was resolved by an additional d16-style disposal on 2026-12-14, all 8,221 classes determined and closed with no cap-hit. Item 4 (δ-accounting premises) has one author confirmation pending: the identification of the critical scheme's fibre length with `Σλ_p` is an existing premise of the extbound device without an independent proof in the records.

Accordingly, under the prospective rule above, the status correspondence of the 2026-12-10 addendum extends to survivor classes represented in the `management/d18-unibranch` inventory **once that item-4 confirmation is recorded**; until then the leaf is disposal-complete and audit-pending on item 4, and does not yet stand at the degree `<= 16` level. Scope limits are as for the degree `<= 16` leaves: unibranch scope only (multibranch-only classes at `d = 18` were separated to 32-03 and parked, 32R-82, zero credit; the separate multibranch ledger `R29-LG2-MB` is untouched), no ledger row is discharged by this leaf, and formal row processing still awaits the completed 32-01 census.

## Addendum 2026-12-15 — audit item 4 resolved; degree-18 correspondence unconditional

Status: owner-decision addendum (2026-12-15), same category and limits as the 2026-12-10 and 2026-12-14 addenda above: it does not alter the audited finite target or receiver semantics, does not change any firewall flag, and does not discharge `R29-LG2` or `R29-LG2-EFF`.

The item-4 condition in the 2026-12-14 addendum is discharged, and not by author confirmation: an external audit (2026-12-14) showed the premise itself false — a fibre length cut by added equations (the add-back channels) can fall below `δ_p` (ordinary triple point: `δ = 3`, cut length 2), so the degree-10 three families' DL/node-exterior `δ <= 4` bound lacked its recorded basis. The finite part was recomputed on 2026-12-15 without added equations (generic node-form saturation; fin0 gate lengths 584/464/464 reproduced, new full lengths 657/508/508), and every undisposed `q` orbit has full-length μ-sum `<= 4` (G55 `<= 2`); the designed gap check proved vacuous and was repaired with 27 independent forms (rank 29/29, all gap schemes empty), forcing any missed point to be a node, which the node channel already accounts for (leaf PAPER §5.6, AUDIT-REPORT item 4, logs/DELTA4-STATE.md). The reading audit therefore stands at all items pass.

Accordingly, under the prospective rule above, the status correspondence of the 2026-12-10 addendum extends to survivor classes represented in the `management/d18-unibranch` inventory without the item-4 condition; the remaining step to the degree `<= 16` level is package placement (merge). Scope limits are unchanged: unibranch scope only (multibranch-only classes at `d = 18` separated to 32-03 and parked, 32R-82, zero credit; `R29-LG2-MB` untouched), no ledger row is discharged by this leaf, and formal row processing still awaits the completed 32-01 census.
