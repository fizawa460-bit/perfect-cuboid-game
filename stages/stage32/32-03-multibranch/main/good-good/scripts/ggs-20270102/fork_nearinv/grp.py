# generate <V4, R(v,pi)> in SO(3) for the solution directions; report size (stop at 500)
import numpy as np, math
def R(v):
    v=np.array(v,float); v/=np.linalg.norm(v); return 2*np.outer(v,v)-np.eye(3)
def key(M): return tuple(np.round(M,6).ravel())
def gen(gs,cap=500):
    G={key(np.eye(3)):np.eye(3)}; fr=[np.eye(3)]
    while fr:
        nf=[]
        for A in fr:
            for g in gs:
                B=g@A; k=key(B)
                if k not in G:
                    G[k]=B; nf.append(B)
                    if len(G)>cap: return len(G)
        fr=nf
    return len(G)
V4=[R((1,0,0)),R((0,1,0))]
for name,f in [('A5-type',(1/5,1/3,2/5)),('(1/4,1/3,1/3)',(1/4,1/3,1/3))]:
    import itertools
    for perm in set(itertools.permutations(f)):
        v=[math.cos(math.pi*x) for x in perm]
        for signs in itertools.product([1,-1],repeat=2):
            w=[v[0],signs[0]*v[1],signs[1]*v[2]]
            print(name,perm,signs,gen(V4+[R(w)]))
        break
