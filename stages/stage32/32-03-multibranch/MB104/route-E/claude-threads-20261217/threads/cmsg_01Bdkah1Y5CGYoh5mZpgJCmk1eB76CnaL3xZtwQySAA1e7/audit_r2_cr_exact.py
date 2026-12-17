# Exact cross-ratios over Q(i) with Fractions; independent of sympy.
# Also: direct test of the actual claim used in (iii): for every prime p<=200 (p odd) and every prime P above p,
# does there exist a Mobius map over F_P sending 3 points of B-bar to 3 points of B-bar such that g-bar maps a 4th
# point of B-bar into B-bar but the char-0 Mobius g (same 3 pairs) does NOT map the 4th point to the corresponding one?
from fractions import Fraction as F
import itertools
class G:
    def __init__(s,a,b=0): s.a=F(a); s.b=F(b)
    def __add__(s,o): o=o if isinstance(o,G) else G(o); return G(s.a+o.a,s.b+o.b)
    def __sub__(s,o): o=o if isinstance(o,G) else G(o); return G(s.a-o.a,s.b-o.b)
    def __mul__(s,o): o=o if isinstance(o,G) else G(o); return G(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    def conj(s): return G(s.a,-s.b)
    def norm(s): return s.a*s.a+s.b*s.b
    def __truediv__(s,o): o=o if isinstance(o,G) else G(o); n=o.norm(); r=s*o.conj(); return G(r.a/n,r.b/n)
    def __eq__(s,o): return s.a==o.a and s.b==o.b
    def __hash__(s): return hash((s.a,s.b))
    def __repr__(s): return f"({s.a}+{s.b}i)"
I=G(0,1)
B=[(G(0),G(1)),(G(1),G(0)),(G(1),G(1)),(G(-1),G(1)),(I,G(1)),(G(0)-I,G(1))]
det=lambda x,y: x[0]*y[1]-x[1]*y[0]
S=set()
for a,b,c,d in itertools.permutations(B,4):
    S.add((det(a,c)*det(b,d))/(det(a,d)*det(b,c)))
print(len(S),sorted(S,key=repr))
def factor(n):
    n=abs(n); f=set(); d=2
    while d*d<=n:
        while n%d==0: f.add(d); n//=d
        d+=1
    if n>1: f.add(n)
    return f
bad=set()
for s,t in itertools.combinations(S,2):
    n=(s-t).norm()
    bad|=factor(n.numerator)|factor(n.denominator)
print('bad primes (norm of differences):',sorted(bad))
