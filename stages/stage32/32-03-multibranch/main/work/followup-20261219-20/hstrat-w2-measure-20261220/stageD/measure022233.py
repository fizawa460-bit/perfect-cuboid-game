#!/usr/bin/env python3
"""Stage A Newton measurement of 022233 quotient polynomial (deg 368).
e_Q = max inertia orbit over prime ideals above ell=2,3,5,7 in Q(i).
Threshold: hit iff e_Q > 184."""
import sys, time
sys.path.insert(0,'..')
from fractions import Fraction
from measure_w2 import parse_poly
from tower import PRIMES, integerize, ordinary_segments
from explore import explore

text=open('poly7_022233_quotient_s.gp').read().split('\n',1)[1]
coeffs_q=parse_poly(text)
print('degree',len(coeffs_q)-1,'leading',coeffs_q[-1])
assert len(coeffs_q)-1==368 and coeffs_q[-1]==(1,0)
coeffs,D=integerize(coeffs_q)
print('integerize D digits',len(str(D)))
block_lower=1; block_upper=1
for prime in PRIMES:
    ell,label=prime[0],prime[1]
    t0=time.time()
    segs=ordinary_segments(coeffs,prime)
    print(f"ell={ell} prime{label} segments:",[(s['L'],str(s['rho']),s['factor_degrees']) for s in segs],flush=True)
    log=[]
    res=explore(coeffs,prime,184,log=log)
    total=sum(r['count'] for r in res)
    assert total==368,(ell,label,total)
    upper=max(r['e_upper'] for r in res)
    lower=max(r['e_exact'] if r['e_exact'] is not None else r['e_multiple'] for r in res)
    block_lower=max(block_lower,lower); block_upper=max(block_upper,upper)
    print(f" ell={ell} prime{label}: e in [{lower},{upper}] ({time.time()-t0:.1f}s)")
    for line in log: print('   ',line)
    for r in res:
        e_str=f"e={r['e_exact']}" if r['e_exact'] is not None else f"e<={r['e_upper']}, {r['e_multiple']}|e"
        print(f"    -> count={r['count']} {e_str} ({r['info'].strip()})")
print(f"022233-736 quotient: e_Q in [{block_lower},{block_upper}], threshold >184:")
print('HIT' if block_lower>184 else 'MISS' if block_upper<=184 else 'INDETERMINATE')
