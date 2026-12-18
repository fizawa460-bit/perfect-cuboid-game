"""Per-vertex credits for the count over S8 = K4 u tau_k K4 (H = {id, tau_k}); reuses credits.py's rules.
Also: number of sigma in S with sigma x0 = x0 (anchor zeros), per type and label."""
import sys; sys.path.insert(0, '/home/user/work/label')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import credits as C
G, K4 = C.G, C.K4
for k in range(3):
    S8 = [A for A in G if C.s3class(A) in ('id', 't%d' % k)]
    print("H = {id, t%d}, |S| = %d" % (k, len(S8)))
    tab = {}
    for tau in G:
        for x0 in C.verts:
            lab = x0.index(next(v for v in x0 if v != 0))
            for m in (1, 2):
                cr = C.credit(tau, S8, x0, m)
                fix = sum(1 for s in S8 if C.app(C.mul(C.inv(s), tau), x0) == x0)
                tab.setdefault((C.s3class(tau), lab, m), set()).add((cr, fix))
    for key in sorted(tab):
        if key[0] in ('id', 't%d' % k):
            print("  type %-3s label l%d m=%d (credit, #sigma fixing vertex) %s" % (key + (sorted(tab[key]),)))
    # triangle budget check: average credit per triangle in a pure region of each type
