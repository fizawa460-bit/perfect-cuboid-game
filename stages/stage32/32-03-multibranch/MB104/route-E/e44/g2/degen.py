import sys, glob, numpy as np, itertools, pickle
sys.path.insert(0, '/tmp/g2m'); from match_g2 import *
def chord(a, b): return abs(a - b) / np.sqrt((1 + abs(a) ** 2) * (1 + abs(b) ** 2))
for w, n in [('/tmp/g2/w9', 9), ('/tmp/g2/w10', 10)]:
    for f in sorted(glob.glob(f'{w}/full_{n}_*.pkl')):
        base = load(f, n); bad = []
        for i, c in enumerate(base):
            W, L, E = prep([c])[0]
            allp = list(W) + [e for e in E if e is not None] + list(c[2])
            m = min(chord(x, y) for x, y in itertools.combinations(allp, 2))
            if m < 1e-3: bad.append((i, m))
        print(f.split('/')[-1], len(base), 'near-degenerate (min chordal gap<1e-3 among W, E, crit):', len(bad), sorted(set(int(np.log10(m)) for _, m in bad)))
        pickle.dump(bad, open(f'/tmp/g2m/degen_{n}_{f.split("_")[-1][:6]}.pkl', 'wb'))
