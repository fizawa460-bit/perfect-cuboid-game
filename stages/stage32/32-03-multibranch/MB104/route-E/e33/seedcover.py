"""E33 (D) data check: for every slack-0 cover p (all its cone points treated as anchors, as in a solution with
j ~ 2n+4), build the pulled-back octahedral triangulation T = p^{-1}(octahedron) by lifting paths from the face
centres to the vertices and to the edge midpoints; then measure which double points lie next to a *seeded* cone point.
Seed (E19 s.14.2 / E33 Lemma H): two anchor lifts at hyperbolic distance l_min = 1.5286 (adjacent), 2.4485 (H-gap 2
around a common vertex) or 3.0571 (H-gap 4); there the matching isometry is in N(Gamma_0) = Delta(2,3,8).
Output per cover: n, #double, #double adjacent to a seeded cone (r=1.53), within gap-2 (r<=2.45), within gap-4 (r<=3.06).
usage: python3 -I seedcover.py all_n.pkl [start] [step] > out"""
import sys, pickle, numpy as np
D = pickle.load(open(sys.argv[1], 'rb'))
covs = D['all']
st = int(sys.argv[2]) if len(sys.argv) > 2 else 0; sp = int(sys.argv[3]) if len(sys.argv) > 3 else 1
BPZ = [0, None, 1, -1, 1j, -1j]
def vec(z):
    if z is None: return np.array([0, 0, 1.])
    z = complex(z); r = abs(z) ** 2; return np.array([2 * z.real, 2 * z.imag, r - 1]) / (r + 1)
def stereo(v):
    v = v / np.linalg.norm(v); return complex(v[0], v[1]) / (1 - v[2]) if v[2] < 1 - 1e-15 else np.inf
VV = [vec(z) for z in BPZ]
FACES = [(e, a, b) for e in (0, 1) for a in (2, 3) for b in (4, 5)]          # one vertex of each label
rng = np.random.default_rng(1)
def mobius_poly(c, M):
    n = len(c) - 1; x = np.array([M[0, 1], M[0, 0]]); y = np.array([M[1, 1], M[1, 0]]); out = np.zeros(1, complex)
    P = np.polynomial.polynomial
    for m in range(n + 1): out = P.polyadd(out, c[m] * P.polymul(P.polypow(x, m), P.polypow(y, n - m)))
    return out
def fiber(Pc, Qc, w):
    P = np.polynomial.polynomial
    if np.isfinite(w) and abs(w) <= 1: c = P.polysub(Pc, w * Qc)
    else: c = P.polysub(Qc, (0 if not np.isfinite(w) else 1 / w) * Pc)
    return P.polyroots(c)
def lift(Pc, Qc, Pd, Qd, u0, ws_fn, t0=0.0, t1=1.0):
    """track the whole fiber p^{-1}(w(t)), t0 -> t1, matching roots by nearest neighbour with step subdivision."""
    u = u0.copy(); t = t0; h = (t1 - t0) / 20; n = len(u)
    while t < t1 - 1e-15:
        h = min(h, t1 - t)
        r = fiber(Pc, Qc, ws_fn(t + h))
        if len(r) != n: return None
        d = np.abs(u[:, None] - r[None, :]); o = np.argmin(d, axis=1)
        sep = np.abs(u[:, None] - u[None, :]) + 1e9 * np.eye(n); ms = sep.min(axis=1)
        mv = d[np.arange(n), o]
        if len(set(o)) == n and np.all(mv < 0.25 * ms):
            u = r[o]; t += h; h *= 1.5
        else:
            h /= 2
            if h < 1e-12: return None
    return u
