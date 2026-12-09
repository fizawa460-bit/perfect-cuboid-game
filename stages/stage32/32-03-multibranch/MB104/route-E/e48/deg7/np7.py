import sys,cypari2
from fractions import Fraction
from collections import Counter
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
fn=sys.argv[1]; p=int(sys.argv[2])
P=pari(open(fn).read()); Pc=pari(str(P).replace('I','(-I)'))
N=pari.simplify(P*Pc/pari.gcd(P,Pc)); N=N*pari.denominator(pari.content(N)); N=N/pari.content(N)
d=int(pari.poldegree(N))
pts=[(k,int(pari.valuation(N.polcoef(k),p))) for k in range(d+1) if N.polcoef(k)!=0]
hull=[]
for pt in pts:
    while len(hull)>=2 and (hull[-1][1]-hull[-2][1])*(pt[0]-hull[-2][0])>=(pt[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
    hull.append(pt)
C=Counter()
for a,b in zip(hull,hull[1:]):
    s=Fraction(b[1]-a[1],b[0]-a[0]); C[(str(-s),)] += b[0]-a[0]
print(fn,'root valuations: count',dict(C))
print('roots with non-integral valuation:',sum(c for (s,),c in C.items() if Fraction(s).denominator>1),'of',d)
