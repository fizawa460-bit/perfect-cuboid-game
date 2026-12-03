"""E33 (C): which distances between two elliptic points of Gamma_0 can occur inside a Hecke cluster.
For an involution pair in Gamma_0 with tr(e1 e2) = t (= +-2cosh d), both can lie in Gamma_0 cap g^-1 Gamma_0 g
(g with a Cartan part at an odd prime p of Z[sqrt2], norm q) only if q = 1 mod 4 and p | (t-2)(t+2).
Lists the realised |t| (from traces.py enumeration), d, and the odd primes q = N(p) = 1 mod 4 that divide N(t^2-4).
usage: python3 -I hecke_edges.py [depth]"""
import sys, os, math, io, contextlib, itertools, runpy
here = os.path.dirname(os.path.abspath(__file__))
depth = sys.argv[1] if len(sys.argv) > 1 else '9'
sys.argv = ['traces.py', depth]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    ns = runpy.run_path(os.path.join(here, '../e13/traces.py'))
invs, mul, tr = ns['invs'], ns['mul'], ns['tr']
ts = set()
for x, y in itertools.combinations(invs, 2):
    t = tr(mul(x, y)); a, b = t.x, t.y
    if a + b * math.sqrt(2) < 0: a, b = -a, -b
    ts.add((a, b))
def norm(a, b): return a * a - 2 * b * b
def odd_factors(N):
    N = abs(N); out = []
    while N % 2 == 0: N //= 2
    p = 3
    while p * p <= N:
        while N % p == 0: out.append(p); N //= p
        p += 2
    if N > 1: out.append(N)
    return out
def prime_norms(N):
    """norms q of the primes of Z[sqrt2] over the rational odd primes dividing N (split p=+-1 mod 8 -> q=p; inert -> p^2)."""
    qs = set()
    for p in set(odd_factors(N)):
        qs.add(p if p % 8 in (1, 7) else p * p)
    return sorted(qs)
print('|tr|            2cosh d     d       N(t-2)   N(t+2)   odd prime norms q   q=1 mod 4 (Hecke edge possible)')
for a, b in sorted(ts, key=lambda ab: ab[0] + ab[1] * math.sqrt(2)):
    tv = a + b * math.sqrt(2)
    if tv <= 2 + 1e-9 or tv > 2 * math.cosh(5.0): continue
    d = math.acosh(tv / 2)
    N1, N2 = norm(a - 2, b), norm(a + 2, b)
    qs = sorted(set(prime_norms(N1)) | set(prime_norms(N2)))
    ok = [q for q in qs if q % 4 == 1]
    print('%3d+%2d*sqrt2   %9.4f   %.4f   %7d  %7d   %-18s  %s' % (a, b, tv, d, N1, N2, qs, ok if ok else 'none (seed)'))
# phi(g) for a Cartan element at one prime of norm q: (1 + chi(-1)) / (q + 1)
print('\nphi(g) = (1 + (-1|q)) / (q + 1) for the smallest prime norms q of Z[sqrt2]:')
for q, kind in [(7, 'split 7'), (9, 'inert 3'), (17, 'split 17'), (23, 'split 23'), (25, 'inert 5'), (31, 'split 31'), (41, 'split 41')]:
    chi = 1 if q % 4 == 1 else -1
    print('  q = %2d (%s): phi = %d/%d = %.4f' % (q, kind, 1 + chi, q + 1, (1 + chi) / (q + 1)))
