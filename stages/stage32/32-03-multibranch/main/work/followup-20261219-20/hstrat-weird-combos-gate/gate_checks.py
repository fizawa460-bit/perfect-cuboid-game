#!/usr/bin/env python3
"""Ledger weird-combos W1-W4 gate checks (2026-12-19).

Only small checks are computed here:
- W3: explicit finite-group counterexample for the free Sigma case,
  plus the p=11 dihedral control numbers (abstract model).
- W2: aggregation of the pre-fixed data table (quotient-remeasure S2
  + Q16/Q21/Q28 determinations). No new e_Q computation.
- W4: U=0 substitution into the M3 equation
  a0^3*(4*a0-a1^2)^2 - U*b0*(4*b0-b1^2)^2 = 0
  under the saturation Deg != 0 (Deg contains a0 and a1^2-4*a0).
W1 gate 0 is a reading check (alpha definition absent in primary
records); nothing is computed for it, by design.
"""
import itertools

# ---------- W3 counterexample: G=A5 regular, Sigma_O = right A4 ----------
def compose(p, q):  # apply q then p, perms as tuples
    return tuple(p[q[i]] for i in range(5))

def parity(p):
    inv = sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j])
    return inv % 2

A5 = [p for p in itertools.permutations(range(5)) if parity(p) == 0]
A4 = [p for p in A5 if p[4] == 4]          # stabiliser of 4, order 12
e = (0, 1, 2, 3, 4)
O = A5[:]                                   # 60 points, G = left mult.
assert len(A5) == 60 and len(A4) == 12

# Sigma_O orbits: x -> x*h, h in A4  (right translations)
blocks, seen = [], set()
for x in O:
    if x in seen:
        continue
    blk = frozenset(compose(x, h) for h in A4)
    blocks.append(blk)
    seen |= blk
assert len(blocks) == 5 and all(len(b) == 12 for b in blocks)
# Omega identified with {0..4} via block x*A4 -> x(4); G acts naturally.
assert sorted(next(iter(b))[4] for b in blocks) == [0, 1, 2, 3, 4]
assert all(len({x[4] for x in b}) == 1 for b in blocks)

# Primitivity of A5 on 5 points: no nontrivial block containing 0.
def is_block(B):
    B = set(B)
    return all(set(g[i] for i in B) == B or not (set(g[i] for i in B) & B)
               for g in A5)
nontrivial = [B for r in (2, 3, 4)
              for B in itertools.combinations(range(5), r)
              if 0 in B and is_block(B)]
assert nontrivial == [], nontrivial

# Centraliser contains all 60 right translations; Sigma image is 12.
# psi = right translation by a 3-cycle moving 4: in centraliser,
# psi(e) not in A4, while every Sigma_O element sends e into A4.
psi_e = (1, 4, 2, 3, 0)  # check: even perm, moves 4
assert psi_e in A5 and psi_e not in A4
# right translations commute with left translations (associativity):
for g in A5[::17]:
    for x in O[::13]:
        assert compose(compose(g, x), psi_e) == compose(g, compose(x, psi_e))
print("W3 counterexample: |O|=60 |Omega|=5 block size d=12")
print("  G=A5 left-regular (non-regular on Omega, primitive),")
print("  Sigma_O image order 12, centraliser contains 60 right translations,")
print("  psi(e) outside A4 => psi in centraliser but not Sigma-derived.")

# ---------- W3 control: dihedral group order 24 on 12 points ----------
# G = <r: i->i+1 mod 12, s: i->-i mod 12>; centraliser via
# c determined by c(0)=y iff Stab(0) fixes y.
def perm_from(fn):
    return tuple(fn(i) % 12 for i in range(12))
gens = [perm_from(lambda i: i + 1), perm_from(lambda i: -i)]
G = {tuple(range(12))}
frontier = list(G)
while frontier:
    g = frontier.pop()
    for h in gens:
        c = tuple(g[h[i]] for i in range(12))
        if c not in G:
            G.add(c); frontier.append(c)
assert len(G) == 24
stab0 = [g for g in G if g[0] == 0]
cent_images = [y for y in range(12) if all(g[y] == y for g in stab0)]
print(f"W3 control D12: |G|=24 |O|=12 |Stab(0)|={len(stab0)} "
      f"centraliser order={len(cent_images)} (images of 0: {cent_images})")

# ---------- W2 aggregation (pre-fixed data only) ----------
# (type, [(Q, good_upper, e_lower_or_None, note), ...])
# e_lower: known lower bound for max inertia orbit e_Q; None = unknown.
# Sources: quotient-remeasure S2 table; S3 for e values 16 (022233/48,
# record-dependent) and >=57 (121233/168); Q16=10, Q21=12, Q28=16.
W2 = [
    ("p7 003333", [(8, 0, 1, "trivial: e>=1>0")]),
    ("p7 030333", [(8, 1, None, "e unknown")]),
    ("p7 012333", [(168, 70, None, "e multiple of 7, branched 98, max unknown")]),
    ("p7 021333", [(168, 70, None, "as 012333; good判定 4因子中1つ")]),
    ("p7 031233", [(168, 70, None, "as 012333")]),
    ("p7 111333", [(336, 140, None, "e unknown")]),
    ("p7 022233", [(48, 20, None, "e=16 recorded (lose, record-dependent)"),
                   (368, 186, None, "736 block e_Q unknown")]),
    ("p7 112233", [(28, 12, 16, "Q28 e_Q=16"),
                   (756, 372, None, "good approx, e unknown")]),
    ("p7 121233", [(168, 54, 57, "e>=57"),
                   (2912, 1430, None, "e unknown")]),
    ("p5 222011", [(8, 3, None, "e unknown"),
                   (16, 6, 10, "Q16 e_Q=10")]),
    ("p5 221111", [(8, 2, None, "e unknown"),
                   (None, None, None, "32+32 blocks, Q 8-16 undetermined"),
                   (21, 9, 12, "Q21 e_Q=12")]),
]
win = undet = 0
for typ, blks in W2:
    verdict = "undetermined"
    for Q, good, e_lo, note in blks:
        if Q is not None and e_lo is not None and (e_lo > good or e_lo > Q / 2):
            verdict = f"WIN (Q={Q} good<={good} e>={e_lo}: {note})"
            break
    if verdict.startswith("WIN"):
        win += 1
    else:
        undet += 1
    print(f"W2 {typ}: {verdict}")
print(f"W2 total: types={len(W2)} win={win} (1 trivial) "
      f"undetermined={undet} all-lose=0")

# ---------- W4: U=0 substitution ----------
import sympy as sp
a0, a1, b0, b1, U = sp.symbols("a0 a1 b0 b1 U")
eq = a0**3 * (4 * a0 - a1**2)**2 - U * b0 * (4 * b0 - b1**2)**2
print("W4 U=0: eq =", sp.factor(eq.subs(U, 0)),
      "=> a0=0 or a1^2=4*a0, both excluded by saturation Deg!=0")
print("W4 U=1: eq =", sp.factor(eq.subs(U, 1)))
