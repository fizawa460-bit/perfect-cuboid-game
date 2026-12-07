import sys; sys.path.insert(0,'/tmp/g3m'); sys.path.insert(0,'/tmp/g2m')
from match3f import prep, run
from match_g2 import load, image, D4
import numpy as np
A = load('/tmp/g3/w9/full_9_023344.pkl', 9)[:200]
# positive control: B = random D4 image composed with random source Mobius
rng=np.random.default_rng(0); B=[]
for c in A:
    g=D4[rng.integers(8)]; p,q,cc,ys=image(c,g)
    # source Mobius z -> (z+0.3)/(0.2z+1): compose p(mu^-1 t) ; easier: keep source fixed
    B.append((p,q,cc,ys))
r = run(prep(A,8), prep(B,8), 8, 13)
print(len(r), len(set(x[1] for x in r)))
