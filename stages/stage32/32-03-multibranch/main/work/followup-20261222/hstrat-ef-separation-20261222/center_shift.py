#!/usr/bin/env python3
"""Center-shift (Montes next stage, linear residual factor case) for
021333 l=3 and 022233-368 l=5, to separate e/f where the f=1 reading
was used. Exact rational Taylor shifts of the global polynomial;
Newton polygon + residual factorization of the shifted polynomial.
Reuses wild2 parse_newton/residual and wild2-finish residual_factor
as data-reading code (same precedent as residual_factor.py).
No home-PC / gp use. Output: output-center-shift.txt
"""
import os, sys, time
from fractions import Fraction
sys.path.insert(0, os.path.expanduser(
    '~/workspace/goals/stage32-03-middle-verification/agent_notes/'
    'hstrat-q16-gcd-20261222/wild2'))
sys.path.insert(0, os.path.expanduser(
    '~/workspace/goals/stage32-03-middle-verification/agent_notes/'
    'hstrat-wild2-finish-20261222'))
from parse_newton import parse_poly, newton
from residual import residual_poly, FF
from residual_factor import factor_residual

FILES = {
 '021333': os.path.expanduser(
   '~/workspace/stage32-work/stages/stage32/32-03-multibranch/MB104/'
   'route-E/e48/deg7/polys/poly7_021333_w2.gp'),
 '368': os.path.expanduser(
   '~/workspace/goals/stage32-03-middle-verification/agent_notes/'
   'hstrat-w2-measure-20261220/stageD/poly7_022233_quotient_s.gp'),
}

def gadd(a,b): return (a[0]+b[0], a[1]+b[1])
def gmul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def taylor_shift(cs, alpha):
    """Coefficients (low->high) of f(alpha+x), exact Gaussian rationals."""
    a = cs[:]; out = []
    while len(a) > 1:
        m = len(a)-1; q = [None]*m; acc = a[m]; q[m-1] = acc
        for i in range(m-1, 0, -1):
            acc = gadd(a[i], gmul(alpha, acc)); q[i-1] = acc
        out.append(gadd(a[0], gmul(alpha, acc))); a = q
    out.append(a[0]); return out

def evalFF(F,R,x):
    acc = (0,0)
    for c in reversed(R): acc = F.add(F.mul(acc,x), c)
    return acc

def rootsFF(F,R):
    elems = [(a,b) for a in range(F.p)
             for b in range(F.p if F.quad else 1)]
    return [x for x in elems if F.iszero(evalFF(F,R,x))]

def pi_pow(l, prime, k):
    """pi^k as Gaussian rational; pi=3 (l=3), pi=2-i (l=5, prime=(2,-1))."""
    if l == 3: base = (Fraction(3), Fraction(0))
    elif prime == (2,-1): base = (Fraction(2), Fraction(-1))
    else: raise ValueError((l,prime))
    if k >= 0:
        r = (Fraction(1), Fraction(0))
        for _ in range(k): r = gmul(r, base)
        return r
    inv = (base[0]/l, -base[1]/l)  # |pi|^2 = l for l=5
    r = (Fraction(1), Fraction(0))
    for _ in range(-k): r = gmul(r, inv)
    return r

def show_shift(cs, l, prime, center, size, thr_slope, label):
    """Shift by center; print Newton segments; assert segments with
    slope < thr_slope (cluster roots, distance val > -thr_slope)
    total `size`; print residual factorization of those segments."""
    t = time.time(); sh = taylor_shift(cs, center); dt = time.time()-t
    segs,_ = newton(sh, l, prime)
    cl = [s for s in segs if s[1] < thr_slope]
    tot = sum(s[0] for s in cl)
    print(f'== {label} center={center} size={size} thr_slope={thr_slope} '
          f'shift{round(dt,1)}s')
    print(f'   segs={[(ln,str(sl)) for ln,sl,_,_ in segs]} '
          f'cluster_total={tot}')
    assert tot == size, (tot, size, segs)
    for seg in cl:
        F,R = residual_poly(sh, l, prime, seg)
        print(f'   seg len{seg[0]} slope{seg[1]} '
              f'Rfac{factor_residual(F,R)} roots{rootsFF(F,R)}')
    return segs

if __name__ == '__main__':
    cs21 = parse_poly(open(FILES['021333']).read())
    print('--- 021333 l=3 (inert, residue F9, pi=3) ---')
    # cluster21: slope-1 segment, residual root 2, center 3*2=6
    show_shift(cs21,3,None,(Fraction(6),Fraction(0)),21,Fraction(-1),
               '021333 cluster21 step1')
    # residual root 2 at distance val2 -> center 6+9*2=24; splits 9+12
    show_shift(cs21,3,None,(Fraction(24),Fraction(0)),21,Fraction(-1),
               '021333 cluster21 step2')
    # subcluster9: residual root 2i at distance val3 -> center 24+27*2i;
    # threshold slope -9/4 separates it from subcluster12 (distance 9/4)
    show_shift(cs21,3,None,(Fraction(24),Fraction(54)),9,Fraction(-9,4),
               '021333 cluster21 sub9')
    # gates: other clusters
    show_shift(cs21,3,None,(Fraction(0),Fraction(54)),9,Fraction(-3),
               '021333 slope-3 cluster c=2i step1')
    show_shift(cs21,3,None,(Fraction(162),Fraction(216)),9,Fraction(-3),
               '021333 slope-3 cluster c=2i step2')
    show_shift(cs21,3,None,(Fraction(27),Fraction(54)),9,Fraction(-3),
               '021333 slope-3 cluster c=1+2i step1')
    show_shift(cs21,3,None,(Fraction(108),Fraction(135)),9,Fraction(-3),
               '021333 slope-3 cluster c=1+2i step2')
    for c,size in [((0,1),9),((1,0),12),((2,0),18),((2,1),9)]:
        show_shift(cs21,3,None,(Fraction(c[0],27),Fraction(c[1],27)),
                   size,Fraction(3),f'021333 slope3 cluster root{c}')
    show_shift(cs21,3,None,(Fraction(1,81),Fraction(0)),18,Fraction(4),
               '021333 slope4 cluster18')

    cs368 = parse_poly(open(FILES['368']).read())
    prime = (2,-1)
    print('--- 022233-368 l=5 pi=(2,-1) (residue F5) ---')
    # segment75 slope1 residual roots 2 (m25), 3 (m50); center c/pi
    show_shift(cs368,5,prime,(Fraction(4,5),Fraction(2,5)),25,Fraction(1),
               '368 seg75 cluster25 c=2')
    show_shift(cs368,5,prime,(Fraction(6,5),Fraction(3,5)),50,Fraction(1),
               '368 seg75 cluster50 c=3')
    # segment10 slope-2 residual root 4; center 25*4=100
    show_shift(cs368,5,prime,(Fraction(100),Fraction(0)),10,Fraction(-2),
               '368 seg10 cluster10')
    # segment20 slope2 residual root 2; center 2/pi^2=(6+8i)/25
    show_shift(cs368,5,prime,(Fraction(6,25),Fraction(8,25)),20,Fraction(2),
               '368 seg20 cluster20')
