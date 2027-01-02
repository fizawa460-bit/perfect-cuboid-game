# Strong same-layer check (N_n)': for every ORDERED pair (f,g) of legs in the same layer, f = g included, and every
# Mobius mu sending one of 4 fixed disjoint triples of O_f to a chi-label-compatible triple of O_g (exhaustive for
# >= 2n+1 = |O|-3 coincidences by pigeonhole): if mu gives >= 2n+1 chi-matched coincidences, then one single
# delta in V4 = {z, -z, 1/z, -1/z} satisfies g(mu(v)) = delta(f(v)) on >= 2n+1 of them.  Then g o mu = delta o f
# exactly (two degree-n maps agreeing at > 2n points), i.e. the pair is trivial.  A "mixed" mu would be a violation.
# Pairs with < C(2n+1,4) shared labelled 4-sets (j-filter, samelayer2.filt) are skipped for f != g.
import sys, math, numpy as np, time
sys.path.insert(0,'/tmp/gg2/fork_samelayer')
from samelayer import OCT
from load2 import load_m
from samelayer2 import dedup, filt, CHI
V4=[(0,1,2,3,4,5),(0,1,3,2,5,4),(1,0,2,3,5,4),(1,0,3,2,4,5)]
V4a=np.array(V4)
def check_pair(f,g,m,tol):
    zf,lf=f[0],f[2]; zg,lg=g[0],g[2]; cf=CHI[lf]; cg=CHI[lg]; n=len(zf); need=2*m+1
    nmu=0; nbig=0; viol=[]; best=0
    for t in range(min(4,n//3)):
        tr=[3*t,3*t+1,3*t+2]
        c0,c1,c2=[np.nonzero(cg==cf[i])[0] for i in tr]
        J=np.array([(a,b,c) for a in c0 for b in c1 for c in c2 if a!=b and b!=c and a!=c])
        if len(J)==0: continue
        z1,z2,z3=zf[tr]; w1,w2,w3=zg[J[:,0]],zg[J[:,1]],zg[J[:,2]]
        ln=(zf-z1)*(z2-z3); ld=(zf-z3)*(z2-z1)
        gn=(zg[None,:]-w1[:,None])*(w2-w3)[:,None]; gd=(zg[None,:]-w3[:,None])*(w2-w1)[:,None]
        A1=ln[None,:,None]; A2=ld[None,:,None]; B1=gn[:,None,:]; B2=gd[:,None,:]
        Dm=np.abs(A1*B2-A2*B1)/np.sqrt((np.abs(A1)**2+np.abs(A2)**2)*(np.abs(B1)**2+np.abs(B2)**2))
        Dm[:,(cf[:,None]!=cg[None,:])]=9
        am=Dm.argmin(axis=2); ok=Dm.min(axis=2)<tol      # (J,n)
        cnt=ok.sum(axis=1); nmu+=len(J); best=max(best,int(cnt.max()))
        for q in np.nonzero(cnt>=need)[0]:
            nbig+=1
            v=np.nonzero(ok[q])[0]; bf=lf[v]; bg=lg[am[q,v]]
            per=[int((V4a[d][bf]==bg).sum()) for d in range(4)]
            if max(per)<need: viol.append((t,tuple(J[q]),int(cnt[q]),per))
    return nmu,nbig,viol,best
if __name__=='__main__':
    tol=1e-6; jtol=1e-6
    for m in [int(x) for x in sys.argv[1].split(',')]:
        t0=time.time(); layers,nd=load_m(m,OCT); thr=math.comb(2*m+1,4)
        T=dict(self=0,pairs_checked=0,pairs_skipped=0,mu=0,big=0,viol=0)
        for tt in sorted(layers,key=lambda t:len(layers[t])):
            layer=layers[tt]
            if nd.get(tt): layer=dedup(layer)
            L=len(layer)
            if L>1:
                Mat,_=filt(layer,jtol); cand=np.argwhere(Mat>=thr); cand=[(int(a),int(b)) for a,b in cand if a!=b]
            else: cand=[]
            todo=[(a,a) for a in range(L)]+cand
            T['pairs_skipped']+=L*(L-1)-len(cand)
            lv=0; lb=0
            for a,b in todo:
                nmu,nbig,viol,best=check_pair(layer[a],layer[b],m,tol)
                T['mu']+=nmu; T['big']+=nbig; lb+=nbig
                if a==b: T['self']+=1
                else: T['pairs_checked']+=1
                if viol: lv+=len(viol); print('VIOLATION',tt,a,b,viol[:3],flush=True)
            T['viol']+=lv
            print(f'   L={L:5d} ordered pairs checked {len(cand):6d} (+{L} self), mu with >= {2*m+1} matches: {lb}, violations {lv}   {tt}',flush=True)
        print(f'== n={m}: {T}  {time.time()-t0:.0f}s',flush=True)
