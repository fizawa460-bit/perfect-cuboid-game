#!/usr/bin/env python3
"""Lemma B evaluation + b-candidate arithmetic for the two big blocks.

Lemma B (wild record §1): if every nontrivial wild orbit has size > b
and b does not divide |Fix(W)|, block size b is impossible
(transitivity assumed).
"""
import math

def divisors(n):
    return [d for d in range(2, n) if n % d == 0]

def lemmaB(b_candidates, fix, min_nontrivial_wild):
    """fix: exact |Fix(W)|; min_nontrivial_wild: smallest nontrivial
    wild orbit size, or None if W trivial (then fix=N, no info)."""
    out = {}
    for b in b_candidates:
        if min_nontrivial_wild is None:
            out[b] = 'no info (W trivial)'
        elif min_nontrivial_wild <= b:
            out[b] = f'not eliminated (wild orbit {min_nontrivial_wild} <= b)'
        elif fix % b != 0:
            out[b] = f'ELIMINATED (orbits > {b}, {b} does not divide Fix={fix})'
        else:
            out[b] = f'not eliminated ({b} divides Fix={fix})'
    return out

if __name__ == '__main__':
    # First ramified prime l=7, conditional on the half-over + rest-fixed
    # form with e = N - good (good = recorded upper bound; e unmeasured
    # for both blocks, see record §2). b | gcd(e, N-e) = gcd(good, N).
    for label, N, good in [('112233 Omega756', 756, 372),
                           ('121233 Omega1456 (quotient)', 1456, 715),
                           ('121233 Omega2912 (pre-quotient)', 2912, 1430)]:
        g = math.gcd(good, N)
        cand = [d for d in divisors(N) if g % d == 0]
        print(f'{label}: N={N} good={good} e~{N-good} '
              f'gcd(good,N)={g} b candidates={cand}')
    # What a second prime must show (Lemma B thresholds):
    print()
    print('112233 b in {2,3,4,6,12}: l=5 needs min wild orbit >=25 '
          '(5-power >12) and Fix not divisible by each b; '
          'l=3 needs >=27 for b=12 (>=9 kills b<=6 if Fix ok); '
          'l=2 needs >=16 for b=12.')
    print('121233 b=13: l=5 needs min wild orbit >=25 and 13∤Fix; '
          'l=3 needs >=27 and 13∤Fix; l=2 needs >=16 and 13∤Fix.')
    # Sanity: known wild2 outcomes through the same evaluator
    print()
    print('gate Q21 b=3, l=2 Fix=1 minwild=4:', lemmaB([3], 1, 4))
    print('gate Q28 b=2,4, l=3 Fix=19 minwild=9:', lemmaB([2, 4], 19, 9))
    print('gate 012333 b=2,7,14, l=5 Fix=93 minwild=25:',
          lemmaB([2, 7, 14], 93, 25))
    print('gate 121233-168 b=2,3,6, l=5 Fix=138 minwild=5:',
          lemmaB([2, 3, 6], 138, 5))
