#!/usr/bin/env python3
"""Identify the p=11 12-leg control type and count its full base symmetries.

Identification (see record-20261222.md for sources):
  recovered home-PC RESULTS.md sec.8.3/11/17: the 12-leg layer is
  k=(k_1,k_-1,k_i,k_-i)=(0,0,5,5), minpoly file minpoly_11_0055_a0.json.
  In prof digits on B=[0,inf,1,-1,i,-i] (octahedral record convention)
  this is [5,5,0,0,5,5] = 550055: prof=m=5 at 0,inf (E48 form
  [m,m,k_1,k_-1,k_i,k_-i], cf. RESULTS.md line for (1,1,4,4) = 551144),
  prof=k_zeta at zeta=1,-1,i,-i.  Branch set {0,inf,i,-i} (RESULTS sec.17.1).

Counting is the same exact enumeration as
hstrat-octahedral-units-20261222/check_octahedral_stabilizers.py:
  (1) psi(B)=B (octahedral, order 24),
  (2) broader: psi permutes the branch set {digit>0} preserving digits
      (zero-digit points may go to generic points) -- the full
      type-preserving group of K=Q(i)-rational Moebius maps.
Compared with Stab in V4=<neg,iota> and D4=<rho:w->iw, iota:w->1/w>.

Also: abstract centraliser check for the recorded Galois action
(dihedral group of order 24 on 12 points) and a consistency check of
the recovered minpoly JSON (degree 12, even coeffs, constant 1,
leading coefficient -11^99, as in RESULTS.md sec.11.2).
"""
import json
from collections import deque
from itertools import permutations
from pathlib import Path

import sympy as sp

I = sp.I
B = [sp.Integer(0), sp.oo, sp.Integer(1), sp.Integer(-1), I, -I]
NAMES = ['0', 'inf', '1', '-1', 'i', '-i']


def mobius_from_images(src, dst):
    def hom(p):
        return (sp.Integer(1), sp.Integer(0)) if p is sp.oo else (p, sp.Integer(1))
    rows = []
    for s, t in zip(src, dst):
        sx, sy = hom(s)
        tx, ty = hom(t)
        rows.append((sx, sy, tx, ty))
    M = []
    for k, (sx, sy, tx, ty) in enumerate(rows):
        r1 = [sx, sy, 0, 0] + [0] * 3
        r1[4 + k] = -tx
        r2 = [0, 0, sx, sy] + [0] * 3
        r2[4 + k] = -ty
        M += [r1, r2]
    ns = sp.Matrix(M).nullspace()
    assert len(ns) == 1
    a, b, c, d = [sp.simplify(v) for v in ns[0][:4]]
    assert sp.simplify(a * d - b * c) != 0
    return (a, b, c, d)


def apply(m, p):
    a, b, c, d = m
    if p is sp.oo:
        return sp.oo if c == 0 else sp.simplify(a / c)
    den = c * p + d
    return sp.oo if sp.simplify(den) == 0 else sp.simplify((a * p + b) / den)


def norm_key(m):
    m = [sp.simplify(v) for v in m]
    for v in m:
        if v != 0:
            return tuple(sp.simplify(u / v) for u in m)
    raise AssertionError


def index_of(q):
    if q is sp.oo:
        return 1
    return next((r for r in range(6)
                 if B[r] is not sp.oo and sp.simplify(q - B[r]) == 0), None)


def perm_of(m):
    out = []
    for p in B:
        j = index_of(apply(m, p))
        if j is None:
            return None
        out.append(j)
    return tuple(out)


# octahedral group psi(B)=B
octa = {}
for dst in permutations(range(6), 3):
    m = mobius_from_images([B[0], B[2], B[4]], [B[j] for j in dst])
    pm = perm_of(m)
    if pm is not None:
        octa[norm_key(m)] = (m, pm)
assert len(octa) == 24
octa_perms = {pm for _, pm in octa.values()}
octa_keys = set(octa)

RHO = (0, 1, 4, 5, 3, 2)
IOTA = (1, 0, 2, 3, 5, 4)
NEG = (0, 1, 3, 2, 5, 4)
ID = tuple(range(6))


def comp(a, b):
    return tuple(a[b[i]] for i in range(6))


def pgroup(gens):
    seen = {ID}
    q = deque([ID])
    while q:
        g = q.popleft()
        for h in gens:
            for x in (comp(h, g), comp(g, h)):
                if x not in seen:
                    seen.add(x)
                    q.append(x)
    return seen


D4 = pgroup([RHO, IOTA])
V4 = pgroup([NEG, IOTA])
assert len(D4) == 8 and len(V4) == 4 and D4 <= octa_perms


def full_stabiliser(t):
    d = list(map(int, t))
    branch = [j for j in range(6) if d[j] > 0]
    found = {}
    for dst in permutations(branch):
        if any(d[dst[k]] != d[branch[k]] for k in range(len(branch))):
            continue
        m = mobius_from_images([B[branch[0]], B[branch[1]], B[branch[2]]],
                               [B[dst[0]], B[dst[1]], B[dst[2]]])
        if all(index_of(apply(m, B[j])) == dst[k]
               for k, j in enumerate(branch)):
            found[norm_key(m)] = m
    return found


