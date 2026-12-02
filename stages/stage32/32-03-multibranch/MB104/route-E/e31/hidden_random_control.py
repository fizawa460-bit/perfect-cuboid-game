import numpy as np, itertools
rng=np.random.default_rng(1)
def mob3(a,b):
    def mm(z1,z2,z3): return np.array([[z2-z3,-z1*(z2-z3)],[z2-z1,-z3*(z2-z1)]])
    return np.linalg.inv(mm(*b))@mm(*a)
tot=0; exact=0
for trial in range(200):
    A=rng.normal(size=3)+1j*rng.normal(size=3); Bz=rng.normal(size=3)+1j*rng.normal(size=3); lam=rng.normal()+1j*rng.normal()
    P=np.concatenate([A,Bz]); typ=np.array([0,0,0,1,1,1])
    def dp(c,t):
        if t==0: return abs(lam*np.prod([c-a for a in A if abs(a-c)>1e-12])/np.prod(c-Bz))
        return abs(np.prod([c-b for b in Bz if abs(b-c)>1e-12])/(lam*np.prod(c-A)))
    N=np.array([dp(c,t) for c,t in zip(P,typ)])
    for src in itertools.combinations(range(6),3):
        for tg in itertools.permutations(range(6),3):
            if tg==src: continue
            M=mob3(P[list(src)],P[list(tg)]); M=M/np.sqrt(np.linalg.det(M))
            s=[N[tg[k]]*abs(1/(M[1,0]*P[src[k]]+M[1,1])**2)/N[src[k]] for k in range(3)]
            tot+=1; exact+= max(abs(np.log(s)))<1e-8
print('random p: maps',tot,'with s=1 at all 3:',exact)
