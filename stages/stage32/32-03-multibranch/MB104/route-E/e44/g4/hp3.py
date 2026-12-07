"""50-digit check of g'=3 candidate pairs (generic nw=8)."""
import sys, pickle, numpy as np, itertools, mpmath as mp, multiprocessing as mpc
sys.path.insert(0,'/tmp/g4m'); sys.path.insert(0,'/tmp/g2m')
import hp
from ckload import U
from scipy.optimize import linear_sum_assignment as lsa
mp.mp.dps = 50
LABs = [0,0,1,1,2,2]; DEBUG = False; SWm = {0:0,1:2,2:1}
def index(files, n):
    src = []
    for f in files:
        d = U(open(f,'rb')).load() if 'ckpt' in f else pickle.load(open(f,'rb'))
        sols = d['sols'].array() if hasattr(d['sols'],'array') else np.asarray(d['sols'])
        src += [(f, i) for i in range(len(sols))]
    return src
_D = {}
def data(f):
    if f not in _D:
        d = U(open(f,'rb')).load() if 'ckpt' in f else pickle.load(open(f,'rb'))
        sols = d['sols'].array() if hasattr(d['sols'],'array') else np.asarray(d['sols'])
        _D[f] = (sols, np.asarray(d['fixed']), np.asarray(d['L']), list(np.asarray(d['ys'])))
    return _D[f]
def polish_one(arg):
    f, i, n = arg; sols, fixed, L, ys = data(f); u = sols[i]
    p, q, c = u[:n+1], u[n+1:2*n+2], np.concatenate([fixed, u[2*n+2:]])
    P, Q, cc, res = hp.polish(p, q, c, ys, fixed, L, n, it=12)
    sp = hp.special(P, Q, cc, ys, n)
    return (f, i), (sp, res, cc)
def chord(a, b): return abs(a-b)/mp.sqrt((1+abs(a)**2)*(1+abs(b)**2))
def mob3(z, w):
    z1,z2,z3 = z; w1,w2,w3 = w
    def f(t):
        if t == z3: return w3
        x = (t-z1)*(z2-z3)/((t-z3)*(z2-z1))
        return (x*w3*(w2-w1) - w1*(w2-w3))/(x*(w2-w1) - (w2-w3))
    return f
def check(s1, s2, sw, jc0, c1=None, c2=None):
    W1 = [x for b in (2,3,4,5) for x in s1[b]]; L1 = [LABs[b] for b in (2,3,4,5) for x in s1[b]]
    W2 = [x for b in (2,3,4,5) for x in s2[b]]; L2 = [LABs[b] for b in (2,3,4,5) for x in s2[b]]
    if sw: L2 = [SWm[l] for l in L2]
    E1 = s1[0]+s1[1]; E2 = s2[0]+s2[1]; nw = len(W1)
    if len(W2) != nw: return 9.0
    best = 9.0; trivial = []
    for tri in itertools.permutations(range(nw), 3):
        if any(L1[tri[k]] != L2[k] for k in range(3)): continue
        f = mob3(W2[:3], [W1[t] for t in tri])
        img = [f(z) for z in W2]
        D = np.array([[float(chord(img[k], W1[m])) if L1[m] == L2[k] else 9 for m in range(nw)] for k in range(nw)])
        r, c = lsa(D)
        if D[r, c].max() > 1e-2: continue
        rw = max(chord(img[k], W1[c[k]]) for k in range(nw))
        Ei = [f(z) for z in E2]
        DE = np.array([[float(chord(x, y)) for y in E1] for x in Ei]); rr2, cc2 = lsa(DE)
        v = sorted(chord(Ei[a], E1[b]) for a, b in zip(rr2, cc2))
        if len(v) < jc0: continue
        val = float(max(rw, v[jc0-1]))
        if val > 1e-30: best = min(best, val); continue
        Ci = [f(z) for z in c2]
        crit = max(min(chord(x, y) for y in c1) for x in Ci)
        if crit < 1e-30: trivial.append(val); continue
        if DEBUG: print('nontriv', tri, val, float(crit))
        best = min(best, val)
    return best
if __name__ == '__main__':
    nA, nB, jc0, cand = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rest = sys.argv[5:]; k = rest.index('--'); fa, fb = rest[:k], rest[k+1:]
    srcA = index(fa, nA); srcB = srcA if fa == fb else index(fb, nB)
    C = pickle.load(open(cand, 'rb'))       # list of (a, b, sw)
    need = sorted(set([srcA[a] + (nA,) for a, b, sw in C] + [srcB[b] + (nB,) for a, b, sw in C]))
    print('covers to polish', len(need), flush=True)
    import os
    hf = cand.replace('.pkl', '_polished2.pkl')
    if os.path.exists(hf): HP = pickle.load(open(hf, 'rb'))
    else:
        with mpc.get_context('fork').Pool(3) as pool:
            HP = dict(pool.map(polish_one, need, chunksize=4))
        pickle.dump(HP, open(hf, 'wb'))
    print('polish residual max %.1e' % max(v[1] for v in HP.values()), flush=True)
    out = []
    for a, b, sw in C:
        s1, r1, c1 = HP[srcA[a]]; s2, r2, c2 = HP[srcB[b]]
        try: v = check(s1, s2, sw, jc0, c1, c2)
        except ZeroDivisionError: v = -1.0
        out.append((v, a, b, sw, r1, r2))
    out.sort()
    print('pairs', len(out), 'smallest 50-digit residuals', ['%.1e' % x[0] for x in out[:12]], flush=True)
    pickle.dump(out, open(cand.replace('.pkl', '_hp.pkl'), 'wb'))
