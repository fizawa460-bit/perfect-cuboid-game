import math, json, clusters, geo
pi = math.pi; c = 1 / math.sqrt(1 + (pi / geo.L) ** 2); r1 = math.asinh(c)
out = {}
for i in range(0, 41):
    s = 0.90 + 0.0125 * i
    a = clusters.g(s, 1 << 14); b = clusters.g(s, 1 << 16)
    va = min(v[0] for v in a.values()); vb = min(v[0] for v in b.values())
    w = min(b, key=lambda k: b[k][0]); v = 0.995 * min(va, vb)
    second = sorted((v2[0], k) for k, v2 in b.items())[1]
    out["%.4f" % s] = v
    print("s=%.4f g=%.5f/%.5f worst=%s%s next=%s %.4f  F(0.995)=%.4f F(raw)=%.4f" % (s, va, vb, w, b[w][1], second[1], second[0],
          (1 - v / pi) * math.exp(c * (s - r1)), (1 - vb / pi) * math.exp(c * (s - r1))), flush=True)
json.dump(out, open("gK_full.json", "w"), indent=0)
