"""Tabulate g_K(s) (cluster/kite lemma) at two resolutions; chain uses 0.995*min."""
import clus, json, math
out = {}
for i in range(0, 17):
    s = 1.20 + 0.025 * i
    a, wa = clus.g(s, 150); b, wb = clus.g(s, 300)
    out["%.4f" % s] = 0.995 * min(a, b)
    F = (1 - 0.995 * min(a, b) / math.pi) * math.exp(clus.c * (s - clus.r1))
    print("s=%.4f g(150)=%.5f g(300)=%.5f worst=%s F(0.995)=%.4f" % (s, a, b, wb, F), flush=True)
json.dump(out, open("kgrid.json", "w"), indent=0)
