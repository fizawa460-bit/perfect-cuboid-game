"""Tabulate u*(s) (pattern lemma) at two resolutions; the chain uses 0.995 * min(two resolutions)."""
import ustar, json
out = {}
for i in range(0, 29):
    s = 0.7643 + 0.025 * i
    a, pa = ustar.ustar(s, 300); b, pb = ustar.ustar(s, 600)
    out["%.4f" % s] = 0.995 * min(a, b)
    print("s=%.4f u*(300)=%.5f u*(600)=%.5f worst=%s" % (s, a, b, min(pb, key=pb.get)), flush=True)
json.dump(out, open("ugrid.json", "w"), indent=0)
