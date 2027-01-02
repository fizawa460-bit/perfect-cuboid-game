# Sanity on n=8 legs: for non-octahedral involutions b with overlap 8 (the max), check
# (1) segment lemma: O \ Fix(sigma b) = full cycles + at most |E_b| runs (E_b = {x in O: bx not in O});
# (2) geometry: does b's axis pass through P (i.e. b in SU(2)-type: b = [[a,b],[-conj b, conj a]] form up to scale)?
# (3) types of sigma_i b (elliptic/parabolic/loxodromic, finite order?).
import numpy as np, collections, sys
exec(open('scan.py').read().split("\nif __name__=='__main__'")[0])
V4=[np.array([[1,0],[0,-1]],complex),np.array([[0,1],[1,0]],complex),np.array([[0,1],[-1,0]],complex)]
def norm(M): return M/np.sqrt(np.linalg.det(M)+0j)
def act(M,v): w=M@v; return w/np.linalg.norm(w)
def idx(O,v):
    d=np.abs(O[:,0]*v[1]-O[:,1]*v[0]); i=int(np.argmin(d)); return i if d[i]<1e-7 else None
def typ(M):
    M=norm(M); t=np.trace(M); 
    if abs(t.imag)<1e-9 and abs(t.real)<2-1e-9:
        th=np.arccos(t.real/2); r=th/np.pi
        from fractions import Fraction
        f=Fraction(r).limit_denominator(60)
        fin = abs(float(f)-r)<1e-9
        return 'ell',(f if fin else None)
    if abs(abs(t)-2)<1e-9 and abs(t.imag)<1e-9: return 'par',None
    return ('hyp' if abs(t.imag)<1e-9 else 'lox'),None
def through_P(M):
    # axis through P <=> M unitary up to scale (M in PSU(2))
    M=norm(M); U=M@M.conj().T; return np.allclose(U/U[0,0],np.eye(2),atol=1e-7)
L=legs(2); stats=collections.Counter(); seglem=collections.Counter()
for k in range(0,len(L),7):
    desc,O,lab=L[k]; best,h=scan(O,8)
    for ov,C in h[:6]:
        a,b,c=C; B=np.array([[a,b],[c,-a]])
        E=[i for i in range(len(O)) if idx(O,act(B,O[i])) is None]
        tp=[typ(S@B) for S in V4]
        stats[(through_P(B),tuple(t[0] for t in tp))]+=1
        for S in V4:
            G=S@B; succ={i:idx(O,act(G,O[i])) for i in range(len(O))}
            # count paths (components ending at a missing successor)
            ends=sum(1 for i in succ if succ[i] is None)
            seglem[(ends<=len(E))]+=1
print("(axis through P, types of sigma_i b):",dict(stats))
print("segment lemma #runs<=|E_b|:",dict(seglem))
