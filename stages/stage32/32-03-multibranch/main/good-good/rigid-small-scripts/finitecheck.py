# Robust closure: dedupe matrices up to sign with a tolerance (nearest-neighbour by rounded key + exact compare).
import sys,os,pickle,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from rigid3v2 import rot
def closure(gens,cap=5000,tol=1e-8):
    I=np.eye(3,dtype=complex); elems=[I]; buckets=collections.defaultdict(list)
    def key(A): return tuple(np.round(A.real,3).flatten())+tuple(np.round(A.imag,3).flatten())
    def add(A):
        for k in [key(A)]:
            for B in buckets[k]:
                if np.max(np.abs(A-B))<tol: return False
        buckets[key(A)].append(A); elems.append(A); return True
    add(I); fr=[I]
    while fr:
        nf=[]
        for A in fr:
            for g in gens:
                B=A@g
                if add(B): nf.append(B)
                if len(elems)>cap: return None
        fr=nf
    return len(elems)
data=pickle.load(open(sys.argv[1],'rb'))
seen=set()
for name,tg,k,n,O,smin in data:
    if k!='complex' or smin<1e-8: continue
    kk=(name,tuple(round(x,4) for x in tg),tuple(np.round(np.abs(O.flatten()),6)))
    if kk in seen: continue
    seen.add(kk)
    gens=[rot(e) for e in np.eye(3)]+[rot(O[:,j]) for j in range(3)]
    print(kk[0],kk[1],'order',closure(gens),flush=True)
