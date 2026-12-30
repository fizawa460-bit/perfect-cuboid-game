import numpy as np, pickle, sys, os
sys.path.insert(0, '/tmp/g2'); import wlstar
def c2(z): z = complex(z); return f"{z.real:.17g}+({z.imag:.17g})*I"
def export(fn, out, pair=(0, 1)):
    d = pickle.load(open(fn, 'rb')); n = d['n']; recs = []
    for ci, (x, an, au) in enumerate(d['covers']):
        crit = []; ys = []
        for y in range(6):
            for c in an[y][1]: crit.append(c); ys.append(y)
        others = [y for y in range(6) if y not in pair]
        oddl = [(y, z) for y in others for z in an[y][0]]
        ydb = pair[0] if an[pair[0]][1] else pair[1]
        kd = [k for k in range(len(crit)) if ys[k] == ydb][0]
        W = np.array([(z - wlstar.R1) / (z - wlstar.R2) for _, z in oddl])
        dm, m0 = wlstar.base(W)
        L = lambda v: "{" + ",".join(c2(t) for t in v) + "}"
        recs.append("{%d,{%s},{%s},%s,%s,%s,%d,%s,%d}" % (n, ",".join(map(str, ys)),
            ",".join("{%d,%s}" % (y, c2(z)) for y, z in oddl), L(x[:n+1]), L(x[n+1:]), L(crit), kd+1, c2(m0), int(au)))
    open(out, 'w').write("{\n" + ",\n".join(recs) + "\n}\n")
    return len(recs)
if __name__ == '__main__':
    for fn in sys.argv[2:]:
        b = os.path.basename(fn)[:-4]
        print(b, export(fn, os.path.join(sys.argv[1], b + '.wl')))
