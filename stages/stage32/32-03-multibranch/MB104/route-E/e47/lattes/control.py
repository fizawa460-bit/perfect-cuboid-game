# positive controls for scan.py machinery: same lattice in both roles / L vs iL must give full overlap
import mpmath as mp
from lattes_lib import *
from scan import leg_data
for L in [(1,0,3),(5,2,1),(1,0,7),(3,1,3)]:
    n=L[0]*L[2]
    A,B,D=L
    iL=hnf_of(complex(0,A),complex(-D,B))
    for L2 in [L,iL]:
        d1=leg_data(L,1); d2=leg_data(L2,2)
        best=max(min(len(c1['k0']&c2['k0']),len(c1['k1']&c2['k1'])) for c1 in d1['cf'] for c2 in d2['cf'])
        print(L,L2,"n=",n,"max overlap",best,"of",2*n)
