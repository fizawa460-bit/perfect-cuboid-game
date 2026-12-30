"""Multi-seed driver around speedup mono.py (nprime6 task, 2026-12-29).
Same tracking / exact tuple dedupe as mono.main, plus: when a loop gives nothing new and the weighted count is below
the Hurwitz number, add seeds (the explicit decomposable covers of this profile from degree6/construct.py, then
seq_seed starts) and track only the covers found since the last stall (earlier orbits are complete or are re-opened
when stuck).
usage: python3 mono6.py n t1,..,t6 decomp.pkl outdir [seed] [maxtime]"""
import sys, time, pickle, os
import numpy as np
_argv = list(sys.argv)
import mono
from mono import System, track, homB, analyse, analyse_loose
from covers import BP
import closure, monodromy as md, seed as _seed
from fractions import Fraction
from math import factorial
from hurwitz_char import C
sys.argv = _argv
import covers as _cov
_src = open(os.path.join(os.path.dirname(_cov.__file__), 'covers.py')).read()
_code = _src[_src.index('def analyse'):_src.index('def hom(z)')].replace('def analyse', 'def analyse_loose2')
_code = _code.replace("<1e-6*np.abs(df).max()*max(1,abs(z))**(n-1)", "<1e-10*np.abs(df).max()*max(1,abs(z))**(n-1)")
_code = _code.replace("<1e-6*(abs(u[0])+abs(u[1]))*(abs(v[0])+abs(v[1]))", "<1e-10*(abs(u[0])+abs(u[1]))*(abs(v[0])+abs(v[1]))")
assert _code.count('1e-10') == 2
_ns = dict(_cov.__dict__); exec(_code, _ns)
analyse_loose2 = _ns['analyse_loose2'] if os.environ.get('LOOSESEP') else (lambda *a, **k: None)

