#!/usr/bin/env python3
"""Generate gp refinement shards from legs_init_<type>.txt.

Equations from gen_system3.build minus saturation, variables reordered to
match refine_prep output: a2,a1,a0,b2,b1,b0, then per group
prof3 (al,m2,m1,m0), prof2 (p,q,r2,r1,r0), prof1 (w).
Newton with finite-difference Jacobian, precision ladder to 4500 digits.
Each shard writes refined_<type>_<shard>.txt lines:
idx a2 a1 a0 b0 log10residual   (complex as re im pairs, 4500 digits)
"""
import sys
import sympy as sp
from gen_system2 import groups

x = sp.Symbol('x')

def equations(type_digits):
    a2, a1, a0, b2, b1, b0 = sp.symbols('a2 a1 a0 b2 b1 b0')
    N = x**3 + a2*x**2 + a1*x + a0
    D = x**3 + b2*x**2 + b1*x + b0
    vars_ = [a2, a1, a0, b2, b1, b0]
    eqs = []
    aux = 0
    for zeta, prof in groups(type_digits):
        if prof == 0:
            continue
        P = sp.expand(x*N**2 - zeta*D**2)
        if prof == 3:
            al, m2, m1, m0 = sp.symbols(f'al{aux} m{aux}2 m{aux}1 m{aux}0')
            M = x**3 + m2*x**2 + m1*x + m0
            diff = sp.expand(P - (x-al)*M**2)
            eqs += [diff.coeff(x, k) for k in range(6, -1, -1)]
            vars_ += [al, m2, m1, m0]
        elif prof == 2:
            p_, q_, r2, r1, r0 = sp.symbols(f'p{aux} q{aux} r{aux}2 r{aux}1 r{aux}0')
            Q = x**2 + p_*x + q_
            R = x**3 + r2*x**2 + r1*x + r0
            diff = sp.expand(P - Q**2*R)
            eqs += [diff.coeff(x, k) for k in range(6, -1, -1)]
            vars_ += [p_, q_, r2, r1, r0]
        elif prof == 1:
            w = sp.Symbol(f'w{aux}')
            eqs += [sp.expand(P.subs(x, w)), sp.expand(sp.diff(P, x).subs(x, w))]
            vars_ += [w]
        aux += 1
    assert len(vars_) == len(eqs), (len(vars_), len(eqs))
    return vars_, eqs

def gp_expr(e, vars_):
    s = str(sp.expand(e))
    import re
    for i, v in sorted(enumerate(vars_), key=lambda t: -len(str(t[1]))):
        s = re.sub(r'\b' + re.escape(str(v)) + r'\b', f'v[{i+1}]', s)
    s = s.replace('I', 'I').replace('**', '^')
    return s

if __name__ == '__main__':
    type_digits = sys.argv[1]
    nshard = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    vars_, eqs = equations(type_digits)
    n = len(vars_)
    lines = open(f'legs_init_{type_digits}.txt').read().strip().split('\n')
    legs = []
    for ln in lines:
        t = ln.split()
        legs.append([complex(float(t[2*i]), float(t[2*i+1])) for i in range(n)])
    fbody = ';\n'.join(f'F[{i+1}]={gp_expr(e, vars_)}' for i, e in enumerate(eqs))
    jbody = '; '.join(f'J[{i+1},{j+1}]={gp_expr(sp.diff(e, vars_[j]), vars_)}'
                      for i, e in enumerate(eqs) for j in range(len(vars_)))
    for shard in range(nshard):
        idxs = list(range(shard, len(legs), nshard))
        init = ';\n'.join(
            f'init[{k+1}]=[{",".join(f"({z.real:.17g}+{z.imag:.17g}*I)" for z in legs[i])}]~'
            for k, i in enumerate(idxs))
        gp = f"""allocatemem(2000000000);
default(realprecision,30);
n={n};
Ffun(v)={{my(F=vector(n)~); {fbody.replace(chr(10),' ')}; F}};
Jfun(v)={{my(J=matrix(n,n)); {jbody}; J}};
init=vector({len(idxs)});
{init};
idxs=[{",".join(str(i) for i in idxs)}];
out=Str("refined_hi_{type_digits}_",{shard},".txt");
precs=[30,60,120,240,480,960,1920,3840,6000,9000,13000,17000,21000];
for(k=1,#idxs, v=init[k]; for(pi=1,#precs, default(realprecision,precs[pi]); v=vector(n,j,precision(v[j],precs[pi]))~; for(it=1,2, F0=Ffun(v); v=v-Jfun(v)^-1*F0)); Fres=Ffun(v); mm=vecmax(abs(Fres)); res=if(mm==0,-9999,log(mm)/log(10)); write(out, idxs[k], " ", real(v[1]), " ", imag(v[1]), " ", real(v[2]), " ", imag(v[2]), " ", real(v[3]), " ", imag(v[3]), " ", real(v[4]), " ", imag(v[4]), " ", real(v[5]), " ", imag(v[5]), " ", real(v[6]), " ", imag(v[6]), " ", res); print("leg ",idxs[k]," res ",res));
print("shard {shard} done");
"""
        open(f'refine_hi_{type_digits}_{shard}.gp', 'w').write(gp)
    print(f'{type_digits}: {len(legs)} legs, {n} unknowns, {nshard} shards')
