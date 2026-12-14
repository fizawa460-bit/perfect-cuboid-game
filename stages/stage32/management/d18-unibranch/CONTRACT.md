# Stage32 D18-UNIBRANCH — no integral unibranch curve of degree 18 and geometric genus ≤ 1

```text
CLAIM: Let S̃ be the minimal resolution of the cuboid surface S and d = K·C. Every integral unibranch
       non-exceptional curve C on S̃ with d = 18 has geometric genus >= 2. (Unibranch scope only: the
       odd-contact filter is valid only for unibranch curves. Multibranch-only classes at d = 18 were
       separated to 32-03 and parked (32R-82); zero credit.)
STATUS: disposal complete, OPEN 0 (PAPER.md §§3–6). Reading audit performed 2026-12-13
        (AUDIT-REPORT.md): items 1, 3, 5–11 pass; item 2 (h⁰ = 1 containment, 8,221 classes)
        resolved by the additional disposal of 2026-12-14 (8,221/8,221 closed); item 4
        (δ-accounting premises) one author confirmation pending (fibre length = Σλ_p).
        Until that confirmation, cite as disposal-complete, audit-pending on item 4 —
        not yet at the d <= 16 level (PR #1943).
SCOPE: A geometric fact about the d = 18 unibranch stratum. This leaf does not by itself discharge
       any ledger row: the formal row processing (the 32-01 census) is incomplete, exactly as for
       the d <= 16 leaves after PR #1943. No claim beyond the leaf predicate is made.
BUILDS ON: R2 (management/d12-d16-low-genus, #1852: T1–T7, Lemma G, §2.5), d16-all-classes
       (Lemma K, Lemma P), E03 (1) + E04 by explicit reliance (PAPER.md Appendix A.3).
NEW HERE: odd-contact filter at d = 18 (32R-83), confirmation methods for the cap-hit layers
       (PAPER.md §2), Lemma K adaptation to d = 18 (PAPER.md §3).
```

## Files
| path | content |
|---|---|
| `PAPER.md` | claim, pipeline, counts, audit points (final form 2026-12-13, updated 2026-12-14) |
| `AUDIT-REPORT.md` | reading-audit report 2026-12-13 with item-2 resolution 2026-12-14 |
| `logs/` | audit index and pre-checks, h⁰ = 1 containment design and final accounting |
| `code/h1-containment/` | generators and runners for the containment additional disposal (§3), incl. the key-29818 plane-factor job |
| `results/` | tallies and small result files (counts quoted in PAPER.md) |
| `RESULT.json` | counts and status |
| `MANIFEST-sha256.txt` | sha256 of every file of this leaf |

Generated data (all-rep shards, Singular inputs/outputs, the 43 MB result archive of the
containment run) stay local, as for the d ≤ 16 leaves.
