#!/usr/bin/env python3
"""Own generator: exact leg system for p=7 canonical form f = x*N^2/D^2.

Type digits are prof over B = [0, inf, 1, -1, i, -i] (common.py BP order).
Canonical target coordinate t = (w-i)/(w+i) sends original critical values
0 -> -1, inf -> 1, 1 -> -i, -1 -> i.  N (cubic monic) roots are the double
points over t=0, D roots double over t=inf.  Remaining critical points are
roots of W (deg 6) with values in {1,-1,i,-i} and multiplicities given by
prof of [inf, 0, -1, 1] respectively.

For a value zeta with prof 3: x*N^2 - zeta*D^2 = (x-alpha)*M^2, M monic cubic.
prof 2: = (x^2+p*x+q)^2 * R, R monic cubic.
prof 1: auxiliary w with P_zeta(w)=P_zeta'(w)=0.
Saturation: u*Deg - 1 = 0 with Deg = a0*b0*disc(N)*disc(D)*Res(N,D)*...
(excludes degenerate components such as N=D).

Output: msolve input.  Characteristic 0 keeps I as a variable ii with
ii^2+1=0 appended (solutions double: conjugate type included).
Characteristic p>0 replaces I by a square root of -1 mod p.
"""
import sys
import sympy as sp

x = sp.Symbol('x')
I = sp.I

# canonical value -> prof, from type digits
def groups(type_digits):
    p0, pinf, p1, pm1, pi, pmi = [int(c) for c in type_digits]
    assert pi == 3 and pmi == 3, "canonical form needs prof 3 over i,-i"
    return {sp.Integer(1): pinf, sp.Integer(-1): p0, -I: p1, I: pm1}

def build(type_digits, saturate=True):
    a2, a1, a0, b2, b1, b0 = sp.symbols('a2 a1 a0 b2 b1 b0')
    N = x**3 + a2*x**2 + a1*x + a0
    D = x**3 + b2*x**2 + b1*x + b0
    vars_ = [a2, a1, a0, b2, b1, b0]
    eqs = []
    deg_factors = [a0, b0, sp.discriminant(N, x), sp.discriminant(D, x),
                   sp.resultant(N, D, x)]
    aux = 0
    for zeta, prof in groups(type_digits).items():
        if prof == 0:
            continue
        P = sp.expand(x*N**2 - zeta*D**2)
        if prof == 3:
            m2, m1, m0, al = sp.symbols(f'm{aux}2 m{aux}1 m{aux}0 al{aux}')
            M = x**3 + m2*x**2 + m1*x + m0
            diff = sp.expand(P - (x - al)*M**2)
            eqs += [sp.expand(diff).coeff(x, k) for k in range(6, -1, -1)]
            vars_ += [m2, m1, m0, al]
            deg_factors += [sp.discriminant(M, x), M.subs(x, al)]
        elif prof == 2:
            p_, q_, r2, r1, r0 = sp.symbols(f'p{aux} q{aux} r{aux}2 r{aux}1 r{aux}0')
            Q = x**2 + p_*x + q_
            R = x**3 + r2*x**2 + r1*x + r0
            diff = sp.expand(P - Q**2 * R)
            eqs += [sp.expand(diff).coeff(x, k) for k in range(6, -1, -1)]
            vars_ += [p_, q_, r2, r1, r0]
            deg_factors += [sp.discriminant(Q, x), sp.discriminant(R, x),
                            sp.resultant(Q, R, x)]
        elif prof == 1:
            w = sp.Symbol(f'w{aux}')
            Pw = sp.expand(P.subs(x, w))
            dP = sp.diff(P, x).subs(x, w)
            eqs += [Pw, sp.expand(dP)]
            vars_ += [w]
            deg_factors += [D.subs(x, w)]
        else:
            raise ValueError(prof)
        aux += 1
    if saturate:
        # separate saturation variable per factor: sparse, low degree
        for i, f in enumerate(deg_factors):
            u = sp.Symbol(f'u{i}')
            eqs.append(sp.expand(u*f - 1))
            vars_.append(u)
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
    # find sqrt(-1) mod char
    r = next(k for k in range(2, char) if (k*k + 1) % char == 0)
    lines = [','.join(str(v) for v in vars_), str(char)]
    out = []
    for e in eqs:
        e = sp.expand(e.subs(I, r))
        # reduce coefficients mod char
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
    type_digits = sys.argv[1]
    char = int(sys.argv[2])
    saturate = not (len(sys.argv) > 3 and sys.argv[3] == 'nosat')
    vars_, eqs = build(type_digits, saturate)
    sys.stderr.write(f'{type_digits}: {len(vars_)} vars, {len(eqs)} eqs, '
                     f'max deg {max(sp.Poly(e, *vars_).total_degree() for e in eqs)}\n')
    sys.stdout.write(to_msolve(vars_, eqs, char))
