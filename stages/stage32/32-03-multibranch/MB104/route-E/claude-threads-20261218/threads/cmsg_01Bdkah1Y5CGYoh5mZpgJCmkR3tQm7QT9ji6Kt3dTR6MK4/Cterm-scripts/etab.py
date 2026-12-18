"""[sub-Cterm] e(t) = own(t) + 4 h(t) - pi at two resolutions; conservative value = min(res) * 0.995 (as in uk/S)."""
import math, json, kite_geo as G
ts = [1.80 + 0.01 * i for i in range(31)]
out = {}
for n in (200, 400):
    H = G.h_table(ts, 3, n, n); O = G.own_table(ts, n, n)
    out[n] = [(t, o, h, o + 4 * h - math.pi) for t, o, h in zip(ts, O, H)]
cons = []
for i, t in enumerate(ts):
    e = min(out[200][i][3], out[400][i][3]) * 0.995
    cons.append((t, e))
    print("t=%.2f  e200=%.6f e400=%.6f  h400=%.6f  e_cons=%.6f  e^{ct}/e=%.4f" % (t, out[200][i][3], out[400][i][3], out[400][i][2], e, math.exp(G.c * t) / e))
json.dump(cons, open('etab.json', 'w'))