def stab_perm(t, grp):
    d = list(map(int, t))
    return [g for g in grp if all(d[g[i]] == d[i] for i in range(6))]


TYPES = {
    '550055': 'p=11 (0,0,5,5) actual prof on [0,inf,1,-1,i,-i]',
    '005555': 'same pairs pair-sorted (label trap; NOT actual coordinates)',
    '550505': 'p=11 (0,5,0,5), the other 12-leg layer (gate)',
    '003333': 'p=7 gate (octahedral record: V4=4 D4=8 octa=8 full=8)',
    '121233': 'p=7 gate (octahedral record: V4=1 D4=1 octa=2 full=2)',
}
print('type    |Stab_V4| |Stab_D4| |Stab_octa| |Stab_full|  note')
results = {}
for t, note in TYPES.items():
    sv = len(stab_perm(t, V4))
    sd = len(stab_perm(t, D4))
    so = len(stab_perm(t, octa_perms))
    full = full_stabiliser(t)
    results[t] = (sv, sd, so, full)
    print(f'{t}  {sv:8d} {sd:8d} {so:10d} {len(full):10d}  {note}')

assert results['003333'][:3] == (4, 8, 8) and len(results['003333'][3]) == 8
assert results['121233'][:3] == (1, 1, 2) and len(results['121233'][3]) == 2
# The recorded Sigma_type order 4 matches V4=D4=4 for 550055
# (octahedral/full stabiliser is 8: 4 extra maps outside D4),
# and would NOT match the pair-sorted label 005555 (D4=8).
assert results['550055'][:3] == (4, 4, 8)
assert len(results['550055'][3]) == 8
assert results['005555'][:3] == (4, 8, 8) and len(results['005555'][3]) == 8

print('\n--- 550055 full stabiliser (order 8 = octahedral); V4/D4 part has order 4')
for key, m in sorted(results['550055'][3].items(), key=lambda kv: str(kv[0])):
    imgs = []
    for p in B:
        q = apply(m, p)
        j = index_of(q)
        imgs.append(NAMES[j] if j is not None else str(q))
    pm = perm_of(m)
    print(f'  matrix={m}  images of B = {imgs}  '
          f'in V4: {pm in V4 if pm else False}  '
          f'in D4: {pm in D4 if pm else False}  '
          f'psi(B)=B: {key in octa_keys}')

# Abstract centraliser: dihedral group of order 24 acting on 12 points
# (rotations r: x->x+1 mod 12, reflection s: x->-x mod 12).
def dcomp(a, b):
    return tuple(a[b[i]] for i in range(12))

rot = tuple((i + 1) % 12 for i in range(12))
ref = tuple((-i) % 12 for i in range(12))
G = {tuple(range(12))}
q = deque(G)
while q:
    g = q.popleft()
    for h in (rot, ref):
        for x in (dcomp(h, g), dcomp(g, h)):
            if x not in G:
                G.add(x)
                q.append(x)
assert len(G) == 24
# transitive, point stabiliser order 2
assert len({g[0] for g in G}) == 12
assert sum(1 for g in G if g[0] == 0) == 2
cent = [c for c in
        (tuple((i + k) % 12 for i in range(12)) for k in range(12))]
cent += [tuple((k - i) % 12 for i in range(12)) for k in range(12)]
# search all of Sym(12) is too big; centraliser of a transitive group is
# semiregular and determined by the image of 0 among maps commuting with
# rot: c(i)=c(0)+i, then commutation with ref forces 2*c(0)=0 mod 12.
centraliser = []
for k in range(12):
    c = tuple((i + k) % 12 for i in range(12))
    if all(dcomp(c, g) == dcomp(g, c) for g in G):
        centraliser.append(c)
print(f'\ndihedral24 on 12 points: |G|={len(G)}, transitive, '
      f'point stabiliser order 2, centraliser order {len(centraliser)} '
      f'(shifts by {[c[0] for c in centraliser]})')
assert len(centraliser) == 2

# Recovered minpoly JSON consistency (identification tie-in only;
# irreducibility / Galois group remain record-dependent, RESULTS sec.8.3).
here = Path(__file__).resolve()
json_path = (here.parents[2] / 'hidden_files' /
             'home-pc-recovery-20261218' / 'data' /
             'minpoly_11_0055_a0.json')
data = json.loads(json_path.read_text())
coeffs = [int(c) for c in data['coeffs']]  # ascending, c0 first
print(f"\nminpoly json: what={data['what']!r} ell={data['ell']}")
print(f'  coeffs ascending, degree {len(coeffs) - 1}, '
      f'odd coeffs all zero: {all(coeffs[k] == 0 for k in range(1, 12, 2))}, '
      f'constant {coeffs[0]}, leading == -11^99: {coeffs[-1] == -11**99}')
assert len(coeffs) == 13 and coeffs[0] == 1 and coeffs[-1] == -11**99
assert all(coeffs[k] == 0 for k in range(1, 12, 2))
print('OK')
