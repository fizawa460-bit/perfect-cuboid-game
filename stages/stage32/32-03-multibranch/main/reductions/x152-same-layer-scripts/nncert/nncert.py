# Rigorous check of (N_n)' on the certified legs (see fork_nncert.md).
# For every layer S_t (representative tuples), every ordered pair (f,g) in S_t (f=g included) and every Mobius mu
# with >= 2n+1 chi-matched coincidences:  one delta in V4 accounts for all of them.
# Exhaustive: 4 disjoint triples T_0..T_3 of O_f (pigeonhole, |O|=2n+4), mu determined by T_t -> J (ordered,
# chi-compatible).  mu(v)=w  <=>  lam(T_t; v) = lam(J; w) with lam(a,b,c;x)=(x-a)(b-c)/((x-c)(b-a)).
# All lam are rigorous disks (float64 midpoint-radius, rounding bounded as in fork_gap624/disk.py).
# Join on grid cells (two charts |lam|<=1 / |1/lam|<=1): every true coincidence shares a cell.  Candidate pairs
# are kept unless certified disjoint.  Per (f,t,g,J): P = triple pairs + candidate pairs (upper bound of the
# true coincidence set).  If #distinct v in P >= 2n+1, require a single delta consistent with every pair of P.
import sys, math, time, itertools, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_nncert')
from loadall import load
u=2.0**-52; SAFE=1+1e-13; TINY=1e-300
CHI=np.array([0,0,1,1,2,2])
V4=np.array([(0,1,2,3,4,5),(0,1,3,2,5,4),(1,0,2,3,5,4),(1,0,3,2,4,5)])
def dsub(ac,ar,bc,br):
    c=ac-bc; return c,(ar+br+u*np.abs(c))*SAFE+TINY
def dmul(ac,ar,bc,br):
    c=ac*bc; A=np.abs(ac); B=np.abs(bc)
    return c,(A*br+ar*B+ar*br+4*u*A*B)*SAFE+TINY
def ddiv(ac,ar,bc,br):
    # a/b; returns (c, r, ok) with ok = b-disk certified not to contain 0
    B=np.abs(bc); ok=B>br*(1+1e-12)
    den=np.where(ok,B*B-br*br,1.0); c=np.conj(bc)/den
    denlo=np.where(ok,B*B*(1-8*u)-br*br*(1+8*u),1.0)
    ok&=denlo>0
    ic=c; ir=(np.where(ok,br/np.where(ok,denlo,1.0),np.inf)+16*u*np.abs(c))*SAFE+TINY
    qc,qr=dmul(ac,ar,ic,ir)
    return qc,qr,ok
def choose_triples(lab):
    # 4 disjoint triples, chosen by chi-class so that sum_t (#compatible ordered J) is small
    cls=CHI[lab]; sz=[int((cls==k).sum()) for k in range(3)]
    pats=[p for p in itertools.product(range(3),repeat=3)]
    def cost(p):
        used=[0,0,0]; c=1
        for k in p: c*=max(sz[k]-used[k],0); used[k]+=1
        return c
    best=None
    for combo in itertools.combinations_with_replacement(range(len(pats)),4):
        use=[0,0,0]
        for q in combo:
            for k in pats[q]: use[k]+=1
        if any(use[k]>sz[k] for k in range(3)): continue
        cst=sum(cost(pats[q]) for q in combo)
        if best is None or cst<best[0]: best=(cst,[pats[q] for q in combo])
    return best[1]
def leg_triples(lab,patterns):
    cls=CHI[lab]; pool={k:list(np.nonzero(cls==k)[0]) for k in range(3)}; out=[]
    for p in patterns:
        out.append([pool[k].pop(0) for k in p])
    return out
def compat_J(lab,pat):
    cls=CHI[lab]; cand=[np.nonzero(cls==k)[0] for k in pat]
    J=np.array([(a,b,c) for a in cand[0] for b in cand[1] for c in cand[2] if a!=b and b!=c and a!=c],dtype=np.int64)
    return J
