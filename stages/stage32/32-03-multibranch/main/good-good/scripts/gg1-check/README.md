# GG-1 check (legs of degree n = 6, 8, 9, 10; M12 type (4,4,4,4,6))

Scripts here, not in the repo. The repo clone is only read: `hurw_ind.py` (Ncon) is used to cross-check the counts.
`/mnt/project-files` is mounted noexec, so binaries are compiled to /tmp/gg1.

## Reproduce
    bash run_all.sh 6; bash run_all.sh 8; bash run_all.sh 9; bash run_all.sh 10   # n=10 takes ~12 min on 4 cores
    for n in 6 8 9 10; do python3 analyze.py $n > logs/analyze_$n.log; done
    python3 totals.py          # totals + check: sum 1/|Aut| == Ncon/n! for every type
    python3 m12.py             # M12 12-pt: all cycle types, legs of type (4,4,4,4,6)
    python3 m11_m24.py         # transitive M11 on 12 pts (exhaustive), M24 involution types (random sampling)
    python3 pgl.py             # involution types of PSL/PGL(2,q), q=5,7,11
    python3 struct.py          # involution types of the small primitive groups that were found

## Method
- legs.c: g1 is fixed. g2 runs over C(g1)-orbit representatives. The rest is filled in by meet-in-the-middle.
  Each tuple adds |C(Mon)|/|C(g1)∩C(g2)| to the class count, which gives the exact class count.
  Each tuple also adds 1/|C(g1)∩C(g2)|; that sum must equal Ncon/n!.
- ⊇A_n: a word in the generators has a power that is a single p-cycle, with p prime and n/2<p≤n-3.
  Then the group is transitive with a p-cycle, so it is primitive, and Jordan gives ⊇A_n.
- Otherwise the program looks for blocks exactly. Imprimitive legs are counted by block size.
  Primitive legs are dumped to logs/prim_*.txt, and analyze.py gives their exact order (ss.py, deterministic Schreier–Sims).
- One type is counted per sorted multiset of k, with one fixed assignment to the 6 points.
