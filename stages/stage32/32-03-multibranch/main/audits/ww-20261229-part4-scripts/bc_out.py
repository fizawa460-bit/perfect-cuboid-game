# Audit part 4 §4: rows 3/4/6, n=p+4, main-main deg zeta=1, case b_c NOT in B-bar (not written in ROW346-WW-NP4).
# Then all 6 B-bar directions at zeta are clean; s_j = 6e_j - 2c_j; T_Y <= min(s1,s2), T_Y<=4 for (1,1) (V4 moves 4 points).
# base: row6 2p+2r-2-(p-1) (two mismatch dirs), rows34 2p+2r-2-(p-1)/2 ; need base - min(D) > T - c0.
import itertools
def crange(e): return [0] if e==1 else list(range(e-1,2*e-1))
shapes=[[(1,1)]*4,[(1,1),(1,1),(2,2)],[(1,1),(1,2),(2,1)],[(1,1),(3,3)],[(1,2),(3,2)],[(1,3),(3,1)],[(2,2),(2,2)],[(4,4)]]
R=4
for row,c0 in (('row6',2),('row34',1)):
  for sides in shapes:
    worst=-1
    for cs in itertools.product(*[[(a1,a2) for a1 in crange(a) for a2 in crange(b)] for a,b in sides]):
        T=0; D=[0,0]
        for (a,b),(c1,c2) in zip(sides,cs):
            T+=4 if (a,b)==(1,1) else min(6*a-2*c1,6*b-2*c2); D[0]+=c1; D[1]+=c2
        worst=max(worst,T-c0+min(D))
    for p in [3,5,7,11,13,17,19,23]:
        base=(2*p+2*R-2-(p-1)) if row=='row6' else (2*p+2*R-2-(p-1)//2)
        if base>worst: print(row,sides,'closes for p >=',p,'(need base >',worst,')'); break
    else: print(row,sides,'OPEN')