def lam_rows(z,r,J):
    # disks of lam(z[J0],z[J1],z[J2]; z[w]) for all w, shape (|J|,N)
    a=J[:,0];b=J[:,1];c=J[:,2]
    xa=dsub(z[None,:],r[None,:],z[a][:,None],r[a][:,None])
    bc=dsub(z[b],r[b],z[c],r[c]); bc=(bc[0][:,None],bc[1][:,None])
    xc=dsub(z[None,:],r[None,:],z[c][:,None],r[c][:,None])
    ba=dsub(z[b],r[b],z[a],r[a]); ba=(ba[0][:,None],ba[1][:,None])
    Nc,Nr=dmul(xa[0],xa[1],bc[0],bc[1]); Dc,Dr=dmul(xc[0],xc[1],ba[0],ba[1])
    Ac,Ar,Aok=ddiv(Nc,Nr,Dc,Dr); Bc,Br,Bok=ddiv(Dc,Dr,Nc,Nr)
    return (Ac,Ar,Aok),(Bc,Br,Bok)
def cells(c,r,h):
    # all grid cells (ix,iy) meeting the disk; returns list of (rowidx, key)
    x=c.real; y=c.imag
    lx=np.floor((x-r)/h-1e-6).astype(np.int64); hx=np.floor((x+r)/h+1e-6).astype(np.int64)
    ly=np.floor((y-r)/h-1e-6).astype(np.int64); hy=np.floor((y+r)/h+1e-6).astype(np.int64)
    nx=hx-lx+1; ny=hy-ly+1; tot=nx*ny
    idx=np.repeat(np.arange(len(c)),tot)
    off=np.arange(tot.sum())-np.repeat(np.cumsum(tot)-tot,tot)
    ix=lx[idx]+off%nx[idx]; iy=ly[idx]+off//nx[idx]
    OFF=1<<31
    key=(ix+OFF)*(1<<32)+(iy+OFF)
    return idx,key
