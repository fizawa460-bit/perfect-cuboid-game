#!/usr/bin/env python3
"""Generate gp script screening primes l<=BOUND (l not in {2,3,5,7})
for l | disc(poly): gcd(f mod l, f' mod l) degree > 0.
Gaussian poly: use norm poly A^2+B^2 (f=A+iB, A,B real polys);
rational poly: f itself. Coefficients reduced mod l in python
(denominators are prime to l for screened l; asserted).
A ramified prime in the stem field divides disc(poly), so primes
passing the screen (gcd degree 0) cannot be second primes.
Index primes may show up as false candidates.
Usage: make_disc_screen.py <polyfile> <label> [bound]
"""
import sys
from parse_big import parse_poly

def primes_upto(n):
    sieve = [True] * (n + 1)
    out = []
    for i in range(2, n + 1):
        if sieve[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return out

def coeff_mod(fr, l):
    assert fr.denominator % l != 0
    return (fr.numerator % l) * pow(fr.denominator % l, -1, l) % l

if __name__ == '__main__':
    coeffs = parse_poly(open(sys.argv[1]).read())
    label = sys.argv[2]
    bound = int(sys.argv[3]) if len(sys.argv) > 3 else 500
    gaussian = any(c[1] != 0 for c in coeffs)
    out = ['default(parisize,2000000000);']
    for l in primes_upto(bound):
        if l in (2, 3, 5, 7):
            continue
        re_ = [coeff_mod(c[0], l) for c in coeffs]
        out.append(f'A=Polrev([{",".join(map(str, re_))}]);')
        if gaussian:
            im = [coeff_mod(c[1], l) for c in coeffs]
            out.append(f'B=Polrev([{",".join(map(str, im))}]);')
            out.append(f'fn=Mod(A^2+B^2,{l});')
        else:
            out.append(f'fn=Mod(A,{l});')
        out.append(f'print("{label} disc-screen l={l} gcddeg=",'
                   f'poldegree(gcd(fn,deriv(fn))));')
    out.append('\\q')
    sys.stdout.write('\n'.join(out) + '\n')
