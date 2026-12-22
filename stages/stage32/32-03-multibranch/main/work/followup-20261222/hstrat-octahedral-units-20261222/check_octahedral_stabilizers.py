#!/usr/bin/env python3
"""Full base-symmetry stabilisers of the W3 types, beyond the D4 reading.

B = [0, inf, 1, -1, i, -i]; type digits are the prof at these points.
A base symmetry is a Moebius map psi over K=Q(i) such that psi o f has the
same prof type for (every) cover f of the type.  Two scopes are enumerated
exactly (Gaussian-rational arithmetic):

(1) psi(B) = B (octahedral group).  Enumerated by all choices of images of
    (0,1,i) in B (6*5*4=120 candidates), keeping those preserving B.
(2) Broader: psi maps the branch set {y in B : digit>0} onto itself
    preserving digits (zero-digit points may go to generic points).
    Enumerated by all digit-preserving permutations of the branch set,
    constructing psi from three point-images and testing the rest.
    This is the full type-preserving group: prof_{psi o f}(y) =
    prof_f(psi^{-1}(y)), and prof_f is the digit on B, 0 off B
    (branch locus exactly the digit>0 points).

Compare with Stab in D4 = <rho: w->i w, iota: w->1/w> (the reading fixed
in hstrat-sigma-table-audit-20261222) and in V4 = <neg, iota>.
"""
from collections import deque
from itertools import permutations
import sympy as sp

I = sp.I
B = [sp.Integer(0), sp.oo, sp.Integer(1), sp.Integer(-1), I, -I]
NAMES = ['0', 'inf', '1', '-1', 'i', '-i']

def mobius_from_images(src, dst):
    """Matrix (a,b,c,d) over Q(i) sending src[k] -> dst[k], k=0,1,2."""
    # Solve via cross-ratio-free linear algebra on homogeneous coords.
    def hom(p):
        return (sp.Integer(1), sp.Integer(0)) if p is sp.oo else (p, sp.Integer(1))
    rows = []
    for s, t in zip(src, dst):
        sx, sy = hom(s); tx, ty = hom(t)
        # (a sx + b sy) * ty - (c sx + d sy) * tx = 0  ... one eq; need the
        # proportionality: use two eqs with an auxiliary scale per point.
        rows.append((sx, sy, tx, ty))
    # unknowns a,b,c,d,lam0,lam1,lam2; a sx+b sy = lam tx, c sx+d sy = lam ty
    M = []
    for k, (sx, sy, tx, ty) in enumerate(rows):
        r1 = [sx, sy, 0, 0] + [0]*3; r1[4+k] = -tx
        r2 = [0, 0, sx, sy] + [0]*3; r2[4+k] = -ty
        M += [r1, r2]
    ns = sp.Matrix(M).nullspace()
    assert len(ns) == 1, (src, dst, len(ns))
    a, b, c, d = [sp.simplify(v) for v in ns[0][:4]]
    assert sp.simplify(a*d - b*c) != 0
    return (a, b, c, d)

def apply(m, p):
    a, b, c, d = m
    if p is sp.oo:
        return sp.oo if c == 0 else sp.simplify(a/c)
    den = c*p + d
    return sp.oo if sp.simplify(den) == 0 else sp.simplify((a*p+b)/den)

def norm_key(m):
    # projective normalisation: first nonzero entry -> 1
    m = [sp.simplify(v) for v in m]
    for v in m:
        if v != 0:
            return tuple(sp.simplify(u/v) for u in m)
    raise AssertionError

def perm_of(m):
    out = []
    for p in B:
        q = apply(m, p)
        out.append(next(j for j, r in enumerate(B) if sp.simplify(q-r) == 0)
                   if q is not sp.oo else 1)
    return tuple(out)

# ---- scope (1): full octahedral group psi(B)=B ----
octa = {}
for dst in permutations(range(6), 3):
    m = mobius_from_images([B[0], B[2], B[4]], [B[j] for j in dst])
    try:
        pm = perm_of(m)
    except StopIteration:
        continue
    octa[norm_key(m)] = (m, pm)
print(f'octahedral group |G| = {len(octa)}')
assert len(octa) == 24

# D4 and V4 as permutation groups (audit conventions)
RHO = (0, 1, 4, 5, 3, 2); IOTA = (1, 0, 2, 3, 5, 4); NEG = (0, 1, 3, 2, 5, 4)
ID = tuple(range(6))
def comp(a, b): return tuple(a[b[i]] for i in range(6))
def pgroup(gens):
    seen = {ID}; q = deque([ID])
    while q:
        g = q.popleft()
        for h in gens:
            for x in (comp(h, g), comp(g, h)):
                if x not in seen:
                    seen.add(x); q.append(x)
    return seen
D4 = pgroup([RHO, IOTA]); V4 = pgroup([NEG, IOTA])
octa_perms = {pm for _, pm in octa.values()}
assert len(D4) == 8 and D4 <= octa_perms
SIGMA = next(m for m, pm in octa.values() if pm == (2, 3, 0, 1, 5, 4))
print('sigma (0 1)(inf -1)(i -i) matrix:', SIGMA, ' i.e. x -> (1-x)/(1+x) up to scale')

TYPES = ['003333', '030333', '012333', '021333', '031233', '111333',
         '022233', '112233', '121233', '222011', '221111']

def stab_perm(t, grp):
    d = list(map(int, t))
    return [g for g in grp if all(d[g[i]] == d[i] for i in range(6))]

# ---- scope (2): full type-preserving group (branch set only) ----
def full_stabiliser(t):
    d = list(map(int, t))
    branch = [j for j in range(6) if d[j] > 0]
    found = {}
    for dst in permutations(branch):
        if any(d[dst[k]] != d[branch[k]] for k in range(len(branch))):
            continue
        m = mobius_from_images([B[branch[0]], B[branch[1]], B[branch[2]]],
                               [B[dst[0]], B[dst[1]], B[dst[2]]])
        ok = True
        for k, j in enumerate(branch):
            q = apply(m, B[j])
            if q is sp.oo:
                qi = 1
            else:
                qi = next((r for r in range(6)
                           if B[r] is not sp.oo and sp.simplify(q-B[r]) == 0), None)
            if qi != dst[k]:
                ok = False; break
        if ok:
            found[norm_key(m)] = m
    return found

print()
print('type   |Stab_V4| |Stab_D4| |Stab_octa| |Stab_full|  extra beyond D4?')
results = {}
for t in TYPES:
    sv = len(stab_perm(t, V4)); sd = len(stab_perm(t, D4))
    so = len(stab_perm(t, octa_perms))
    full = full_stabiliser(t)
    results[t] = (sv, sd, so, full)
    print(f'{t}   {sv:8d} {sd:8d} {so:10d} {len(full):10d}  '
          f'{"YES" if len(full) > sd else "no"}')

print()
for t in ['030333', '003333', '221111', '121233']:
    sv, sd, so, full = results[t]
    print(f'--- {t}: V4={sv} D4={sd} octa={so} full={len(full)}')
    for m in full.values():
        imgs = []
        for j, p in enumerate(B):
            q = apply(m, p)
            qi = 1 if q is sp.oo else next(
                (r for r in range(6) if B[r] is not sp.oo
                 and sp.simplify(q-B[r]) == 0), None)
            imgs.append(NAMES[qi] if qi is not None else str(q))
        in_d4 = None
        try:
            in_d4 = perm_of(m) in D4
        except StopIteration:
            in_d4 = False
        print(f'    matrix={m}  images of B = {imgs}  in D4: {in_d4}')
print('OK')
