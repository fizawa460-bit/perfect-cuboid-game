"""sub-label3 §3: the four single-coset counts F2 - psi F1 (psi in {id, t0, t1, t2}) separately.
Credits per vertex (same rules as label-scripts/credits.py) for the coset function c, by component type and label.
(i) only the matching type gets the '1' (exact match at the vertex); (ii) C'' credits = sum of the 4 rows;
(iii) loss of a bad vertex when it is charged by the id function and by n of the three tau functions (max over labels),
     and the loss of a bad matched anchor (credits 2 kept in F2-F1 and in F2 - t_l F1)."""
import sys, os, io, contextlib, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'label-scripts'))
with contextlib.redirect_stdout(io.StringIO()):
    import credits as C
G = C.G
cos = {'K4': [A for A in G if C.s3class(A) == 'id']}
for k in range(3): cos['t%d' % k] = [A for A in G if C.s3class(A) == 't%d' % k]
types = ['id', 't0', 't1', 't2', 'c']
def tab(S):
    out = {}
    for tau in G:
        for x0 in C.verts:
            lab = x0.index(next(v for v in x0 if v != 0))
            for m in (1, 2):
                out.setdefault((C.s3class(tau), lab, m), set()).add(C.credit(tau, S, x0, m))
    return {k: (min(v) if len(v) == 1 else v) for k, v in out.items()}
T = {c: tab(S) for c, S in cos.items()}
for c in T:
    print("function %-3s:" % c, "  ".join("%s:%s" % (t, ",".join("l%d m%d=%s" % (l, m, T[c][(t, l, m)]) for l in range(3) for m in (1, 2)))
                                         for t in types))
print("\nsum of the four rows (should be C'' table: id 1+5m, t_j own 1+17m/3, other 1+14m/3, c 16m/3):")
for t in types[:4]:
    print("  %-3s" % t, " ".join("l%d m%d=%s" % (l, m, sum(T[c][(t, l, m)] for c in T)) for l in range(3) for m in (1, 2)))
print("\nloss of a bad vertex charged by K4 and by n tau-functions (max over labels and choice of the n):")
for n in range(4):
    row = []
    for m in (1, 2):
        worst = 0; worst_anchor = 0
        for ks in itertools.combinations(range(3), n):
            for l in range(3):
                # full credit a good id-type vertex would have had (the excess+baseline it loses), C''-style: credit of type id
                full = T['K4'][('id', l, m)] + sum(T['t%d' % k][('id', l, m)] for k in ks)
                worst = max(worst, full)
                if m == 1:   # matched anchor of label l: keeps 2 in K4 and 2 in t_l (if charged)
                    keep = 2 + (2 if l in ks else 0)
                    worst_anchor = max(worst_anchor, full - keep)
        row.append((m, worst, worst_anchor))
    s = row[1][1]; c = row[0][1]; an = row[0][2]
    print("  n=%d: smooth %s, cone %s, matched anchor %s  ->  a <= %d + %s M  (wa=%s, wn=%s)" % (n, s, c, an, 2*(n+1)-1, Fr(s, 2), Fr(c, s), Fr(an, s)))
