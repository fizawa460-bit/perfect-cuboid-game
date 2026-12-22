#!/usr/bin/env python3
"""Generate ready-to-run gp scripts (enhanced output: factor degree +
valuation of constant term, so each factor can be assigned to a Newton
segment/cluster by slope = k - v(const)/deg in the scaled variable).
Reuses wild2 generators; only the print line is replaced.
Run on home PC WSL:  gp -q < script.gp   (each script independent, parallel ok)
"""
import os, sys
from fractions import Fraction
from math import ceil
WILD2 = os.path.expanduser('~/workspace/goals/stage32-03-middle-verification/'
                           'agent_notes/hstrat-q16-gcd-20261222/wild2')
sys.path.insert(0, WILD2)
os.chdir(WILD2)  # make_reduced_padic FILES['111333'] is relative
import make_norm_padic, make_reduced_padic
from parse_newton import parse_poly, vp_frac
from make_norm_padic import newton_rational

OUT = os.path.dirname(os.path.abspath(__file__))

def enhance(script, l):
    lines = []
    for ln in script.splitlines():
        if 'degxexp' in ln:
            ln = (f'gettime(); fa=factorpadic(f,{l},PREC); '
                  f'print("  deg_vconst ",vecsort([[poldegree(fa[i,1]),'
                  f'valuation(polcoeff(fa[i,1],0),{l})]|i<-[1..#fa[,1]]]),'
                  f'" ms ",gettime());')
            # PREC placeholder replaced below per-script is impossible here;
            # caller must substitute: we instead keep original prec by regex
            raise AssertionError('use enhance2')
        lines.append(ln)
    return '\n'.join(lines) + '\n'

import re
def enhance2(script, l):
    def repl(m):
        prec = m.group(1)
        return (f'gettime(); fa=factorpadic(f,{l},{prec}); '
                f'print("  deg_vconst ",vecsort([[poldegree(fa[i,1]),'
                f'valuation(polcoeff(fa[i,1],0),{l})]|i<-[1..#fa[,1]]]),'
                f'" ms ",gettime());')
    return re.sub(r'gettime\(\); fa=factorpadic\(f,\d+,(\d+)\); print\("  degxexp ".*?\);',
                  repl, script)

def direct368(l, prec_list):
    """368 poly is Q-rational, irreducible over Q(i). Direct factorpadic over
    Q_l: factor degree = 2*e_rel*f_rel (l=3 inert: f_abs=2 f_rel;
    l=2: e_abs=2 e_rel). Scale x=y/l^k monic l-integral, reduce mod l^prec."""
    path = make_reduced_padic.FILES['022233_368']
    coeffs = parse_poly(open(path).read())
    assert all(c[1] == 0 for c in coeffs)
    cs = [c[0] for c in coeffs]; n = len(cs)-1
    segs = newton_rational(cs, l)
    k = max(0, ceil(max(s for _, s in segs)))
    scaled = [c*Fraction(l)**(k*(n-i)) for i, c in enumerate(cs)]
    assert all(vp_frac(c, l) >= 0 for c in scaled if c != 0)
    out = ['default(parisize,4000000000);']
    for prec in prec_list:
        mod = l**prec
        red = [(c.numerator % mod)*pow(c.denominator % mod, -1, mod) % mod
               if c != 0 else 0 for c in scaled]
        assert red[-1] == 1
        out.append(f'cs=[{",".join(str(v) for v in red)}];')
        out.append('f=Polrev(cs);')
        out.append(f'print("022233_368 direct l={l} k={k} prec={prec} segs={segs}");')
        out.append(f'gettime(); fa=factorpadic(f,{l},{prec}); '
                   f'print("  deg_vconst ",vecsort([[poldegree(fa[i,1]),'
                   f'valuation(polcoeff(fa[i,1],0),{l})]|i<-[1..#fa[,1]]]),'
                   f'" ms ",gettime());')
    out.append('\\q')
    return '\n'.join(out) + '\n'

jobs = [
    ('norm-021333-3.gp', enhance2(make_norm_padic.gen('021333',3,[640,1280]),3)),
    ('norm-111333-2.gp', enhance2(make_norm_padic.gen('111333',2,[640,1280]),2)),
    ('norm-111333-3.gp', enhance2(make_norm_padic.gen('111333',3,[640,1280]),3)),
    ('norm-121233-3.gp', enhance2(make_norm_padic.gen('121233',3,[1280]),3)),
    ('red-022233_368-5.gp', enhance2(make_reduced_padic.gen('022233_368',[640,1280]),5)),
    ('direct-022233_368-3.gp', direct368(3,[640,1280])),
    ('direct-022233_368-2.gp', direct368(2,[640,1280])),
]
for name, script in jobs:
    assert 'deg_vconst' in script and 'degxexp' not in script, name
    with open(os.path.join(OUT, name), 'w') as fh:
        fh.write(script)
    print(name, len(script))