def arcf(a, b): return lambda t: stereo((1 - t) * a + t * b)
def analyse(cov):
    p, q, an = cov[0], cov[1], cov[2]; n = len(p) - 1
    while True:                                              # random unitary Moebius: all special points finite
        A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); Qm, _ = np.linalg.qr(A); M = Qm
        Mi = np.linalg.inv(M); pts = []
        for y in range(6):
            for k in (0, 1):
                for z in an[y][k]:
                    hv = np.array([1, 0], complex) if z is None else np.array([z, 1], complex); v = Mi @ hv
                    pts.append((v[0] / v[1] if abs(v[1]) > 1e-9 else None, y, k))
        if all(x[0] is not None and abs(x[0]) < 30 for x in pts): break
    Pc, Qc = mobius_poly(p, M), mobius_poly(q, M); P = np.polynomial.polynomial
    Pd, Qd = P.polyder(Pc), P.polyder(Qc)
    U = np.array([x[0] for x in pts]); Y = np.array([x[1] for x in pts]); Kd = np.array([x[2] for x in pts])
    edge_id = {}; faces = []
    def roots_at(w):
        if np.isfinite(w) and abs(w) <= 1: c = P.polysub(Pc, w * Qc)
        else: c = P.polysub(Qc, (0 if not np.isfinite(w) else 1 / w) * Pc)
        c = np.trim_zeros(c, 'b'); return P.polyroots(c)
    for f in FACES:
        cv = sum(VV[i] for i in f); wc = stereo(cv); u0 = roots_at(wc)
        if len(u0) != n: return None
        vs = []
        for i in f:
            ue = lift(Pc, Qc, Pd, Qd, u0, arcf(cv, VV[i]), 0, 1 - 1e-5)
            if ue is None: return None
            cand = np.where(Y == i)[0]; dist = np.abs(ue[:, None] - U[cand][None, :])
            o = np.argsort(dist, axis=1); best = cand[o[:, 0]]
            if dist.shape[1] > 1:
                r = dist[np.arange(n), o[:, 0]] / dist[np.arange(n), o[:, 1]]
                if r.max() > 0.3: return None                # ambiguous snap
            vs.append(best)
        es = []
        for (i, j) in ((f[0], f[1]), (f[0], f[2]), (f[1], f[2])):
            mv = VV[i] + VV[j]; wm = stereo(mv); um = lift(Pc, Qc, Pd, Qd, u0, arcf(cv, mv), 0, 1)
            if um is None: return None
            rm = roots_at(wm)
            d = np.abs(um[:, None] - rm[None, :]); o = np.argsort(d, axis=1)
            if len(set(o[:, 0])) != n or (d[np.arange(n), o[:, 0]] / d[np.arange(n), o[:, 1]]).max() > 0.3: return None
            es.append([((i, j), int(k)) for k in o[:, 0]])
        for s in range(n):
            faces.append(((vs[0][s], vs[1][s], vs[2][s]), (es[0][s], es[1][s], es[2][s])))
    # links: for vertex y, faces containing y; walk via edges incident to y
    nv = len(pts); inc = {v: [] for v in range(nv)}
    for fi, (vt, et) in enumerate(faces):
        for pos, v in enumerate(vt): inc[v].append(fi)
    # edge (vertex-pair-in-face, id) -> faces
    e2f = {}
    for fi, (vt, et) in enumerate(faces):
        for eid in et: e2f.setdefault(eid, []).append(fi)
    if any(len(x) != 2 for x in e2f.values()): return None
    def face_edges_at(fi, v):
        vt, et = faces[fi]; idx = vt.index(v) if list(vt).count(v) == 1 else None
        if idx is None: return None
        pairs = [(0, 1), (0, 2), (1, 2)]; out = []
        for k, (a, b) in enumerate(pairs):
            if idx in (a, b): out.append((et[k], vt[b] if idx == a else vt[a]))
        return out
    links = {}
    for v in range(nv):
        fs = inc[v]; deg_expected = 8 if Kd[v] == 1 else 4
        if len(fs) != deg_expected: return None
        f0 = fs[0]; fe = face_edges_at(f0, v)
        if fe is None: return None
        seq = []; cur = f0; e_in = fe[0][0]
        for _ in range(len(fs)):
            fe = face_edges_at(cur, v)
            if fe is None: return None
            (ea, za), (eb, zb) = fe
            e_out, z_out = (eb, zb) if ea == e_in else (ea, za)
            seq.append(z_out); nxt = [g for g in e2f[e_out] if g != cur]; cur = nxt[0]; e_in = e_out
        if cur != f0: return None
        links[v] = seq
    cone = Kd == 0
    seeded = np.zeros(nv, bool)
    for y, seq in links.items():
        L = len(seq)
        for i in range(L):
            for j in range(L):
                if i == j: continue
                gap = (j - i) % L
                if L == 4: ok = gap == 2 or gap in (1, 3)       # cone centre: X1-gap 1 adjacent, X1-gap 2 -> H-gap 2
                else: ok = gap in (1, 7, 2, 6, 4)
                if ok and cone[seq[i]] and cone[seq[j]]:
                    seeded[seq[i]] = seeded[seq[j]] = True
        if cone[y]:
            for z in seq:
                if cone[z]: seeded[y] = seeded[z] = True
    dbl = np.where(~cone)[0]
    g1 = g2 = g3 = 0
    for v in dbl:
        seq = links[v]; L = 8
        near1 = any(seeded[z] for z in seq)
        near2 = near1
        if not near2:     # seeded cone at distance 2.4485 from v: H-gap 2 around a neighbour y of v
            for y in seq:
                s2 = links[y]; Ly = len(s2)
                for i, z in enumerate(s2):
                    if z != v: continue
                    for dg in ((2, Ly - 2) if Ly == 8 else (2,)):
                        if seeded[s2[(i + dg) % Ly]] and cone[s2[(i + dg) % Ly]]: near2 = True
        near3 = near2
        if not near3:
            for y in seq:
                s2 = links[y]; Ly = len(s2)
                for i, z in enumerate(s2):
                    if z != v: continue
                    if Ly == 8 and seeded[s2[(i + 4) % 8]] and cone[s2[(i + 4) % 8]]: near3 = True
        g1 += near1; g2 += near2; g3 += near3
    return n, len(dbl), int(seeded.sum()), int(cone.sum()), g1, g2, g3
bad = 0
for idx in range(st, len(covs), sp):
    r = analyse(covs[idx])
    if r is None: bad += 1; print(idx, 'skip'); continue
    print(idx, *r)
print('# skipped', bad)
