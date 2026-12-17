# Exact per-vertex weights for identity (II): a boundary vertex b (not in Omega_r) gets
#   w''(b) = sum over maximal cyclic runs of Omega_r-neighbours (length s) of (2 - s)/2   [y units],
# (runs of different components are separated by a non-Omega position, so the sum over components is this sum).
# Shell vertex: smooth (8 positions) with a cyclic run of >= n consecutive non-Omega positions (gap lemma, n>=2).
# Floor vertex: smooth or cone (4 positions), no constraint; an all-Omega star (surrounded b) cannot occur (see md).
import itertools
from fractions import Fraction as Fr
def runs(lab):
    d=len(lab)
    if all(lab) or not any(lab): return None
    k=lab.index(False); L=lab[k:]+lab[:k]; out=[]; s=0
    for x in L+[False]:
        if x: s+=1
        elif s: out.append(s); s=0
    return out
def maxout(lab):
    d=len(lab); best=0
    for i in range(d):
        k=0
        while k<d and not lab[(i+k)%d]: k+=1
        best=max(best,k)
    return best
def w(lab): return sum(Fr(2-s,2) for s in runs(lab))
K={}
for lab in itertools.product([False,True],repeat=8):
    lab=list(lab)
    if runs(lab) is None: continue
    m=maxout(lab)
    for n in range(2,min(m,7)+1): K[n]=max(K.get(n,Fr(-99)),w(lab))
    K['f8']=max(K.get('f8',Fr(-99)),w(lab))
for lab in itertools.product([False,True],repeat=4):
    lab=list(lab)
    if runs(lab) is None: continue
    K['f4']=max(K.get('f4',Fr(-99)),w(lab))
print("shell K''_n:",{n:str(K[n]) for n in range(2,8)})
print("floor: smooth",K['f8']," cone",K['f4'],"  => K''_f =",max(K['f8'],K['f4']))
