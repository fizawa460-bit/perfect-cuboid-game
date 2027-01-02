# Exactness of near-N(V4) survivors via Krawczyk uniqueness (no fingerprints, no Aut counting).
# For a leg (A,B,C) and an octahedral involution nu outside V4 (nu-bar permutes inf,2,-2 by pi):
#   h := the exact Mobius with h(p_X)=p_{pi(X)}, X in {A,B,C}.  Disk arithmetic gives the permutation 'perm'
#   of all special points under h and the label map sigma.  Then F''' = sigma^{-1}∘F∘h∘k^{-1} (k fixes the
#   normalisation) is an exact solution of the same square system whose enclosure lies in a box on which
#   Krawczyk proves uniqueness => F''' = F => h is an exact twisted symmetry => nu-bar = L h L^{-1} exactly
#   preserves the 2m+4 simple points => nu(O)=O exactly => every survivor classified as nu equals nu.
import sys, pickle, itertools, numpy as np
sys.path.insert(0,'/tmp/gg2/fork_gap624')
m=int(sys.argv[1]); TAG=sys.argv[2]
src=open('/tmp/gg2/fork_gap624/cert.py').read().split('# ---- main loop ----')[0]
sys.argv=['cert.py',str(m)]
g={}; exec(compile(src,'cert_part','exec'),g)
D=g['D']; stack=g['stack']; disjoint=g['disjoint']
Ctab=[[0,1,0,0,0,0,0,-1],[0,0,1,0,-1,0,0,0],[0,.70710678118654757,0,.70710678118654757,0,.70710678118654757,0,-.70710678118654757],
[0,.70710678118654746,.70710678118654746,0,-.70710678118654746,0,0,-.70710678118654746],[0,0,.70710678118654746,.70710678118654746,-.70710678118654746,.70710678118654746,0,0],
[0,.70710678118654757,0,-.70710678118654757,0,-.70710678118654757,0,-.70710678118654757],[0,0,.70710678118654746,-.70710678118654746,-.70710678118654746,-.70710678118654746,0,0],
[0,0,0,1,0,1,0,0],[0,.70710678118654746,-.70710678118654746,0,.70710678118654746,0,0,-.70710678118654746]]
Cm=[np.array([[r[0]+1j*r[1],r[2]+1j*r[3]],[r[4]+1j*r[5],r[6]+1j*r[7]]]) for r in Ctab]
def nubar_perm(M):
    out=[]
    for z in (0,1,1j):
        den=M[1,0]*z+M[1,1]
        v=np.inf if abs(den)<1e-12 else (M[0,0]*z+M[0,1])/den
        if v==np.inf or abs(v)<1e-12: out.append(0); continue
        w=v*v+1/(v*v); out.append(1 if abs(w-2)<1e-9 else (2 if abs(w+2)<1e-9 else -9))
    assert -9 not in out and sorted(out)==[0,1,2]; return tuple(out)
PI=[nubar_perm(M) for M in Cm]
# needed legs
need={}
for line in open(f'/tmp/gg2/fork_gap624c_data/surv6_{TAG}.txt'):
    f=line.split()
    if f[0]=='L':
        cv,A,B,C,mask=map(int,f[1:6]); need.setdefault(cv,[]).append((A,B,C,mask))
def Tp(a,b,c,t): return ((t-a)*(c-b))/((t-b)*(c-a))
def Tinv(a,b,c,l): return (a*(c-b)-l*(b*(c-a)))/((c-b)-l*(c-a))
def mob(p,q,t): return Tinv(q[0],q[1],q[2],Tp(p[0],p[1],p[2],t))

import numpy as _np
_Bval=[0,None,1,-1,1j,-1j]   # label -> value (None = inf), same order as Bh
def _mobvals(p,q):
    def M(a):
        def col(z): return _np.array([z,1],complex) if z is not None else _np.array([1,0],complex)
        A=_np.array([col(z) for z in a]).T
        lam=_np.linalg.solve(A[:,:2],A[:,2]); T=A[:,:2]*lam
        return _np.linalg.inv(T)
    return _np.linalg.inv(M(q))@M(p)
