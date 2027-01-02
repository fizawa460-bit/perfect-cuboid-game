# Same-layer test (N_n) with certified leg data.  See fork_samelayer.md.
import sys, itertools, math, numpy as np, time
sys.path.insert(0,'/tmp/gg2/fork_samelayer')
from samelayer import OCT, stab, mobius_from
from load2 import load_m, CONJ
CHI=np.array([0,0,1,1,2,2])
def chordal(a,b): return np.abs(a-b)/np.sqrt((1+np.abs(a)**2)*(1+np.abs(b)**2))
def best_match(zf,lf,zg,lg,tol):
    n=len(zf); best=0; bestmu=None
    for t in range(min(4,n//3)):
        tr=[3*t,3*t+1,3*t+2]
        cand=[np.nonzero(lg==lf[i])[0] for i in tr]
        for j0 in cand[0]:
            for j1 in cand[1]:
                if j1==j0: continue
                for j2 in cand[2]:
                    if j2==j0 or j2==j1: continue
                    M=mobius_from(zf[tr],zg[[j0,j1,j2]])
                    img=(M[0,0]*zf+M[0,1])/(M[1,0]*zf+M[1,1])
                    Dm=chordal(img[:,None],zg[None,:]); Dm[lf[:,None]!=lg[None,:]]=9
                    c=int((Dm.min(axis=1)<tol).sum())
                    if c>best: best=c
    return best
def same_cover(f,g,tol=1e-6):
    return len(f[0])==len(g[0]) and best_match(f[0],f[2],g[0],g[2],tol)==len(f[0])
def dedup(L):
    out=[]
    for f in L:
        if not any(same_cover(f,g) for g in out): out.append(f)
    return out
def jw(z,lab):
    n=len(z); idx=np.array(list(itertools.combinations(range(n),4)))
    a,b,c,d=(z[idx[:,k]] for k in range(4))
    lam=((a-c)*(b-d))/((a-d)*(b-c))
    j=256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2)
    w=j/(1+np.abs(j))
    pat=np.sort(CHI[lab][idx],axis=1); pk=pat[:,0]+pat[:,1]*3+pat[:,2]*9+pat[:,3]*27
    return w,pk
def filt(layer,tol):
    L=len(layer); W=[];P=[];LG=[];E=[]
    off=0
    for i,(c,r,lab) in enumerate(layer):
        w,pk=jw(c,lab); W.append(w);P.append(pk);LG.append(np.full(len(w),i));E.append(off+np.arange(len(w))); off+=len(w)
    W=np.concatenate(W);P=np.concatenate(P);LG=np.concatenate(LG);E=np.concatenate(E)
    o=np.lexsort((W.real,P)); W=W[o];P=P[o];LG=LG[o];E=E[o]
    rec_e=[];rec_l=[]
    k=1
    while k<len(W):
        same=(P[k:]==P[:-k])&(np.abs(W[k:].real-W[:-k].real)<tol)
        if not same.any(): break
        close=same&(np.abs(W[k:]-W[:-k])<tol)&(LG[k:]!=LG[:-k])
        ii=np.nonzero(close)[0]
        rec_e.append(E[ii]);rec_l.append(LG[ii+k]); rec_e.append(E[ii+k]);rec_l.append(LG[ii])
        k+=1
    Mat=np.zeros((L,L),np.int32)
    if rec_e:
        re_=np.concatenate(rec_e); rl=np.concatenate(rec_l)
        key=np.unique(re_.astype(np.int64)*L+rl)
        ent=key//L; oth=key%L
        own=np.empty(off,np.int64)
        for i in range(L): pass
        sizes=[len(x) for x in [None]] if False else None
        nper=off//L
        own=ent//nper
        np.add.at(Mat,(own,oth),1)
    return np.minimum(Mat,Mat.T),k
if __name__=='__main__':
    tol=float(sys.argv[2]) if len(sys.argv)>2 else 1e-6
    vtol=float(sys.argv[3]) if len(sys.argv)>3 else 1e-6
    for m in [int(x) for x in sys.argv[1].split(',')]:
        t0=time.time(); layers,nd=load_m(m,OCT); thr=math.comb(2*m+1,4); nO=2*m+4
        tot=dict(pairs=0,cand=0,sigma=0,conjrel=0,nontriv=0); mxn=0; mxver=0
        for tt in sorted(layers,key=lambda t:len(layers[t])):
            layer=layers[tt]
            if nd.get(tt): layer=dedup(layer); layers[tt]=layer
        print(f'== n={m}: layers {len(layers)}, legs {sum(len(v) for v in layers.values())}, |O|={nO}, need >= {2*m+1} -> >= {thr} of {math.comb(nO,4)} 4-sets; jtol {tol}, vtol {vtol}',flush=True)
        for tt in sorted(layers,key=lambda t:len(layers[t])):
            layer=layers[tt]; L=len(layer)
            if L<2: print('   L=1',tt); continue
            Mat,kk=filt(layer,tol); iu=np.triu_indices(L,1); cnt=Mat[iu]
            candidx=np.nonzero(cnt>=thr)[0]
            sig=0; cj=0; bad=[]; verbest=0
            S24=stab(tt)
            for q in candidx:
                a,b=int(iu[0][q]),int(iu[1][q]); f,g=layer[a],layer[b]
                hit=None
                for p in S24:
                    lf=np.array([p[x] for x in f[2]])
                    if best_match(f[0],lf,g[0],g[2],vtol)==nO: hit=p; break
                if hit is not None: sig+=1; continue
                bm=best_match(f[0],CHI[f[2]],g[0],CHI[g[2]],vtol); verbest=max(verbest,bm)
                if bm>=2*m+1: bad.append((a,b,int(cnt[q]),bm))
            non=cnt[cnt<thr]; mx=int(non.max()) if len(non) else 0; mxn=max(mxn,mx); mxver=max(mxver,verbest)
            tot['pairs']+=len(cnt); tot['cand']+=len(candidx); tot['sigma']+=sig; tot['nontriv']+=len(bad)
            print(f'   L={L:5d} |Stab24|={len(S24):2d} pairs={len(cnt):8d} cand={len(candidx):5d} sigma-copies={sig:5d} cand-not-sigma-maxcoinc={verbest:2d} NONTRIVIAL(>= {2*m+1})={len(bad)} max-shared(non-cand)={mx}  {tt}',flush=True)
            for x in bad[:10]: print('      NONTRIVIAL',x,flush=True)
        print(f'== n={m}: {tot}; max shared 4-sets among non-candidates {mxn} (thr {thr}); max coincidences among non-sigma candidates {mxver}; {time.time()-t0:.0f}s',flush=True)
