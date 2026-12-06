# per-point caps from Lemma P: chi',chi'' points o_x <= 4 (two pair entries <=2);
# chi0 point y: o_y = rowM + omega(y) <= 8 + omega(y), omega total m_i over the two chi0 points.
import sys, itertools
from fractions import Fraction
from math import factorial
sys.setrecursionlimit(10000)
sys.path.insert(0, "../slack0/speedup-20261118"); from hurwitz_char import C
def count(n, m):
    tot=Fraction(0); profs=[]
    # order: chi0 points y+,y-, then 4 others
    for t in itertools.product(range(n//2+1), repeat=6):
        if sum(t)!=2*n-2: continue
        o=[n-2*x for x in t]
        if any(x>4 for x in o[2:]): continue
        ok=False
        for w in range(m+1):
            if o[0]<=8+w and o[1]<=8+(m-w) and o[0]>=w and o[1]>=m-w: ok=True
        if not ok: continue
        h=Fraction(C(n,t),factorial(n))
        if h: tot+=h; profs.append((t,float(h)))
    return tot, profs
for n,m in [(int(a),int(b)) for a,b in (x.split(',') for x in sys.argv[1:])]:
    tot,profs=count(n,m)
    print(n,m,f"{float(tot):.4g}", len(profs), flush=True)