def main():
    n = int(sys.argv[1]); prof = tuple(int(x) for x in sys.argv[2].split(','))
    dec = pickle.load(open(sys.argv[3], 'rb')); outdir = sys.argv[4]
    rs = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    maxtime = float(sys.argv[6]) if len(sys.argv) > 6 else 3 * 3600
    rng = np.random.default_rng(rs)
    target = float(Fraction(C(n, prof), factorial(n)))
    fixed = np.array([0.31 + 0.17j, -0.52 + 0.44j, 0.13 - 0.61j])
    import covers; covers.rng = rng
    L = rng.normal(size=2 * (n + 1)) + 1j * rng.normal(size=2 * (n + 1))
    S = System(n, prof, fixed, L); ys = list(S.ys)
    t0 = time.time(); B0 = homB()
    sols = []; W = 0.0; REJ = []; TUP = {}; AUTS = []
    def an_of(u):
        p, q, cc = S.unpack(u[None])
        return analyse(p[0], q[0], n, prof, cc[0], ys) or analyse_loose(p[0], q[0], n, prof, cc[0], ys) or analyse_loose2(p[0], q[0], n, prof, cc[0], ys)
    FALLBACK = [0]
    def an_rough(u):
        # fallback analysis (env ROUGH=1): divide out the known double points without the remainder test; the
        # endpoint is kept only if its monodromy tuple is a valid new class (exact check below)
        p, q, cc = S.unpack(u[None]); p, q, cc = p[0], q[0], cc[0]
        s_ = np.abs(np.concatenate([p, q])).max(); p, q = p / s_, q / s_
        out = {}
        for y in range(6):
            f = (BP[y][1] * p - BP[y][0] * q)[::-1]
            cs = [cc[k] for k in range(len(ys)) if ys[k] == y]
            g = f.copy()
            for c_ in cs:
                for _ in range(2): g, r = np.polydiv(g, np.array([1, -c_]))
            g = np.trim_zeros(np.where(np.abs(g) < 1e-11 * np.abs(g).max(), 0, g), 'f')
            deg = len(g) - 1; ninf = n - 2 * len(cs) - deg
            if ninf < 0 or ninf > 1: return None
            odd = [complex(_cov.polish(f, z)) for z in (np.roots(g) if deg > 0 else [])] + [None] * ninf
            if len(odd) != n - 2 * prof[y]: return None
            out[y] = (odd, list(cs))
        return out
    def accept_batch(Us):
        nonlocal W
        Us = [u for u in Us if an_of(u) is not None or (os.environ.get('ROUGH') and an_rough(u) is not None)]
        if not Us: return []
        Us = np.array(Us); p, q, _ = S.unpack(Us)
        new = []
        try: tl = md.tuples(p, q)
        except Exception:
            tl = []
            for k in range(len(Us)):
                try: tl.append(md.tuples(p[k:k + 1], q[k:k + 1])[0])
                except Exception: tl.append(None)
        for u, t in zip(Us, tl):
            if t is None or not md.check(t, prof): REJ.append(u.copy()); continue
            cf, au = md.canon(t)
            if cf is None or cf in TUP: continue
            TUP[cf] = len(sols) + len(new); W += 1 / au; new.append(u); AUTS.append(au)
            if an_of(u) is None: FALLBACK[0] += 1; print('  accepted by fallback analysis, new class', flush=True)
        return new
    def dump():
        out = []
        for u, au in zip(sols, AUTS):
            p, q, cc = S.unpack(u[None]); a_ = an_of(u)
            out.append((np.concatenate([p[0], q[0]]), a_ if a_ is not None else an_rough(u), au))
        fn = os.path.join(outdir, f'c6_{"".join(map(str, prof))}.pkl')
        pickle.dump({'n': n, 'prof': prof, 'target': target, 'W': W, 'covers': out, 'tuples': sorted(TUP)}, open(fn + '.tmp', 'wb'))
        os.replace(fn + '.tmp', fn)
    def frame(p):
        Mt = np.array([[p[0], p[1]], [1, 1]], complex); lm = np.linalg.solve(Mt, np.array([p[2], 1]))
        return Mt * lm
    def to_u(x2, an2):
        crit = [z for y in range(6) for z in an2[y][1]]; ysl = [y for y in range(6) for z in an2[y][1]]
        if any(z is None for z in crit): return None
        crit = np.array(crit, complex); ysl = np.array(ysl)
        # try several choices of the three fixed critical points (robust variant, cf. fastmono make_to_u)
        groups = [[k for k in range(len(crit)) if ysl[k] == y] for y in range(6)]
        best = None
        for trial in range(6):
            idx = []; used = set()
            for y in S.ys:
                cand = [k for k in groups[y] if k not in used]
                k = cand[0] if trial == 0 else cand[rng.integers(len(cand))]
                used.add(k); idx.append(k)
            cs = crit[idx]
            try: T = frame(cs[:3]) @ np.linalg.inv(frame(S.fixed))
            except np.linalg.LinAlgError: continue
            p, q = x2[:n + 1], x2[n + 1:]
            P2, Q2 = _seed.moebius_poly(p, T, n), _seed.moebius_poly(q, T, n)
            xx = np.concatenate([P2, Q2]); xx = xx / (xx @ S.L)
            Ti = np.linalg.inv(T); cnew = (Ti[0, 0] * cs + Ti[0, 1]) / (Ti[1, 0] * cs + Ti[1, 1])
            u = np.concatenate([xx, cnew[3:]])
            F, J, _ = S.FJ(u[None], B0[None]); r0 = np.linalg.norm(F) / (1 + np.abs(u).max())
            ub, rb = u, r0
            if r0 > 1e-12:
                for _ in range(5):
                    try: u = u - np.linalg.solve(J[0], F[0])
                    except np.linalg.LinAlgError: break
                    F, J, _ = S.FJ(u[None], B0[None]); r = np.linalg.norm(F) / (1 + np.abs(u).max())
                    if np.isfinite(r) and r < rb: ub, rb = u, r
            if rb < 1e-9:
                return ub
        return None
    def add_images(Us):
        cand = []
        for u in Us:
            an = an_of(u)
            if an is None and os.environ.get('ROUGH'): an = an_rough(u)
            if an is None: continue
            p, q, cc = S.unpack(u[None])
            for x2, an2 in closure.images(np.concatenate([p[0], q[0]]), an, n, prof):
                u2 = to_u(x2, an2)
                if u2 is not None: cand.append(u2)
        new = accept_batch(cand); sols.extend(new); return len(new)
    def add_seed_list(us):
        nw = accept_batch(us); sols.extend(nw); k = len(nw)
        while nw:
            m0 = len(sols); add_images(nw); nw = sols[m0:]; k += len(nw)
        return k
    # decomposable seeds of this profile
    decs = []
    for r in dec:
        if r[1] != prof: continue
        x, c = r[2], r[3]
        an0 = analyse(x[:n + 1], x[n + 1:], n, prof, c, ys) or analyse_loose(x[:n + 1], x[n + 1:], n, prof, c, ys)
        if an0 is None: continue
        u = to_u(x, an0)
        if u is not None: decs.append(u)
    print(f'target {target}; decomposable seeds {len(decs)}', flush=True)
    def seq():
        raw = _seed.seq_seed(n, prof, fixed, L, rng, starts=20, verbose=False)
        out = []
        for u_, assign, cc_ in raw:
            xg = u_[:2 * n + 2]
            an0 = analyse(xg[:n + 1], xg[n + 1:], n, prof, cc_, list(assign)) or analyse_loose(xg[:n + 1], xg[n + 1:], n, prof, cc_, list(assign))
            if an0 is None: continue
            u = to_u(xg, an0)
            if u is not None: out.append(u)
        return out
    k = add_seed_list(decs); print(f'after decomposables: covers {len(sols)} weighted {W:.4f}', flush=True)
    tries = 0
    while not sols and tries < 20:
        k = add_seed_list(seq()); tries += 1
    print(f'seeded: covers {len(sols)} weighted {W:.4f} t={time.time()-t0:.1f}s', flush=True)
    active = 0; stalls = 0; SCALE = 2.0; loop = 0
    while W < target - 1e-9 and time.time() - t0 < maxtime:
        loop += 1
        def rnd():
            Wr = B0.copy(); fin = [0, 2, 3, 4, 5]
            Wr[fin, 0] = B0[fin, 0] + SCALE * (rng.normal(size=5) + 1j * rng.normal(size=5)); return Wr
        B1, B2 = rnd(), rnd()
        U0 = np.array(sols[active:]); U = U0.copy(); okall = np.ones(len(U), bool)
        for Wa, Wb in ((B0, B1), (B1, B2), (B2, B0)):
            U, ok, st = track(S, U, Wa, Wb); okall &= ok
        if (~okall).any():
            Uf = U0[~okall]; okf = np.ones(len(Uf), bool)
            for Wa, Wb in ((B0, B1), (B1, B2), (B2, B0)):
                Uf, ok, st = track(S, Uf, Wa, Wb, h0=0.002, hmin=1e-12, dmax=1e-2); okf &= ok
            U[~okall] = Uf; idx = np.nonzero(~okall)[0]; okall[idx[okf]] = True
        nw = accept_batch(list(U[okall])); sols.extend(nw); new = len(nw) + add_images(nw)
        print(f'  REJ so far {len(REJ)}, fallback {FALLBACK[0]}', flush=True)
        print(f'loop {loop}: tracked {len(U)} (failed {(~okall).sum()}), new {new}, covers {len(sols)} weighted {W:.4f}/{target} t={time.time()-t0:.1f}s', flush=True)
        dump()
        if new == 0 and W < target - 1e-9:
            stalls += 1
            m0 = len(sols); k = 0
            for _ in range(3):
                k += add_seed_list(seq())
                if k: break
            print(f'  stall {stalls}: seq seeds added {k} covers', flush=True)
            if k: active = m0; stalls = 0
            elif stalls >= 3 and active > 0: active = 0; print('  re-opened all covers', flush=True)
    dump()
    print(f'done: covers {len(sols)} weighted {W} target {target} rejected {len(REJ)} time {time.time()-t0:.1f}s', flush=True)

if __name__ == '__main__': main()
