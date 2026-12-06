import sys, glob, pickle, numpy as np, itertools, mpmath as mp
sys.path.insert(0, '/tmp/g2m'); from match_g2 import *; from trivial import *; import hp
def allcovs(w, n):
    out = []; src = []
    for f in sorted(glob.glob(f'{w}/full_{n}_*.pkl')):
        d = pickle.load(open(f, 'rb')); base = load(f, n)
        for g in D4:
            out += [image(c, g) for c in base]; src += [(f, i, g, d['fixed'], d['L']) for i in range(len(base))]
    return out, src
c10, src = allcovs('/tmp/g2/w10', 10)
nt = pickle.load(open('/tmp/g2m/res3_1010.pkl', 'rb'))['nt']
pairs = sorted(set((a, b) for _, a, b in nt))
cache = {}
def hpspecial(idx):
    f, i, g, fixed, L = src[idx]
    key = (f, i)
    if key not in cache:
        d = pickle.load(open(f, 'rb')); u = np.asarray(d['sols'])[i]; n = 10
        p, q, c = u[:n + 1], u[n + 1:2 * n + 2], np.concatenate([fixed, u[2 * n + 2:]])
        P, Q, cc, res = hp.polish(p, q, c, list(d['ys']), fixed, L, n)
        cache[key] = (P, Q, cc, list(d['ys']), res)
    P, Q, cc, ys, res = cache[key]
    # apply the D4 image g on the target: same source points, branch indices permuted
    sp = hp.special(P, Q, cc, ys, 10)
    k, inv = g; w = mp.mpc(1j) ** k
    vals = [0, None, 1, -1, 1j, -1j]
    def im(x):
        if inv: x = None if x == 0 else (0 if x is None else 1 / x)
        return None if x is None else x * complex(w)
    def ix(v):
        for t, s in enumerate(vals):
            if (v is None and s is None) or (v is not None and s is not None and abs(v - s) < 1e-9): return t
    perm = [ix(im(v)) for v in vals]
    out = {perm[b]: sp[b] for b in range(6)}
    return out, res
def chord(a, b): return abs(a - b) / mp.sqrt((1 + abs(a) ** 2) * (1 + abs(b) ** 2))
LABs = [0, 0, 1, 1, 2, 2]
worst = []
for a, b in pairs:
    s1, r1 = hpspecial(a); s2, r2 = hpspecial(b)
    W1 = [x for bb in (2, 3, 4, 5) for x in s1[bb]]; L1 = [LABs[bb] for bb in (2, 3, 4, 5) for x in s1[bb]]
    W2 = [x for bb in (2, 3, 4, 5) for x in s2[bb]]; L2 = [LABs[bb] for bb in (2, 3, 4, 5) for x in s2[bb]]
    E1 = s1[0] + s1[1]; E2 = s2[0] + s2[1]
    best = 1
    for tri in itertools.permutations(range(6), 3):
        if any(L1[tri[k]] != L2[k] for k in range(3)): continue
        z1, z2, z3 = W2[:3]; w1, w2, w3 = [W1[t] for t in tri]
        def to01(z, a1, a2, a3): return (z - a1) * (a2 - a3) / ((z - a3) * (a2 - a1))
        # M = to01(W1 triple)^-1 o to01(W2 triple); test via cross-ratio images
        img = []
        for z in W2 + E2:
            if z == z3: img.append(w3); continue
            x = to01(z, z1, z2, z3)
            # invert x = to01(y, w1, w2, w3): y = (x*w3*(w2-w1) - w1*(w2-w3)) / (x*(w2-w1) - (w2-w3))
            img.append((x * w3 * (w2 - w1) - w1 * (w2 - w3)) / (x * (w2 - w1) - (w2 - w3)))
        rw = max(min(chord(img[k], W1[m]) for m in range(6) if L1[m] == L2[k]) for k in range(6))
        rE = sorted(min(chord(x, y) for y in E1) for x in img[6:])
        best = min(best, max(rw, rE[15]))
    worst.append((float(best), a, b, r1, r2))
worst.sort()
print('pairs', len(pairs), 'smallest residual at 50 digits:', ['%.1e' % w[0] for w in worst[:10]], 'polish residuals max %.1e' % max(max(w[3], w[4]) for w in worst))
pickle.dump(worst, open('/tmp/g2m/hp_1010.pkl', 'wb'))
