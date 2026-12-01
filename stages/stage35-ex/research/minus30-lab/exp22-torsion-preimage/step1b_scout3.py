from cypari2 import Pari
from math import gcd
import sympy as sp
import json
p = Pari(); p("allocatemem(1<<31)")
def legendre(a, l):
    return int(sp.legendre_symbol(a % l, l))
rows = []
for u in range(2, 121):
    for v in range(1, u):
        if gcd(u, v) != 1: continue
        a2 = -u**4 + 6*u*u*v*v - v**4
        a4 = -4*u*u*v*v*(u*u-v*v)**2
        E = p(f"ellinit([0,{a2},0,{a4},0])")
        r = p(f"ellrank({E})")
        lo, hi = int(r[0]), int(r[1])
        w = int(p(f"ellrootno({E})"))
        A, C, Bp = u*u-v*v, u*u+v*v, u*v
        def feats(n):
            fac = sp.factorint(abs(n))
            primes = [l for l in fac.keys() if l != 2]
            return dict(
                prod_m1 = sp.prod([legendre(-1, l) for l in primes]) if primes else 1,
                prod_2  = sp.prod([legendre(2, l) for l in primes]) if primes else 1,
                nprimes = len(primes),
                has2 = 2 in fac,
                has_l3mod4_odd = any(l % 4 == 3 and fac[l] % 2 == 1 for l in primes),
            )
        rows.append(dict(u=u, v=v, lo=lo, hi=hi, w=w,
                         A=feats(A), C=feats(C), Bp=feats(Bp),
                         Amod8=A % 8, Cmod8=C % 8, umod16=u % 16, vmod16=v % 16))
json.dump(rows, open('/tmp/step1b_scout3.json', 'w'))
cert0 = [r for r in rows if r['hi'] == 0]
certpos = [r for r in rows if r['lo'] >= 1]
unc = [r for r in rows if r['lo'] == 0 and r['hi'] > 0]
print(f"total {len(rows)}  cert0 {len(cert0)}  rank>=1 {len(certpos)}  uncertain {len(unc)}")
print("cert0 with w=-1:", sum(1 for r in cert0 if r['w'] == -1), " rank>=1 with w=+1:", sum(1 for r in certpos if r['w'] == 1))
# candidate separators: test single features on cert0 vs certpos
def test(name, fn):
    s0 = set(fn(r) for r in cert0); s1 = set(fn(r) for r in certpos)
    if s0.isdisjoint(s1):
        print("PERFECT SEPARATOR:", name, " cert0 values:", s0, " rank>=1 values:", s1)
    return s0, s1
for nm, fn in [
    ("A.prod_m1", lambda r: r['A']['prod_m1']), ("A.prod_2", lambda r: r['A']['prod_2']),
    ("C.prod_2", lambda r: r['C']['prod_2']), ("Bp.prod_m1", lambda r: r['Bp']['prod_m1']),
    ("Bp.prod_2", lambda r: r['Bp']['prod_2']),
    ("A.has3mod4", lambda r: r['A']['has_l3mod4_odd']), ("C.has3mod4", lambda r: r['C']['has_l3mod4_odd']),
    ("Amod8", lambda r: r['Amod8']), ("Cmod8", lambda r: r['Cmod8']),
    ("A.nprimes%2", lambda r: r['A']['nprimes'] % 2), ("C.nprimes%2", lambda r: r['C']['nprimes'] % 2),
    ("A.prod_m1*A.prod_2", lambda r: r['A']['prod_m1']*r['A']['prod_2']),
    ("(A.prod_2)*(C.prod_2)", lambda r: r['A']['prod_2']*r['C']['prod_2']),
    ("(A.prod_m1)*(Bp.prod_m1)", lambda r: r['A']['prod_m1']*r['Bp']['prod_m1']),
]:
    test(nm, fn)
