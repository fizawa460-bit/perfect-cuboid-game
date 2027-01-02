# Same-layer coincidence test (statement (N_n) in fork_samelayer.md):
# for every layer S_t and every two legs f != g in S_t, is there a Mobius mu with
#   #{v in O_f : mu(v) in O_g with the same pair-label chi} >= 2n+1 ?   (O = simple points, |O| = 2n+4,
#   chi: {0,inf}->0, {1,-1}->1, {i,-i}->2).
# Filter (no false negatives): such a pair shares >= C(2n+1,4) labelled 4-subsets with equal j-invariant.
# Candidates are then classified: g = gamma o f with gamma in Stab_A(t) (A = octahedral group, 24, defined over K)?
import sys, itertools, math, numpy as np, time
sys.path.insert(0,'/tmp/gg2/fork_samelayer')
from load import load_m, BV
CHI=np.array([0,0,1,1,2,2])
# ---- octahedral group as permutations of B indices ----
def mob_apply(M,z):
    a,b,c,d=M
    if not np.isfinite(z): return np.inf if c==0 else a/c
    den=c*z+d
    return np.inf if den==0 else (a*z+b)/den
def perm_of(M):
    out=[]
    for z in BV:
        w=mob_apply(M,z)
        k=[i for i,b in enumerate(BV) if (not np.isfinite(b) and not np.isfinite(w)) or (np.isfinite(b) and np.isfinite(w) and abs(w-b)<1e-9)]
        out.append(k[0])
    return tuple(out)
gens=[perm_of((1j,0,0,1)),perm_of((1,1,-1,1))]
G={tuple(range(6))}
frontier=list(G)
while frontier:
    new=[]
    for p in frontier:
        for g in gens:
            q=tuple(g[p[i]] for i in range(6))
            if q not in G: G.add(q); new.append(q)
    frontier=new
OCT=sorted(G); assert len(OCT)==24
def stab(tt): return [p for p in OCT if all(tt[p[c]]==tt[c] for c in range(6))]
# ---- j-invariant filter ----
def prep(pts):
    # random Mobius to make all finite and spread
    rng=np.random.default_rng(7)
    a=complex(rng.normal(),rng.normal())
    z=np.array([1/(p-a) if np.isfinite(p) else 0 for p in pts],complex)
    return z
def jinv_all(z,lab):
    n=len(z); S=list(itertools.combinations(range(n),4))
    idx=np.array(S)
    a,b,c,d=(z[idx[:,k]] for k in range(4))
    lam=((a-c)*(b-d))/((a-d)*(b-c))
    j=256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2)
    w=j/(1+np.abs(j))
    pat=np.sort(CHI[lab][idx],axis=1); pk=pat[:,0]*9+pat[:,1]*3+pat[:,2]+pat[:,3]*27
    return w,pk
def cooc(layer,tol):
    L=len(layer)
    W=[];P=[];LG=[]
    for i,(pts,lab) in enumerate(layer):
        w,pk=jinv_all(prep(pts),lab); W.append(w);P.append(pk);LG.append(np.full(len(w),i))
    W=np.concatenate(W);P=np.concatenate(P);LG=np.concatenate(LG)
    Mat=np.zeros((L,L),np.int32)
    o=np.lexsort((W.real,P)); W=W[o];P=P[o];LG=LG[o]
    k=1
    while True:
        if k>=len(W): break
        same=(P[k:]==P[:-k])&(np.abs(W[k:].real-W[:-k].real)<tol)
        if not same.any(): break
        close=same&(np.abs(W[k:]-W[:-k])<tol)&(LG[k:]!=LG[:-k])
        ii=np.nonzero(close)[0]
        np.add.at(Mat,(LG[ii],LG[ii+k]),1)
        k+=1
    return Mat+Mat.T, k
# ---- exact checks with triples ----
def mobius_from(z3,w3):
    def to01inf(a,b,c): return np.array([[(b-c),-a*(b-c)],[(b-a),-c*(b-a)]],complex)
    return np.linalg.inv(to01inf(*w3))@to01inf(*z3)
def best_match(zf,lf,zg,lg,tol=1e-7):
    # lf, lg: label arrays to be compared for equality; exhaustive when best >= |O|-3 (4 disjoint triples)
    n=len(zf); best=0
    for t in range(min(4,n//3)):
        tr=(3*t,3*t+1,3*t+2)
        cand=[np.nonzero(lg==lf[i])[0] for i in tr]
        for j0 in cand[0]:
            for j1 in cand[1]:
                if j1==j0: continue
                for j2 in cand[2]:
                    if j2==j0 or j2==j1: continue
                    M=mobius_from(zf[list(tr)],zg[[j0,j1,j2]])
                    img=(M[0,0]*zf+M[0,1])/(M[1,0]*zf+M[1,1])
                    D=np.abs(img[:,None]-zg[None,:])/np.sqrt((1+np.abs(img[:,None])**2)*(1+np.abs(zg[None,:])**2))
                    ok=(D<tol)&(lf[:,None]==lg[None,:])
                    c=int(ok.any(axis=1).sum())
                    if c>best: best=c
    return best
def is_sigma_copy(f,g,tt):
    zf=prep(f[0]); zg=prep(g[0])
    for p in stab(tt):
        lf=np.array([p[c] for c in f[1]])
        if best_match(zf,lf,zg,g[1])==len(zf): return p
    return None
if __name__=='__main__':
    tol=float(sys.argv[2]) if len(sys.argv)>2 else 1e-6
    for m in [int(x) for x in sys.argv[1].split(',')]:
        t0=time.time(); layers=load_m(m); thr=math.comb(2*m+1,4); nO=2*m+4
        print(f'== n={m}: layers {len(layers)}, legs {sum(len(v) for v in layers.values())}, |O|={nO}, need >= {2*m+1} coincidences -> >= {thr} of {math.comb(nO,4)} shared 4-sets; tol {tol}',flush=True)
        tot_pairs=0; tot_cand=0; tot_triv=0; tot_bad=0; maxnontriv=0
        for tt,layer in sorted(layers.items(),key=lambda x:len(x[1])):
            L=len(layer)
            if L<2: print('  ',tt,'L=1 (no pairs)'); continue
            Mat,kk=cooc(layer,tol)
            iu=np.triu_indices(L,1); cnt=Mat[iu]
            cand=[(int(a),int(b)) for a,b,c in zip(iu[0],iu[1],cnt) if c>=thr]
            triv=0; bad=[]
            for a,b in cand:
                p=is_sigma_copy(layer[a],layer[b],tt)
                if p is not None: triv+=1
                else: bad.append((a,b,int(Mat[a,b])))
            nont=[c for (a,b),c in zip(zip(iu[0],iu[1]),cnt) if (int(a),int(b)) not in set(cand)]
            mx=max(nont) if nont else 0; maxnontriv=max(maxnontriv,mx)
            tot_pairs+=len(cnt); tot_cand+=len(cand); tot_triv+=triv; tot_bad+=len(bad)
            print(f'   L={L:5d} |Stab|={len(stab(tt)):2d} pairs={len(cnt):8d} cand={len(cand):6d} sigma-copies={triv:6d} NONTRIVIAL={len(bad)} max shared(non-cand)={mx} window={kk}  {tt}',flush=True)
            for x in bad[:10]: print('      nontrivial candidate',x)
        print(f'== n={m}: pairs {tot_pairs}, candidates {tot_cand}, sigma-copies {tot_triv}, nontrivial {tot_bad}, max shared 4-sets among non-candidates {maxnontriv} (thr {thr}); {time.time()-t0:.0f}s',flush=True)
