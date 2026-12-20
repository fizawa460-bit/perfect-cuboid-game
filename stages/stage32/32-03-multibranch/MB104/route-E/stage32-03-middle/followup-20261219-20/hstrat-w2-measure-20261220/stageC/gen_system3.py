#!/usr/bin/env python3
"""Own generator v3: factor-identity leg system, minimal saturation.

f=x*N^2/D^2, N,D monic cubic.  Canonical critical values zeta with prof:
 3: x*N^2-zeta*D^2 = (x-alpha)*M^2 (M monic cubic)
 2: = (x^2+p*x+q)^2*R (R monic cubic)
 1: auxiliary w, P_zeta(w)=P_zeta'(w)=0
Saturation only a0, b0, Res(N,D) (separate u each); disc conditions are
implied by ramification count once these and the identities hold with
distinct critical points -- checked a posteriori on solutions.
Order option: aux variables first or a,b first.
"""
import sys
import sympy as sp
from gen_system2 import groups, to_msolve

x = sp.Symbol('x')

def build(type_digits, order='auxfirst'):
    a2, a1, a0, b2, b1, b0 = sp.symbols('a2 a1 a0 b2 b1 b0')
    N = x**3 + a2*x**2 + a1*x + a0
    D = x**3 + b2*x**2 + b1*x + b0
    ab = [a2, a1, a0, b2, b1, b0]
    aux_vars, eqs = [], []
    aux = 0
    for zeta, prof in groups(type_digits):
        if prof == 0:
            continue
        P = sp.expand(x*N**2 - zeta*D**2)
        if prof == 3:
            m2, m1, m0, al = sp.symbols(f'm{aux}2 m{aux}1 m{aux}0 al{aux}')
            M = x**3 + m2*x**2 + m1*x + m0
            diff = sp.expand(P - (x-al)*M**2)
            eqs += [diff.coeff(x, k) for k in range(6, -1, -1)]
            aux_vars += [m2, m1, m0, al]
        elif prof == 2:
            p_, q_, r2, r1, r0 = sp.symbols(f'p{aux} q{aux} r{aux}2 r{aux}1 r{aux}0')
            Q = x**2 + p_*x + q_
            R = x**3 + r2*x**2 + r1*x + r0
            diff = sp.expand(P - Q**2*R)
            eqs += [diff.coeff(x, k) for k in range(6, -1, -1)]
            aux_vars += [p_, q_, r2, r1, r0]
        elif prof == 1:
            w = sp.Symbol(f'w{aux}')
            eqs += [sp.expand(P.subs(x, w)), sp.expand(sp.diff(P, x).subs(x, w))]
            aux_vars += [w]
        aux += 1
    sat_vars = []
    for i, f in enumerate([a0, b0, sp.resultant(N, D, x)]):
        u = sp.Symbol(f'u{i}')
        eqs.append(sp.expand(u*f - 1))
        sat_vars.append(u)
    vars_ = (aux_vars + ab + sat_vars) if order == 'auxfirst' else (ab + aux_vars + sat_vars)
    return vars_, eqs

if __name__ == '__main__':
    type_digits, char, order = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    vars_, eqs = build(type_digits, order)
    sys.stderr.write(f'{type_digits} order={order}: {len(vars_)} vars, {len(eqs)} eqs\n')
    sys.stdout.write(to_msolve(vars_, eqs, char))
