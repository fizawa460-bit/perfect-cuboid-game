# Slice remaining rows by g' (genus of hyperelliptic Y').  For side i (degree n, m = |O_i \ O_other|, all label chi0):
#  chi',chi'' points: o_x <= 4 (Lemma P), sum over the 4 points = j'+j'' = 2g'+2 ; also j',j'' <= 6 if parity forces
#  chi0 points: total 2-cycles t_chi0 = g'-1 (zeros of u_i^* omega), o_y <= 8 + omega(y)
import sys, itertools
from fractions import Fraction
from math import factorial
sys.setrecursionlimit(10000)
sys.path.insert(0, "../slack0/speedup-20261118"); from hurwitz_char import C
def side(n, m, gp):
    tot=Fraction(0)
    for tx in itertools.product(range(n//2+1), repeat=4):
        o=[n-2*x for x in tx]
        if any(x>4 or x<0 for x in o) or sum(o)!=2*gp+2: continue
        for ty0 in range(gp):
            ty=(ty0, gp-1-ty0); oy=[n-2*x for x in ty]
            if min(oy)<0: continue
            if not any(oy[0]<=8+w and oy[1]<=8+m-w and oy[0]>=w and oy[1]>=m-w for w in range(m+1)): continue
            t=ty+tx
            h=Fraction(C(n,t),factorial(n)); tot+=h
    return tot
rows=[(10,10,2,2),(11,11,2,2),(12,12,2,2),(13,13,2,2),(14,14,2,2),(9,10,1,3),(10,11,1,3),(11,12,1,3),(12,13,1,3)]
for (n1,n2,m1,m2) in rows:
    j=n1+n2+2 if m1==m2 else n1+n2+2  # j = |O1 cap O2| = 2a+2 or 2a+3
    j = 2*n1+2 if (m1,m2)==(2,2) else 2*n1+3
    for gp in range(1,8):
        jc0=j-(2*gp+2)
        if jc0>16 or (m1,m2)==(1,3) and jc0>15 or jc0<0: continue
        a=side(n1,m1,gp); b=side(n2,m2,gp)
        print((n1,n2),"g'",gp,"j_chi0",jc0,"side1 %.3g side2 %.3g"%(float(a),float(b)),flush=True)