def _is_rot(sig):
    labs=sorted(sig)
    if sorted(sig.values())!=list(range(6)): return False
    N=_mobvals([_Bval[a] for a in labs[:3]],[_Bval[sig[a]] for a in labs[:3]])
    for a in labs[3:]:
        z=_Bval[a]; v=N@(_np.array([z,1],complex) if z is not None else _np.array([1,0],complex))
        t=_Bval[sig[a]]
        if t is None:
            if abs(v[1])>1e-9*abs(v[0]): return False
        else:
            if abs(v[1])<1e-12 or abs(v[0]/v[1]-t)>1e-9: return False
    return True
SIGSTAT=[0,0]
IDSTAT=[0,0]

Bv=[(0,1),(1,0),(1,1),(-1,1),(1j,1),(-1j,1)]
stats=dict(legnu=0,legnu_ok=0,perms=0,perms_ok=0); bad=[]
cx=open('/tmp/gg2/fork_gap624b/certx.py').read().split("if __name__=='__main__':")[0]
_sa=sys.argv; sys.argv=['certx.py','6','0']; HX={}; exec(compile(cx,'certx_part','exec'),HX); sys.argv=_sa
CD=pickle.load(open(f'/tmp/gg2/fork_gap624c_data/cert_{TAG}.pkl','rb'))
for ci,k in enumerate(CD['reps']):
        rec=CD['recs'][k]
        if ci not in need: continue
        pts=[(c,kk,z) for c,kk,z in zip(rec['lab'],rec['mult'],rec['c'])]
        S=g['Sys'](pts); x=g['newton'](S,g['initial'](S))
        ok=False
        for rr in (1e-14,3e-14,1e-13,1e-12,1e-11,1e-10):
            rho=np.full(S.n,rr); ok,q=g['krawczyk'](S,x,rho)
            if ok: break
        MP=False
        import os
        if ci in [int(v) for v in os.environ.get('FORCEMP','').split(',') if v]: ok=False
        if not ok:
            # multiprecision fallback (certx): tight enclosure rho=1e-40, uniqueness boxes via fixed-point Krawczyk
            okx,qx,xx,fm,cond,SX=HX['certify'](S,x,1e-40); assert okx
            Ppx,_=SX.unpack([HX['X'](a.re,a.im,1e-40) for a in xx])
            cdx=[p.err_to_double() for p in Ppx]
            Pdmp=D(np.array([c for c,_ in cdx]),np.array([r for _,r in cdx])); MP=True
            xc=np.array([complex(a.c()) for a in xx])
        # same cover as the certified rep: rep's point disks meet the unique-solution box (both are exact covers
        # in the same normalisation; the box contains exactly one solution)
        Pd0,_=S.unpack(D(x,rho)) if not MP else (None,None)
        if not MP:
            Pd0=stack(Pd0); assert np.all(np.abs(Pd0.c-rec['c'])<=Pd0.r+rec['r'])
        # AUDIT identity check: the certified rep (disks rec) transported to S's normalisation (exact Mobius k' sending the
        # rep's fixed-point disks to S's exact constants = rec centres) must lie in a box around the Newton solution on which
        # Krawczyk proves uniqueness. Then the Newton solution IS the rep (same cover, same normalisation).
        Pold=[D(complex(rec['c'][i]),float(rec['r'][i])) for i in range(len(pts))]
        fxs=S.fix; tgt=[D(complex(pts[f][2]),0.0) for f in fxs]; multo=[k for _,k,_ in pts]; labo=[c for c,_,_ in pts]
        qo=[tgt[fxs.index(i)] if i in fxs else mob([Pold[f] for f in fxs],tgt,Pold[i]) for i in range(len(pts))]
        sso=lambda cc: sum((qo[i]*float(multo[i]) for i in range(len(pts)) if labo[i]==cc), D(0.0,0.0))
        o0,o1,o2=sso(0),sso(1),sso(2); l1o=(o2-o0)/(o1-o2)
        lvo=[l1o]+[l1o*Bv[cc][0]+Bv[cc][1] for cc in (2,3,4,5)]
        Xo=stack([qo[i] for i in S.free]+lvo)
        idok=False
        for rr3 in (1e-13,1e-12,1e-11,1e-10,1e-9,1e-8):
            xref3=xc if MP else x
            if not np.all(np.abs(Xo.c-xref3)+Xo.r < rr3*(1-1e-9)): continue
            if MP:
                fX3=SX.F(xx); Jc3=np.array([[ee.c() for ee in row] for row in SX.J(xx)]); Rm3=HX['Rx'](np.linalg.inv(Jc3))
                ok3,_=HX['kraw'](SX,xx,fX3,Rm3,rr3)
            else:
                ok3,_=g['krawczyk'](S,x,np.full(S.n,rr3))
            if ok3: idok=rr3; break
        IDSTAT[0]+=1
        if not idok: IDSTAT[1]+=1; print('IDENTITY NOT PROVEN for rep',ci,flush=True)
        if MP: Pd=Pdmp
        else: Pd,lam=S.unpack(D(x,rho)); Pd=stack(Pd)
        n=len(pts)
        labs=[c for c,k,_ in pts]; mult=[k for c,k,_ in pts]
        simp=[i for i,k in enumerate(mult) if k==1]
        permres={}
        for (A,B,C,mask) in need[ci]:
            abc=[simp[A],simp[B],simp[C]]
            for cl in range(9):
                if not (mask>>cl)&1: continue
                stats['legnu']+=1
                pi=PI[cl]; im=[abc[pi[t]] for t in range(3)]
                # permutation under h
                perm=[]; okp=True
                for i in range(n):
                    if i in abc: perm.append(im[abc.index(i)]); continue
                    v=mob([Pd[a] for a in abc],[Pd[a] for a in im],Pd[i])
                    hit=[j for j in range(n) if not disjoint(v,Pd[j])]
                    if len(hit)!=1: okp=False; break
                    perm.append(hit[0])
                if okp and sorted(perm)!=list(range(n)): okp=False
                sig={}
                if okp:
                    for i in range(n):
                        if mult[perm[i]]!=mult[i]: okp=False
                        if sig.setdefault(labs[i],labs[perm[i]])!=labs[perm[i]]: okp=False
                if okp:
                    SIGSTAT[0]+=1
                    if not _is_rot(sig): SIGSTAT[1]+=1; okp=False
                key=tuple(perm) if okp else None
                if key is None: bad.append((ci,A,B,C,cl,'perm')); continue
                if key not in permres:
                    stats['perms']+=1
                    # F''' point enclosures: r_i = h^{-1}(p_perm(i)); h^{-1}: p_im -> p_abc
                    r=[Pd[i] if i in abc else mob([Pd[a] for a in im],[Pd[a] for a in abc],Pd[perm[i]]) for i in range(n)]
                    fx=S.fix
                    qd=[Pd[i] if i in fx else mob([r[f] for f in fx],[Pd[f] for f in fx],r[i]) for i in range(n)]
                    # lambdas: lam1=(s2-s0)/(s1-s2), lam_c = v1 + v0*lam1
                    ssum=lambda cc: sum((qd[i]*float(mult[i]) for i in range(n) if labs[i]==cc), D(0.0,0.0))
                    s0,s1,s2=ssum(0),ssum(1),ssum(2)
                    lam1=(s2-s0)/(s1-s2)
                    lamv=[lam1]+[lam1*Bv[cc][0]+Bv[cc][1] for cc in (2,3,4,5)]
                    Xq=stack([qd[i] for i in S.free]+lamv)
                    res=False
                    for rr2 in (1e-11,1e-10,1e-9,1e-8,1e-7,1e-6):
                        xref=xc if MP else x
                        inside=np.all(np.abs(Xq.c-xref)+Xq.r < rr2*(1-1e-9))
                        if not inside: continue
                        if MP:
                            fX=SX.F(xx); Jc=np.array([[ee.c() for ee in row] for row in SX.J(xx)]); Rm=HX['Rx'](np.linalg.inv(Jc))
                            okk,qq=HX['kraw'](SX,xx,fX,Rm,rr2)
                        else:
                            okk,qq=g['krawczyk'](S,x,np.full(S.n,rr2))
                        if okk: res=(rr2,float(qq)); break
                    permres[key]=res
                    if res: stats['perms_ok']+=1
                if permres[key]: stats['legnu_ok']+=1
                else: bad.append((ci,A,B,C,cl,'kraw'))
        print('cover',ci,{k:v for k,v in list(permres.items())[:0]},len(permres),'perms', 'all ok' if all(permres.values()) else 'FAIL',flush=True)
print(stats); print('bad',bad[:10],len(bad)); print('sigma checked',SIGSTAT[0],'non-rotation',SIGSTAT[1]); print('identity checked',IDSTAT[0],'not proven',IDSTAT[1])
