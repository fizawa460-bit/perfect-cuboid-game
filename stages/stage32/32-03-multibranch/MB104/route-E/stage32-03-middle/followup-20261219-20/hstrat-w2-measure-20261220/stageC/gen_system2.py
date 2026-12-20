#!/usr/bin/env python3
"""Own generator v2: leg system with auxiliary critical points w_j.

f = x*N^2/D^2, N,D monic cubic.  For each canonical critical value zeta
with prof m, m auxiliary points w with P_zeta(w)=P_zeta'(w)=0,
P_zeta = x*N^2 - zeta*D^2.  Saturation factors: a0, b0, Res(N,D),
w_j-w_k within same zeta group.  (disc(N), disc(D), D(w) are implied by
ramification count + these, see record.)
Modes: sat=each (u_i per factor) / sat=one (single u, product expanded)
       / sat=none
Char 0: I as variable ii, ii^2+1=0 appended (conjugate type included).
Char p: I replaced by sqrt(-1) mod p.
"""
import sys
import sympy as sp

x = sp.Symbol('x')
I = sp.I

def groups(type_digits):
    p0, pinf, p1, pm1, pi, pmi = [int(c) for c in type_digits]
    assert pi == 3 and pmi == 3
    return [(sp.Integer(1), pinf), (sp.Integer(-1), p0), (-I, p1), (I, pm1)]

def build(type_digits, sat='each'):
    a2, a1, a0, b2, b1, b0 = sp.symbols('a2 a1 a0 b2 b1 b0')
    N = x**3 + a2*x**2 + a1*x + a0
    D = x**3 + b2*x**2 + b1*x + b0
    vars_ = [a2, a1, a0, b2, b1, b0]
    eqs = []
    factors = [a0, b0, sp.resultant(N, D, x)]
    j = 0
    for zeta, prof in groups(type_digits):
        ws = []
        P = sp.expand(x*N**2 - zeta*D**2)
        dP = sp.diff(P, x)
        for _ in range(prof):
            w = sp.Symbol(f'w{j}')
            eqs += [sp.expand(P.subs(x, w)), sp.expand(dP.subs(x, w))]
            vars_.append(w)
            ws.append(w)
            j += 1
        for s in range(len(ws)):
            for t in range(s+1, len(ws)):
                factors.append(ws[s] - ws[t])
    if sat == 'each':
        for i, f in enumerate(factors):
            u = sp.Symbol(f'u{i}')
            eqs.append(sp.expand(u*f - 1))
            vars_.append(u)
    elif sat == 'one':
        u = sp.Symbol('u')
        Deg = sp.Integer(1)
        for f in factors:
            Deg = Deg * f
        eqs.append(sp.expand(u*Deg - 1))
        vars_.append(u)
    elif sat != 'none':
        raise ValueError(sat)
    return vars_, eqs

def to_msolve(vars_, eqs, char):
    if char == 0:
        ii = sp.Symbol('ii')
        eqs = [sp.expand(e.subs(I, ii)) for e in eqs] + [ii**2 + 1]
        vars_ = vars_ + [ii]
        lines = [','.join(str(v) for v in vars_), '0']
        lines += [str(e).replace('**', '^') + ',' for e in eqs[:-1]]
        lines.append(str(eqs[-1]).replace('**', '^'))
        return '\n'.join(lines) + '\n'
    r = next(k for k in range(2, char) if (k*k + 1) % char == 0)
    lines = [','.join(str(v) for v in vars_), str(char)]
    out = []
    for e in eqs:
        e = sp.expand(e.subs(I, r))
        poly = sp.Poly(e, *vars_)
        terms = []
        for mon, coeff in poly.as_dict().items():
            c = int(coeff) % char
            if c == 0:
                continue
            mon_s = '*'.join(f'{v}^{k}' if k > 1 else str(v)
                             for v, k in zip(vars_, mon) if k)
            terms.append(f'{c}*{mon_s}' if mon_s else str(c))
        out.append('+'.join(terms) if terms else '0')
    lines += [o + ',' for o in out[:-1]] + [out[-1]]
    return '\n'.join(lines) + '\n'

if __name__ == '__main__':
    type_digits, char, sat = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    vars_, eqs = build(type_digits, sat)
    sys.stderr.write(f'{type_digits} sat={sat}: {len(vars_)} vars, {len(eqs)} eqs\n')
    sys.stdout.write(to_msolve(vars_, eqs, char))
