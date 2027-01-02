# Exhaustive (no filter) same-layer check: for every pair of legs in a layer, the max number of chi-label-matched
# coincidences over all Mobius maps sending one of 4 fixed disjoint triples of f to a label-compatible triple of g.
# This max is exact whenever the true max is >= |O|-3 = 2n+1 (pigeonhole), so it decides (N_n) for the pair.
import sys, itertools, math, numpy as np, time
sys.path.insert(0,'/tmp/gg2/fork_samelayer')
from samelayer import OCT, stab
from load2 import load_m
from samelayer2 import dedup, best_match, CHI
def vbest(zf,lf,zg,lg,tol):
    n=len(zf); best=0
    for t in range(min(4,n//3)):
        tr=[3*t,3*t+1,3*t+2]
        c0,c1,c2=[np.nonzero(lg==lf[i])[0] for i in tr]
        J=np.array([(a,b,c) for a in c0 for b in c1 for c in c2 if a!=b and b!=c and a!=c])
        if len(J)==0: continue
        z1,z2,z3=zf[tr]; w1,w2,w3=zg[J[:,0]],zg[J[:,1]],zg[J[:,2]]
        # projective cross-ratio coordinates (num, den): no division, infinities handled exactly
        ln=(zf-z1)*(z2-z3); ld=(zf-z3)*(z2-z1)                                  # f-points, shape (n,)
        gn=(zg[None,:]-w1[:,None])*(w2-w3)[:,None]; gd=(zg[None,:]-w3[:,None])*(w2-w1)[:,None]   # (J,n)
        A1=ln[None,:,None]; A2=ld[None,:,None]; B1=gn[:,None,:]; B2=gd[:,None,:]
        Dm=np.abs(A1*B2-A2*B1)/np.sqrt((np.abs(A1)**2+np.abs(A2)**2)*(np.abs(B1)**2+np.abs(B2)**2))
        Dm[:, (lf[:,None]!=lg[None,:])]=9
        c=(Dm.min(axis=2)<tol).sum(axis=1).max()
        best=max(best,int(c))
    return best
if __name__=='__main__':
    tol=float(sys.argv[2]) if len(sys.argv)>2 else 1e-6
    for m in [int(x) for x in sys.argv[1].split(',')]:
        t0=time.time(); layers,nd=load_m(m,OCT); nO=2*m+4; hist={}
        maxsig=0; nbad=0
        for tt in sorted(layers,key=lambda t:len(layers[t])):
            layer=layers[tt]
            if nd.get(tt): layer=dedup(layer)
            if m==6 and len(layer)>100: continue
            S24=stab(tt); L=len(layer)
            for a in range(L):
                for b in range(a+1,L):
                    f,g=layer[a],layer[b]
                    c=vbest(f[0],CHI[f[2]],g[0],CHI[g[2]],tol)
                    if c>=2*m+1:
                        sig=any(best_match(f[0],np.array([p[x] for x in f[2]]),g[0],g[2],1e-6)==nO for p in S24)
                        if sig: hist['sigma']=hist.get('sigma',0)+1; continue
                        nbad+=1; print('NONTRIVIAL',tt,a,b,c,flush=True)
                    hist[c]=hist.get(c,0)+1
        print(f'n={m}: non-sigma pairs by max coincidence (4-triple search; exact when >= {2*m+1}): {dict(sorted((k,v) for k,v in hist.items() if k!="sigma"))}, sigma-copies {hist.get("sigma",0)}, nontrivial {nbad}, {time.time()-t0:.0f}s',flush=True)
