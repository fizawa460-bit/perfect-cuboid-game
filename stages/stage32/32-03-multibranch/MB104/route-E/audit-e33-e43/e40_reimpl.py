"""Audit 2026-12-05: independent re-implementation of the E40 base-deformation test (double precision, numpy).
Written without using e40/deform.py or pair_jac.py.  For a sample of near pairs it deforms the base
b(d) = [0, inf, 1, -1+d1, i+d2, -i+d3] along fixed directions d, follows both covers (Newton on P,Q and the double
points, min-norm least squares; roots of P - b_k Q followed by nearest matching), and reports f = size of the largest
set of matched cone points that a single Mobius map still matches (>= 3 always).
usage: python3 -I e40_reimpl.py ALL.pkl JAC.pkl NEAR.pkl N SEED [f4]"""
import sys, pickle, random, itertools
import numpy as np
ALL, JAC, NEAR, N, SEED = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
A = pickle.load(open(ALL, 'rb')); jac = [r for r in pickle.load(open(JAC, 'rb')) if 'err' not in r]
near = pickle.load(open(NEAR, 'rb'))
if isinstance(near, dict): near = near['bir']
MU = np.array([[0.53 + 0.21j, 1.0], [-0.17 + 0.62j, 0.9 - 0.3j]])   # my own source Mobius (z = MU(t))

def pmul(a, b): return np.convolve(a, b)
def transplant(c, n):
    (al, be), (ga, de) = MU
    out = np.zeros(n + 1, complex)
    for m in range(n + 1):
        poly = np.array([1 + 0j])
        for _ in range(m): poly = pmul(poly, [be, al])
        for _ in range(n - m): poly = pmul(poly, [de, ga])
        out += c[m] * poly
    return out
def tpt(z): (al, be), (ga, de) = MU; return (de * z - be) / (-ga * z + al)
def pv(c, z): return np.polyval(c[::-1], z)
def dpv(c, z): return np.polyval((c[1:] * np.arange(1, len(c)))[::-1], z)
def bases(d): return [0, None, 1, -1 + d[0], 1j + d[1], -1j + d[2]]

class Cov:
    def __init__(self, entry):
        p, q, an, _ = entry; n = len(p) - 1; self.n = n
        self.P, self.Q = transplant(np.array(p, complex), n), transplant(np.array(q, complex), n)
        hp = an.get('hp', {})
        self.dbl = [(y, tpt(complex(v))) for y in range(6) for v in an[y][1]]
        self.cone = []
        for y in range(6):
            zs = hp.get(y) if hp.get(y) is not None and len(hp.get(y)) == len(an[y][0]) else an[y][0]
            zs = [complex(*z) if isinstance(z, tuple) else complex(z) for z in zs]
            self.cone += [(y, tpt(complex(z))) for z in zs]
        self.polish(bases([0, 0, 0]))
        self.cone = self.fix_cone(bases([0, 0, 0]), self.P, self.Q, self.cone)
    def pack(self): return np.concatenate([self.P, self.Q, [v for _, v in self.dbl]])
    def eqs(self, x, b):
        n = self.n; P, Q, V = x[:n + 1], x[n + 1:2 * n + 2], x[2 * n + 2:]
        out = []
        for (k, _), v in zip(self.dbl, V):
            if b[k] is None: out += [pv(Q, v), dpv(Q, v)]
            else: out += [pv(P, v) - b[k] * pv(Q, v), dpv(P, v) - b[k] * dpv(Q, v)]
        return np.array(out)
    def jac(self, x, b):
        n = self.n; P, Q, V = x[:n + 1], x[n + 1:2 * n + 2], x[2 * n + 2:]
        J = np.zeros((2 * len(V), len(x)), complex)
        for i, ((k, _), v) in enumerate(zip(self.dbl, V)):
            pw = v ** np.arange(n + 1)
            dpw = np.arange(n + 1) * np.where(np.arange(n + 1) > 0, v ** np.maximum(np.arange(n + 1) - 1, 0), 0)
            d2 = np.arange(n + 1) * np.maximum(np.arange(n + 1) - 1, 0) * np.where(np.arange(n + 1) > 1, v ** np.maximum(np.arange(n + 1) - 2, 0), 0)
            bb = 0 if b[k] is None else b[k]
            if b[k] is None:
                J[2 * i, n + 1:2 * n + 2] = pw; J[2 * i + 1, n + 1:2 * n + 2] = dpw
                J[2 * i, 2 * n + 2 + i] = dpv(Q, v); J[2 * i + 1, 2 * n + 2 + i] = np.dot(d2, Q)
            else:
                J[2 * i, :n + 1] = pw; J[2 * i, n + 1:2 * n + 2] = -bb * pw
                J[2 * i + 1, :n + 1] = dpw; J[2 * i + 1, n + 1:2 * n + 2] = -bb * dpw
                J[2 * i, 2 * n + 2 + i] = dpv(P, v) - bb * dpv(Q, v)
                J[2 * i + 1, 2 * n + 2 + i] = np.dot(d2, P) - bb * np.dot(d2, Q)
        return J
    def polish(self, b):
        x = self.pack()
        for _ in range(30):
            r = self.eqs(x, b)
            if np.linalg.norm(r) < 1e-13: break
            x = x - np.linalg.lstsq(self.jac(x, b), r, rcond=None)[0]
        self.set(x)
    def set(self, x):
        n = self.n; self.P, self.Q = x[:n + 1], x[n + 1:2 * n + 2]
        self.dbl = [(k, v) for (k, _), v in zip(self.dbl, x[2 * n + 2:])]
    def fix_cone(self, b, P, Q, guess):
        out = []
        for k, z in guess:
            poly = P - (0 if b[k] is None else b[k]) * Q if b[k] is not None else Q
            roots = np.roots(poly[::-1]); out.append((k, roots[np.argmin(abs(roots - z))]))
        return out
    def follow(self, d, steps=12):
        c = Cov.__new__(Cov); c.n = self.n; c.dbl = list(self.dbl); c.P, c.Q = self.P.copy(), self.Q.copy(); cone = list(self.cone)
        for s in range(1, steps + 1):
            b = bases([s / steps * t for t in d]); x = c.pack()
            for _ in range(30):
                r = c.eqs(x, b)
                if np.linalg.norm(r) < 1e-12: break
                x = x - np.linalg.lstsq(c.jac(x, b), r, rcond=None)[0]
            c.set(x); cone = c.fix_cone(b, c.P, c.Q, cone)
        return [z for _, z in cone], np.linalg.norm(c.eqs(c.pack(), b))

