#!/usr/bin/env python3
"""Gate for block-vs-inertia theorem.

Theorem: G transitive on Omega (|Omega|=N), I<=G has an orbit E, |E|=e>N/2,
I fixes Omega\\E pointwise. Then any nontrivial block size b divides
gcd(e, N-e). Sharp: for every b|gcd(e,N-e), 1<b<N, a synthetic model exists
(sigma = e-cycle on E + fixed complement, preserving a b-block partition;
G = full wreath preserving the partition, transitive).

Checks:
1. Arithmetic for known blocks (records): Q16/Q21/Q28, 030333, 003333.
2. Sharpness construction for the arithmetically allowed b in each case.
3. Brute force N=8: all set partitions preserved by sigma of type e+1^(N-e)
   for e=5,6,7,8; nontrivial uniform block sizes must divide gcd(e,N-e),
   and each allowed b actually occurs.
"""
from math import gcd
from itertools import combinations

# 1. known blocks: (name, N, e, actual status from records)
known = [
    ("Q16 (p=5,0211 quotient)", 16, 10, "primitive (Jordan r=11)"),
    ("Q21 (p=5,1111 quotient)", 21, 12, "primitive (Jordan r=13)"),
    ("Q28 (p=7,112233 quotient)", 28, 16, "primitive (Jordan r=23)"),
    ("030333 (p=7)", 8, 7, "primitive ([7,1] argument)"),
    ("003333 (p=7)", 8, 8, "IMPRIMITIVE, +-pairs b=2"),
]
print("== known blocks ==")
for name, N, e, status in known:
    g = gcd(e, N - e)
    allowed = [b for b in range(2, N) if N % b == 0 and g % b == 0]
    print(f"{name}: N={N} e={e} good={N-e} gcd={g} "
          f"b allowed by inertia alone={allowed}  actual: {status}")
    assert e > N / 2

# 2. sharpness construction
def sigma_and_partition(N, e, b):
    """E={0..e-1} split into blocks of size b; complement blocks size b.
    sigma cycles E-blocks and shifts within; fixes complement pointwise."""
    assert e % b == 0 and (N - e) % b == 0
    t = e // b
    blocks = [frozenset(range(j * b, (j + 1) * b)) for j in range(t)]
    blocks += [frozenset(range(e + j * b, e + (j + 1) * b))
               for j in range((N - e) // b)]
    sig = list(range(N))
    for j in range(t):
        for s in range(b):
            x = j * b + s
            sig[x] = (j + 1) * b + s if j < t - 1 else (s + 1) % b
    return sig, blocks

def cycle_type(sig):
    seen, types = set(), []
    for i in range(len(sig)):
        if i not in seen:
            j, ln = i, 0
            while j not in seen:
                seen.add(j); j = sig[j]; ln += 1
            types.append(ln)
    return sorted(types, reverse=True)

print("\n== sharpness synthetic models (imprimitive, same inertia data) ==")
for N, e, b in [(16, 10, 2), (21, 12, 3), (28, 16, 2), (28, 16, 4), (8, 8, 2)]:
    sig, blocks = sigma_and_partition(N, e, b)
    ct = cycle_type(sig)
    assert ct == [e] + [1] * (N - e), (N, e, b, ct)
    img = {frozenset(sig[x] for x in B) for B in blocks}
    assert img == set(blocks)  # sigma preserves partition
    print(f"N={N} e={e} b={b}: sigma type {ct}, partition preserved, "
          f"{len(blocks)} blocks -> inertia data do NOT force primitivity")

# 3. brute force N=8
def set_partitions(s):
    s = list(s)
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for part in set_partitions(rest):
        for i in range(len(part)):
            yield part[:i] + [part[i] | {first}] + part[i + 1:]
        yield [{first}] + part

print("\n== brute force N=8, sigma=e-cycle+fixed, preserved partitions ==")
for e in [5, 6, 7, 8]:
    sig = [(i + 1) % e if i < e else i for i in range(8)]
    found = set()
    for part in set_partitions(range(8)):
        sizes = {len(B) for B in part}
        if len(sizes) != 1:
            continue
        b = sizes.pop()
        if b == 1 or b == 8:
            continue
        img = {frozenset(sig[x] for x in B) for B in part}
        if img == {frozenset(B) for B in part}:
            found.add(b)
    g = gcd(e, 8 - e)
    allowed = {b for b in range(2, 8) if 8 % b == 0 and g % b == 0}
    print(f"e={e} good={8-e} gcd={g}: preserved nontrivial block sizes "
          f"{sorted(found)} == allowed {sorted(allowed)}")
    assert found == allowed
print("\nALL GATES PASS")
