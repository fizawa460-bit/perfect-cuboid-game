import sys, glob, pickle, numpy as np
sys.path.insert(0, '/tmp/g2m'); from match_g2 import *; from trivial import *
from collections import Counter
def allcovs(w, n):
    out = []
    for f in sorted(glob.glob(f'{w}/full_{n}_*.pkl')):
        base = load(f, n)
        for g in D4: out += [image(c, g) for c in base]
    return out
which=sys.argv[1]
c9 = allcovs('/tmp/g2/w9', 9); c10 = allcovs('/tmp/g2/w10', 10)
print('covers n=9', len(c9), 'n=10', len(c10), 'OCT', len(OCT), flush=True)
A,B,jc0 = (c9,c10,15) if which=='910' else (c10,c10,16)
hits,best = run(A,B,0)    # keep every W-matched (pair, mu)
nontriv=Counter(); ex=[]
seen=set()
for a,b,c,M in hits:
    if is_trivial(A[a],B[b],M): continue
    nontriv[c]+=1
    if c>=jc0: ex.append((a,b,c))
print('non-trivial W-matched (pair,mu) by chi0-common:', sorted(nontriv.items()))
print('non-trivial with chi0-common >= needed', jc0, ':', len(ex), ex[:10])
pickle.dump({'nontriv':dict(nontriv),'ex':ex}, open(f'/tmp/g2m/res2_{which}.pkl','wb'))
