import numpy as np, pickle
from prog import score
Bh=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
out=[]
for A,B in [(0,1),(0,2)]:   # antipodal (0,inf) and adjacent (0,1): the two OCT-orbits of ordered pairs
    M=np.array([[Bh[A][1],-Bh[A][0]],[Bh[B][1],-Bh[B][0]]],complex)
    S=[]
    for c in range(6):
        if c in (A,B): continue
        w=(M[0]@np.array(Bh[c]))/(M[1]@np.array(Bh[c]))
        r=np.sqrt(w+0j); S+=[r,-r]
    s,info=score(S,2); out.append(s); print('m2 pair',A,B,'score',s)
