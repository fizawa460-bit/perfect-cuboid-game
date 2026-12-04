import pickle,glob,itertools,os,sys
from fractions import Fraction
import numpy as np
n=int(sys.argv[1]); d=sys.argv[2]
# octahedral rotation group on 6 points, antipodal pairs (0,1),(2,3),(4,5)
pairs=[(0,1),(2,3),(4,5)]
# generate as signed permutations of 3 axes with det +1
G=set()
for perm in itertools.permutations(range(3)):
    for sg in itertools.product([1,-1],repeat=3):
        # det
        P=np.zeros((3,3),int)
        for i in range(3): P[perm[i],i]=sg[i]
        if round(np.linalg.det(P))!=1: continue
        # action on points: point (axis a, sign s) index 2a+(0 if s=+1 else 1)
        m=[0]*6
        for a in range(3):
            for k,s in enumerate((1,-1)):
                v=np.zeros(3,int); v[a]=s; w=P@v
                b=int(np.nonzero(w)[0][0]); sw=w[b]
                m[2*a+k]=2*b+(0 if sw==1 else 1)
        G.add(tuple(m))
assert len(G)==24
tot=Fraction(0); nfiles=0; ncov=0; wrep=Fraction(0)
for f in sorted(glob.glob(f'{d}/L5_{n}_*.pkl')):
    prof=tuple(int(c) for c in os.path.basename(f)[len(f'L5_{n}_'):-4])
    orb={tuple(prof[g.index(i)] if False else 0 for i in range(6)) for g in []}
    orb=set()
    for g in G:
        t=[0]*6
        for i in range(6): t[g[i]]=prof[i]
        orb.add(tuple(t))
    D=pickle.load(open(f,'rb'))
    aut=D['aut']
    w=sum(Fraction(1,int(a)) for a in aut)
    tot+=w*len(orb); wrep+=w; nfiles+=1; ncov+=len(aut)
    print(os.path.basename(f),len(aut),w,len(orb),flush=True)
    del D
print("files",nfiles,"covers",ncov,"weighted reps",wrep,"all images",tot)
