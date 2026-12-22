#!/usr/bin/env python3
"""Scan Newton polygons of Q21/Q28 quotient polynomials for a second prime
with a segment of length > N/2 and nonzero slope (candidate inertia orbit
> half, complement slope 0). Own code; polynomials read as text only.
f21 coefficients transcribed from hstrat-q21-determination-20261218.md.
quot28 read from ../hstrat-q28/quot28.gp as text.
"""
import re, math
from fractions import Fraction
from pathlib import Path

# f21 coefficients, constant term first (from record, descending list reversed)
desc21 = [
36947297000885009765625,
-155178647403717041015625,
269895899336242675781250,
-248405624152404785156250,
126681317445025634765625,
-32818497157531494140625,
2511366768904921875000,
397101972964640625000,
-11800995480262968750,
-4691167626714831250,
-1297953897753812500,
-174581640505856700,
-16297170122796006,
-1271679181193514,
-76432978873224,
-3625076164440,
-136002746091,
-3533051205,
-60835102,
-827578,
-6579,
27,
]
coeff21 = desc21[::-1]  # a0..a21

txt = Path(__file__).with_name('../hstrat-q28/quot28.gp').read_text() if False else \
    (Path(__file__).parent.parent / 'hstrat-q28' / 'quot28.gp').read_text()
# parse terms c*x^k and constant
coeff28 = [0]*29
s = txt.replace(' ', '').strip()
for m in re.finditer(r'([+-]?\d+)\*x(?:\^(\d+))?', s):
    coeff28[int(m.group(2) or 1)] = int(m.group(1))
m = re.search(r'([+-]\d+)$', s)
coeff28[0] = int(m.group(1))
assert coeff28[28] != 0 and all(c != 0 for c in coeff28), coeff28

def vp(n, p):
    if n == 0: return 10**9
    n = abs(n); v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

def segments(coeff, p):
    pts = [(i, vp(c, p)) for i, c in enumerate(coeff)]
    hull = []
    for pt in pts:
        while len(hull) >= 2:
            (x1,y1),(x2,y2) = hull[-2], hull[-1]
            # keep lower hull: remove middle if it lies above line
            if (y2-y1)*(pt[0]-x1) >= (pt[1]-y1)*(x2-x1):
                hull.pop()
            else:
                break
        hull.append(pt)
    return [((hull[i+1][0]-hull[i][0]),
             Fraction(hull[i+1][1]-hull[i][1], hull[i+1][0]-hull[i][0]))
            for i in range(len(hull)-1)]

def primes(n):
    sieve = [True]*(n+1); out=[]
    for i in range(2, n+1):
        if sieve[i]:
            out.append(i)
            for j in range(i*i, n+1, i): sieve[j]=False
    return out

for name, coeff, first_p, first_gcd in [('Q21', coeff21, 5, 3), ('Q28', coeff28, 7, 4)]:
    N = len(coeff)-1
    print(f"{name} N={N} gate ell={first_p}: segments (len,slope)={segments(coeff, first_p)}")
    hits = []
    interesting = []
    for p in primes(5000):
        segs = segments(coeff, p)
        for length, slope in segs:
            if slope != 0 and length > N/2:
                g = math.gcd(length, N-length)
                hits.append((p, segs, g, math.gcd(g, first_gcd)))
            if slope != 0 and length >= 4:
                interesting.append((p, length, str(slope)))
    print(f"{name} primes<=5000 segment>N/2 slope!=0: {hits}")
    print(f"{name} nonzero-slope segments length>=4 (p,len,slope): {interesting}")
    denom = [(p, length, str(slope)) for p in primes(5000)
             for length, slope in segments(coeff, p) if slope.denominator > 1]
    print(f"{name} non-integer-slope segments (p,len,slope): {denom}")
