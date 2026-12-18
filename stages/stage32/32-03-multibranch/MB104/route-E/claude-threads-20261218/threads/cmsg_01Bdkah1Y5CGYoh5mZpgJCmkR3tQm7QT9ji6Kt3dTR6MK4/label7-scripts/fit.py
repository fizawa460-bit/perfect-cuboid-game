"""Fit the residual of mix.py: r <= chi_coef * (#mismatched good components) + kappa * (#bad vertices adjacent to them)."""
import json
D = json.load(open('mix_data.json'))
for h, rows in D.items():
    rows = [x for x in rows if x[1] > 0]
    if not rows: print(h, 'no mismatched data'); continue
    out = []
    for cc in (0.0, 0.5, 1.0):
        k = max((r - cc * nc) / max(ba, 1) for r, nc, ba, nb, n in rows)
        out.append("chi %.1f -> kappa %.3f" % (cc, k))
    mx = max(r - nc for r, nc, ba, nb, n in rows)
    print("%-11s n=%5d  %s   max(r - #comp) = %.2f" % (h, len(rows), " | ".join(out), mx))
print("--- with a constant c0: r <= c0 + cc*#comp + kappa*#badadj")
for h, rows in D.items():
    rows = [x for x in rows if x[1] > 0]
    if not rows: continue
    out = []
    for c0, cc in ((2, 0.0), (2, 0.5), (2, 1.0), (1, 1.0)):
        k = max((r - c0 - cc * nc) / max(ba, 1) for r, nc, ba, nb, n in rows)
        out.append("c0 %d chi %.1f -> kappa %.3f" % (c0, cc, k))
    print("%-11s %s" % (h, " | ".join(out)))