def run_layer(layer,n,h,log):
    L=len(layer); need=2*n+1
    labs=[x[2] for x in layer]
    pats=choose_triples(labs[0])
    stats=dict(L=L,rows=0,bad=0,maxr=0.0,multicell=0,joinpairs=0,groups=0,big=0,viol=0,incon=0)
    incon=[]
    for t,pat in enumerate(pats):
        # entries: for every g, every compatible J, every w
        Eg=[];EJ=[];Ew=[];Ecl=[];Ec=[];Er=[];Ech=[];Eq=[]   # Eq: is query row (J == T_t of g)
        Jlist=[]; Tidx=[]
        for gi,(z,r,lab) in enumerate(layer):
            J=compat_J(lab,pat); T=leg_triples(lab,pats)[t]
            qj=np.nonzero((J[:,0]==T[0])&(J[:,1]==T[1])&(J[:,2]==T[2]))[0]; assert len(qj)==1
            Jlist.append(J); Tidx.append(int(qj[0]))
            (Ac,Ar,Aok),(Bc,Br,Bok)=lam_rows(z,r,J)
            N=len(z); inJ=np.zeros((len(J),N),bool); inJ[np.arange(len(J))[:,None],J]=True
            for ch,(cc,rr,ok) in enumerate(((Ac,Ar,Aok),(Bc,Br,Bok))):
                sel=ok&(~inJ)&((np.abs(cc)-rr)<=1.0)
                ji,wi=np.nonzero(sel)
                Eg.append(np.full(len(ji),gi)); EJ.append(ji); Ew.append(wi); Ecl.append(CHI[lab][wi])
                Ec.append(cc[ji,wi]); Er.append(rr[ji,wi]); Ech.append(np.full(len(ji),ch)); Eq.append(ji==qj[0])
            # bad rows: w not in J and accepted by neither chart
            # a row is bad if its true value might lie in |z|<=1 (resp. >=1) but chart A (resp. B) is not computable
            certgt1=Bok&((np.abs(Bc)+Br)<1.0)      # certified |z|>1
            certlt1=Aok&((np.abs(Ac)+Ar)<1.0)      # certified |z|<1
            badr=(((~certgt1)&(~Aok))|((~certlt1)&(~Bok)))&(~inJ)
            nb=int(badr.sum()); stats['bad']+=nb
            if nb: log(f'   BAD rows leg {gi} t {t}: {nb}')
        Eg=np.concatenate(Eg);EJ=np.concatenate(EJ);Ew=np.concatenate(Ew);Ecl=np.concatenate(Ecl)
        Ec=np.concatenate(Ec);Er=np.concatenate(Er);Ech=np.concatenate(Ech);Eq=np.concatenate(Eq)
        stats['rows']+=len(Eg); stats['maxr']=max(stats['maxr'],float(Er.max()))
        big=Er>h*20
        if big.any(): log(f'   rows with r>20h: {int(big.sum())} max r {Er.max():.3g}')
        for ch in (0,1):
            S=np.nonzero(Ech==ch)[0]
            ri,key=cells(Ec[S],Er[S],h); ri=S[ri]
            stats['multicell']+=int(len(ri)-len(S))
            o=np.argsort(key,kind='stable'); key=key[o]; ri=ri[o]
            qm=Eq[ri]; qkey=key[qm]; qri=ri[qm]
            lo=np.searchsorted(key,qkey,'left'); hi=np.searchsorted(key,qkey,'right')
            cnt=hi-lo; tot=int(cnt.sum())
            qa=np.repeat(qri,cnt); eb=ri[np.repeat(lo,cnt)+(np.arange(tot)-np.repeat(np.cumsum(cnt)-cnt,cnt))]
            # filters: same class, entry not from T_t of the same... (keep all g incl. f), overlap not excluded
            keep=(Ecl[qa]==Ecl[eb])
            qa=qa[keep]; eb=eb[keep]
            d=np.abs(Ec[qa]-Ec[eb])*(1-4*u)
            keep=~(d>(Er[qa]+Er[eb])*SAFE)
            qa=qa[keep]; eb=eb[keep]
            if ch==0: QA=qa;EB=eb
            else: QA=np.concatenate([QA,qa]); EB=np.concatenate([EB,eb])
        stats['joinpairs']+=len(QA)
        # group key: (f, g, J) ; pair (v,w)
        f=Eg[QA]; v=Ew[QA]; g=Eg[EB]; Jix=EJ[EB]; w=Ew[EB]
        maxJ=max(len(J) for J in Jlist); N=len(layer[0][0])
        gk=(f.astype(np.int64)*L+g)*maxJ+Jix
        pk=(gk*N+v)*N+w
        pk=np.unique(pk)
        gk=pk//(N*N); v=(pk//N)%N; w=pk%N
        ug,start=np.unique(gk,return_index=True)
        # distinct v per group
        vk=np.unique(gk*N+v); gv=vk//N
        ugv,cv=np.unique(gv,return_counts=True)
        stats['groups']+=len(ugv)
        sel=ugv[cv>=need-3]
        stats['big']+=len(sel)
        if len(sel)==0: continue
        pos=np.searchsorted(ug,sel)
        ends=np.append(start[1:],len(pk))
        for s,gkk in zip(pos,sel):
            a,b=start[s],ends[s]
            fi=int(gkk//(L*maxJ)); gi=int((gkk//maxJ)%L); ji=int(gkk%maxJ)
            T=leg_triples(labs[fi],pats)[t]; J=Jlist[gi][ji]
            pv=list(v[a:b])+list(T); pw=list(w[a:b])+list(J)
            lf=labs[fi][pv]; lg=labs[gi][pw]
            okd=[bool(np.all(V4[dd][lf]==lg)) for dd in range(4)]
            if not any(okd):
                stats['incon']+=1
                per=[int((V4[dd][lf]==lg).sum()) for dd in range(4)]
                incon.append((t,fi,gi,tuple(J),len(set(pv)),per))
    return stats,incon
if __name__=='__main__':
    h=float(sys.argv[2]) if len(sys.argv)>2 else 1e-7
    out=open(f'/tmp/gg2/fork_nncert/nncert_{sys.argv[1]}.log','w')
    def log(s): print(s,flush=True); out.write(s+'\n'); out.flush()
    for n in [int(x) for x in sys.argv[1].split(',')]:
        t0=time.time(); layers=load(n); tot={}
        allinc=[]
        for tt in sorted(layers,key=lambda t:len(layers[t])):
            st,inc=run_layer(layers[tt],n,h,log); allinc+=inc
            for k,vv in st.items(): tot[k]=max(tot.get(k,0),vv) if k=='maxr' else tot.get(k,0)+vv
            log(f'  n={n} {tt} {st}  {time.time()-t0:.0f}s')
            for x in inc[:5]: log(f'    INCONCLUSIVE {x}')
        log(f'== n={n} total {tot} h={h} {time.time()-t0:.0f}s')