def mob3(x, y):
    def f(a, b, c): return lambda z: ((z - a) * (c - b)) / ((z - b) * (c - a))
    F = f(*x); y0, y1, y2 = y; kk = (y2 - y1) / (y2 - y0)
    return lambda z: (F(z) * y1 - kk * y0) / (F(z) - kk)
def fbest(X, Y, tol=1e-6):
    best = 3
    for t in itertools.combinations(range(len(X)), 3):
        try: M = mob3([X[i] for i in t], [Y[i] for i in t])
        except ZeroDivisionError: continue
        s = 3 + sum(abs(M(X[i]) - Y[i]) < tol * (1 + abs(Y[i])) for i in range(len(X)) if i not in t)
        best = max(best, s)
    return best

DIRS = [[0.043 + 0.021j, -0.031 + 0.017j, 0.025 - 0.038j], [-0.027 + 0.035j, 0.019 + 0.044j, -0.041 - 0.012j]]
rows = [r for r in jac if r['mind'] >= 1e-2 and not r['same_cover'] and r['r0'] < 1e-20]
if len(sys.argv) > 6 and sys.argv[6] == 'f4':
    rows = [r for r in rows if min(r['fam'][0][0], r['fam'][1][0]) >= 4]
random.Random(SEED).shuffle(rows)
cache = {}
agree = tot = 0
for r in rows[:N]:
    fi, qi, M, om, j, h, ii, jj = near[r['e']]
    lab = [0, 0, 1, 1, 2, 2]
    try:
        c1 = cache.setdefault((0, fi), Cov(A['reps'][fi])); c2 = cache.setdefault((1, qi), Cov(A['all'][qi]))
        k1 = [c1.cone[i][0] for i in ii]; k2 = [c2.cone[i][0] for i in jj]
        same = [lab[a] == lab[b] for a, b in zip(k1, k2)]
        order = [k for k in range(len(ii)) if same[k]] + [k for k in range(len(ii)) if not same[k]]
        I = [ii[k] for k in order]; J = [jj[k] for k in order]
        fs = []
        for d in DIRS:
            X, e1 = c1.follow(d); Y, e2 = c2.follow(d)
            fs.append(fbest([X[i] for i in I], [Y[i] for i in J]))
        mine = min(fs); theirs = min(r['fam'][0][0], r['fam'][1][0])
        tot += 1; agree += (mine == theirs)
        print('e=%d j=%d h=%d  mine f=%d (resid %.1e)  E40 f=%d %s' % (r['e'], j, h, mine, max(e1, e2), theirs, '' if mine == theirs else '<<< DIFF'), flush=True)
    except Exception as ex:
        print('e=%d err %r' % (r['e'], ex), flush=True)
print('agree', agree, 'of', tot)
