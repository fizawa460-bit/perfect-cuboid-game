# a=1,2,3: minimal chordal distance between chi'' sets of p1 and p2 over all label-admissible identifications
import mpmath as mp
from lattes_lib import *
from scan import leg_data
def chord(x,y): return abs(x-y)/mp.sqrt((1+abs(x)**2)*(1+abs(y)**2))
for a in (1,2,3):
    D1=[d for d in (leg_data(L,1) for L in sorted(set(canon_unit(L) for L in hnf_lattices(a)))) if d]
    D2=[d for d in (leg_data(L,2) for L in hnf_lattices(a+1)) if d]
    m=min(chord(w,v) for d1 in D1 for d2 in D2 for c1 in d1['cf'] for c2 in d2['cf'] for w in c1['W'] for v in c2['W'])
    print("a=",a,"legs",len(D1),len(D2),"min chordal distance",mp.nstr(m,6))
