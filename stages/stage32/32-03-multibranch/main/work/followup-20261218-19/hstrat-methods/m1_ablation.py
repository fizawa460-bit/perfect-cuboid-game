#!/usr/bin/env python3
"""M1: constraint ablation / synthetic countermodel search.

Question: do the known numerical inputs on the quotient sets Q16/Q21/Q28
(N, good count g, inertia orbit size e_Q, 1'(b)='a bad leg exists in the
whole quotient set') logically force transitivity (A)?
And how many Frobenius factor-degree patterns (mod l) are needed to force
it per case (subset-sum compatibility; that sub-tool itself is X147/X148,
already tried -- here it is only one constraint family in the ablation)?

Pre-registered gate:
- If a nontrivial partition satisfies all non-Frobenius inputs, those inputs
  do not force (A): any principle must add an input that mixes the
  good/branched dichotomy. Method then only localises the missing input.
- If Frobenius patterns force with a uniform small pattern in l (same l
  set / same shape for Q21 and Q28), that is a candidate principle shape.
  If the forcing l's are case-specific, it is p-by-p only [H].
"""
import itertools
import sympy as sp

x = sp.symbols('x')

# Q21 quotient polynomial f21 (hstrat-q21-determination-20261218.md)
f21_coeffs = [36947297000885009765625, -155178647403717041015625,
              269895899336242675781250, -248405624152404785156250,
              126681317445025634765625, -32818497157531494140625,
              2511366768904921875000, 397101972964640625000,
              -11800995480262968750, -4691167626714831250,
              -1297953897753812500, -174581640505856700,
              -16297170122796006, -1271679181193514, -76432978873224,
              -3625076164440, -136002746091, -3533051205, -60835102,
              -827578, -6579, 27]
f21 = sum(c * x**(21 - i) for i, c in enumerate(f21_coeffs))

# Q28 quotient polynomial (hstrat-q28/quot28.gp, text read only)
quot28_text = open('../hstrat-q28/quot28.gp').read().strip()
f28 = sp.sympify(quot28_text.replace('^', '**'))

blocks = [
    # name, N, good g, branched = N-g, e_Q
    ('Q16', 16, 6, 10),
    ('Q21', 21, 9, 12),
    ('Q28', 28, 12, 16),
]

print('=== A. size-only constraints (no Frobenius) ===')
for name, N, g, e in blocks:
    branched = N - g
    # inertia orbit O, |O|=e; in all three determined cases e == branched,
    # i.e. O = set of branched points (records: Q16/Q21/Q28 determinations).
    assert e == branched
    # Candidate countermodel partition: {branched points} | {good points}
    part = [e, g]
    checks = {
        'inertia orbit contained in one part': True,   # O = first part
        'e > N/2 (H04 shape)': e > N / 2,
        'e > g (A02 shape)': e > g,
        "1'(b): a bad leg exists in whole quotient": branched > 0,
        'nontrivial partition (not transitive)': 0 < e < N,
    }
    print(name, 'N=%d g=%d e=%d' % (N, g, e), 'countermodel partition', part, checks)
    # All part sizes s (1<=s<N) compatible with inertia containment alone:
    compat = [s for s in range(1, N) if s >= e or N - s >= e]
    print('   part sizes compatible with inertia containment alone:', compat)

print()
print('=== B. Frobenius factor-degree patterns (subset-sum compatibility) ===')


def factor_degrees_mod(poly, ell):
    p = sp.Poly(poly, x, modulus=ell)
    # squarefree check: gcd with derivative
    d = sp.gcd(p, p.diff())
    if d.degree() > 0:
        return None
    fac = sp.factor_list(poly, modulus=ell)[1]
    degs = []
    for f, m in fac:
        degs += [sp.Poly(f, x).degree()] * m
    return sorted(degs, reverse=True)


def subset_sums(degs):
    s = {0}
    for d in degs:
        s |= {v + d for v in list(s)}
    return s


def primes_upto(n):
    sieve = [True] * (n + 1)
    out = []
    for i in range(2, n + 1):
        if sieve[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return out


for name, poly, N in [('Q21', f21, 21), ('Q28', f28, 28)]:
    print(name, 'degree', sp.Poly(poly, x).degree())
    patterns = {}
    for ell in primes_upto(60):
        degs = factor_degrees_mod(poly, ell)
        if degs is None or sum(degs) != N:
            continue
        patterns[ell] = degs
    # greedy: add primes in increasing order, track common subset sums
    common = set(range(N + 1))
    used = []
    for ell in sorted(patterns):
        new = common & subset_sums(patterns[ell])
        if new < common:
            used.append((ell, patterns[ell], sorted(new)))
            common = new
        if common == {0, N}:
            break
    print('  greedy forcing sequence (ell, factor degrees, common subset sums):')
    for ell, degs, cs in used:
        print('   ell=%d degs=%s common=%s' % (ell, degs, cs))
    # minimal number of primes (search subsets of small primes, size<=3)
    ells = [e for e in sorted(patterns) if e <= 43]
    found = None
    for r in range(1, 4):
        for combo in itertools.combinations(ells, r):
            cs = set(range(N + 1))
            for ell in combo:
                cs &= subset_sums(patterns[ell])
            if cs == {0, N}:
                found = combo
                break
        if found:
            break
    print('  minimal forcing prime set (ell<=43, size<=3):', found,
          [(ell, patterns[ell]) for ell in found] if found else None)
    # single-prime patterns with a cycle > N/2 (Jordan-shape input)
    big = [(ell, patterns[ell]) for ell in sorted(patterns)
           if patterns[ell] and patterns[ell][0] > N / 2]
    print('  primes <=60 with a factor degree > N/2:', big[:10], 'count', len(big))
