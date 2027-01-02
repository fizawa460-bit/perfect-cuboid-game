# symfix.py: rigorous exactness of the survivors near N(V4)\V4 of the gap enumeration, = sym2.py/sym3.py plus the two
# checks asked by the audit of PR #2008:
#  (1) value side: the label map sigma induced by h (sig: labels of p_i -> labels of h(p_i)) must be realised by one of
#      the 24 Mobius maps preserving B (exactgrp.rot24, exact).  Without this, F''' = sigma^{-1} F h k^{-1} is not
#      defined and the Krawczyk argument proves nothing.  Also the source-side permutation PI of (inf,2,-2) used for
#      each class cl is recomputed exactly (exactgrp.check_nu) and compared with the floating one used before.
#  (2) identity: the cover whose symmetry is certified must be the cover whose point disks were fed to the gap
#      enumeration.  We take the gap-input enclosure (all special points), renormalise it (disk arithmetic) into the
#      normalisation of the system S solved here, add the lambdas (exact identity for solutions), and require that the
#      resulting box lies inside a box around the solution on which Krawczyk proves uniqueness.  In the multiprecision
#      branch the distance between the double copy of the centre and the exact fixed-point centre is now included.
# Argument (as before): F''' := sigma^{-1} o F o h o k^{-1} is an exact solution of the same square system; its
# enclosure Xq lies in the uniqueness box => F''' = F => g := h k^{-1} satisfies F g = sigma F and g(p_i)=p_perm(i)
# exactly; g and h agree on p_A,p_B,p_C => g = h => nu-bar = L h L^{-1} preserves the simple points => nu(O) = O.
# usage: python3 -I symfix.py DATASET     (datasets: see DATASETS below, or 'bundle:<file.json.gz>')
import sys, os, json, gzip, pickle, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import symcore as SC
from symcore import D, stack, disjoint
from fx import X, ONE
import exactgrp as EG
GG='/tmp/gg2'
DATASETS={
 'gapB3':dict(m=3,kind='spts',spts=f'{GG}/fork_gapB/spts3.pkl',surv=f'{GG}/fork_gapB/surv3.txt'),
 'gapB4':dict(m=4,kind='spts',spts=f'{GG}/fork_gapB/spts4.pkl',surv=f'{GG}/fork_gapB/surv4.txt'),
 'gapB5':dict(m=5,kind='spts',spts=f'{GG}/fork_gapB/spts5.pkl',surv=f'{GG}/fork_gapB/surv5.txt'),
 'n8ord':dict(m=2,kind='spts',spts=f'{GG}/fork_gap624/spts2.pkl',surv=f'{GG}/fork_gap624/surv2_ord.txt'),
 'n8unord':dict(m=2,kind='spts',spts=f'{GG}/fork_gap624/spts2.pkl',surv=f'{GG}/fork_gap624/surv2_unord.txt'),
 'n24small':dict(m=6,kind='spts',spts=f'{GG}/fork_gap624/spts6.pkl',surv=f'{GG}/fork_gap624/surv6_le32.txt',superseded=[4,11,28,39,45,71,75]),
 't022222':dict(m=6,kind='cert',cert=f'{GG}/fork_gap624c_data/cert_t022222.pkl',surv=f'{GG}/fork_gap624c_data/surv6_t022222.txt'),
 't112222':dict(m=6,kind='cert',cert=f'{GG}/fork_gap624c_data/cert_t112222.pkl',surv=f'{GG}/fork_gap624c_data/surv6_t112222.txt'),
}
def load(name):
    if name.startswith('bundle:'):
        B=json.load(gzip.open(name[7:],'rt'))
        covs={int(k):dict(lab=v['lab'],mult=v['mult'],c=np.array([complex(a,b) for a,b in v['c']]),r=np.array(v['r'],float)) for k,v in B['covers'].items()}
        need={int(k):[tuple(t) for t in v] for k,v in B['need'].items()}
        return B['m'],covs,need,B.get('superseded',[]),B['name']
    if name.startswith('cert:'):      # cert:<cert_tTAG.pkl>:<surv6_tTAG.txt>   (output of certall2.py + gapx)
        _,cp,sp=name.split(':'); cfg=dict(m=6,kind='cert',cert=cp,surv=sp)
    elif name.startswith('spts:'):    # spts:<m>:<spts.pkl>:<surv.txt>          (output of prep.py + gap/gapx)
        _,mm,cp,sp=name.split(':'); cfg=dict(m=int(mm),kind='spts',spts=cp,surv=sp)
    elif name.startswith('json:'):    # json:<covers.json.gz>:<surv.txt>        (bundle with all reps + a fresh gapx output)
        _,cp,sp=name.split(':'); B=json.load(gzip.open(cp,'rt')); need={}
        for line in open(sp):
            f=line.split()
            if f and f[0]=='L':
                cv,A,B_,C,mask=map(int,f[1:6]); need.setdefault(cv,[]).append((A,B_,C,mask))
        covs={ci:dict(lab=B['reps'][ci]['lab'],mult=B['reps'][ci]['mult'],c=np.array([complex(a,b) for a,b in B['reps'][ci]['c']]),r=np.array(B['reps'][ci]['r'],float)) for ci in need}
        return B['m'],covs,need,[],B['name']
    else: cfg=DATASETS[name]
    m=cfg['m']
    need={}
    for line in open(cfg['surv']):
        f=line.split()
        if f and f[0]=='L':
            cv,A,B_,C,mask=map(int,f[1:6]); need.setdefault(cv,[]).append((A,B_,C,mask))
    covs={}
    if cfg['kind']=='spts':
        sp=pickle.load(open(cfg['spts'],'rb'))
        for ci in need: o=sp[ci]; covs[ci]=dict(lab=list(o['lab']),mult=list(o['mult']),c=np.asarray(o['c']),r=np.asarray(o['r']))
    else:
        CD=pickle.load(open(cfg['cert'],'rb'))
        for ci in need: rec=CD['recs'][CD['reps'][ci]]; covs[ci]=dict(lab=list(rec['lab']),mult=list(rec['mult']),c=np.asarray(rec['c']),r=np.asarray(rec['r']))
    return m,covs,need,cfg.get('superseded',[]),name
def Tp(a,b,c,t): return ((t-a)*(c-b))/((t-b)*(c-a))
def Tinv(a,b,c,l): return (a*(c-b)-l*(b*(c-a)))/((c-b)-l*(c-a))
def mob(p,q,t): return Tinv(q[0],q[1],q[2],Tp(p[0],p[1],p[2],t))
Bv=SC.Bh
def lambdas(qd,labs,mult,n):
    ssum=lambda cc: sum((qd[i]*float(mult[i]) for i in range(n) if labs[i]==cc), D(0.0,0.0))
    s0,s1,s2=ssum(0),ssum(1),ssum(2); lam1=(s2-s0)/(s1-s2)
    return [lam1]+[lam1*Bv[cc][0]+Bv[cc][1] for cc in (2,3,4,5)]
# numerical PI exactly as in sym2/sym3 (to compare with the exact one)
Cm=[np.array([[r[0]+1j*r[1],r[2]+1j*r[3]],[r[4]+1j*r[5],r[6]+1j*r[7]]]) for r in EG.INVM]
def nubar_perm(M):
    out=[]
    for z in (0,1,1j):
        den=M[1,0]*z+M[1,1]
        v=np.inf if abs(den)<1e-12 else (M[0,0]*z+M[0,1])/den
        if v==np.inf or abs(v)<1e-12: out.append(0); continue
        w=v*v+1/(v*v); out.append(1 if abs(w-2)<1e-9 else (2 if abs(w+2)<1e-9 else -9))
    return tuple(out)
def main(name):
    t0=time.time()
    m,covs,need,superseded,name=load(name); SC.m=m
    NU=EG.check_nu(); PIx=[r['PI'] for r in NU]; PIf=[nubar_perm(M) for M in Cm]
    check1a=all(r['involution'] and r['normalises_V4'] for r in NU) and PIx==PIf and [r['cl'] for r in NU if r['in_V4']]==[0,1,7]
    ROT,_=EG.rot24(); assert len(ROT)==24
    bad=[]; per={}
    def process(ci,force_mp):
        st=dict(covers=1,ident_ok=0,ident_rev_ok=0,legnu=0,legnu_ok=0,perms=0,perms_ok=0,sig_in_rot=0,sig_not_rot=0,mp_covers=0); bad=[]
        cv=covs[ci]; lab=cv['lab']; mult=cv['mult']; n=len(lab)
        pts=[(lab[i],mult[i],complex(cv['c'][i])) for i in range(n)]
        S=SC.Sys(pts); x=SC.newton(S,SC.initial(S))
        ok=False
        for rr in (1e-14,3e-14,1e-13,1e-12,1e-11,1e-10):
            rho=np.full(S.n,rr); ok,q=SC.krawczyk(S,x,rho)
            if ok: break
        MP=(not ok) or force_mp
        if MP:
            st['mp_covers']+=1
            okx,qx,xx,fm,cond,SX=SC.certify(S,x,1e-40); assert okx
            Pp,_=SX.unpack([X(a.re,a.im,1e-40) for a in xx]); cd=[p.err_to_double() for p in Pp]
            Pd=stack([D(c,r) for c,r in cd])
            cen=[X(a.re,a.im,0.0).err_to_double() for a in xx]; xc=np.array([c for c,_ in cen]); xe=np.array([r for _,r in cen])
            def ubox(rr2):   # Krawczyk uniqueness on the box of radius rr2 around the exact centre xx
                fX=SX.F(xx); Jc=np.array([[ee.c() for ee in row] for row in SX.J(xx)]); Rm=SC.Rx(np.linalg.inv(Jc))
                return SC.kraw(SX,xx,fX,Rm,rr2)[0]
        else:
            Pd,_=S.unpack(D(x,rho)); Pd=stack(Pd); xc=x; xe=np.zeros(S.n)
            def ubox(rr2): return SC.krawczyk(S,x,np.full(S.n,rr2))[0]
        def inside_unique(Xb):
            need_=np.abs(Xb.c-xc)+Xb.r+xe
            for rr2 in (1e-13,1e-12,1e-11,1e-10,1e-9,1e-8,1e-7,1e-6):
                if np.all(need_<rr2*(1-1e-9)) and ubox(rr2): return rr2
            return None
        # ---- check (2): identity with the gap-input cover ----
        Bg=[D(complex(cv['c'][i]),float(cv['r'][i])) for i in range(n)]
        fx=S.fix; fv=[D(pts[f][2],0.0) for f in fx]
        qg=[fv[fx.index(i)] if i in fx else mob([Bg[f] for f in fx],fv,Bg[i]) for i in range(n)]
        Xg=stack([qg[i] for i in S.free]+lambdas(qg,lab,mult,n))
        idr=inside_unique(Xg)
        if idr: st['ident_ok']+=1
        else: bad.append((ci,'ident'))
        # ---- check (2b), independent of the earlier certification: the gap-input disks contain the exact special
        # points of the cover F certified here (tight multiprecision enclosure, renormalised into the gap
        # normalisation, whose three fixed points are the gap-input points of radius < 1e-200, i.e. exact values).
        if MP: SXt,xxt=SX,xx
        else:
            okx2,_,xxt,_,_,SXt=SC.certify(S,x,1e-40); assert okx2
        Pt,_=SXt.unpack([X(a.re,a.im,1e-40) for a in xxt])     # fixed-point disks (radius ~1e-40)
        fg=[i for i in range(n) if cv['r'][i]<1e-200]
        rev=False
        if len(fg)==3:
            from fractions import Fraction as Fr
            def Xex(z):     # a double of moderate size is an exact fixed-point number (P=240): checked
                t=X.of(z); assert Fr(z.real)*ONE==t.re and Fr(z.imag)*ONE==t.im; t.r=0.0; return t
            gv=[Xex(complex(cv['c'][f])) for f in fg]
            def mobX(p,q,t):
                l=((t-p[0])*(p[2]-p[1]))/((t-p[1])*(p[2]-p[0]))
                return (q[0]*(q[2]-q[1])-l*(q[1]*(q[2]-q[0])))/((q[2]-q[1])-l*(q[2]-q[0]))
            rev=True
            for i in range(n):
                if i in fg: continue
                qi=mobX([Pt[f] for f in fg],gv,Pt[i]); cg=Xex(complex(cv['c'][i]))
                dd=X(qi.re-cg.re,qi.im-cg.im,0.0).absup()+qi.r
                if not dd<float(cv["r"][i]): rev=False; break   # dd is a rigorous upper bound (absup, radii)
        if rev: st['ident_rev_ok']+=1
        else: bad.append((ci,'ident_rev'))
        simp=[i for i,k in enumerate(mult) if k==1]
        permres={}
        for (A,B_,C,mask) in need[ci]:
            abc=[simp[A],simp[B_],simp[C]]
            for cl in range(9):
                if not (mask>>cl)&1: continue
                st['legnu']+=1
                if cl in (0,1,7): bad.append((ci,A,B_,C,cl,'V4 class in mask')); continue
                pi=PIx[cl]; im=[abc[pi[t]] for t in range(3)]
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
                        if sig.setdefault(lab[i],lab[perm[i]])!=lab[perm[i]]: okp=False
                if not okp: bad.append((ci,A,B_,C,cl,'perm')); continue
                # ---- check (1): sigma must be an octahedral rotation of B ----
                sigt=tuple(sig[c] for c in range(6))
                if sigt in ROT: st['sig_in_rot']+=1
                else: st['sig_not_rot']+=1; bad.append((ci,A,B_,C,cl,'sigma not in ROT24',sigt)); continue
                key=tuple(perm)
                if key not in permres:
                    st['perms']+=1
                    r=[Pd[i] if i in abc else mob([Pd[a] for a in im],[Pd[a] for a in abc],Pd[perm[i]]) for i in range(n)]
                    qd=[Pd[i] if i in fx else mob([r[f] for f in fx],[Pd[f] for f in fx],r[i]) for i in range(n)]
                    Xq=stack([qd[i] for i in S.free]+lambdas(qd,lab,mult,n))
                    res=inside_unique(Xq)
                    permres[key]=res
                    if res: st['perms_ok']+=1
                if permres[key] and idr: st['legnu_ok']+=1
                elif not permres[key]: bad.append((ci,A,B_,C,cl,'kraw'))
        pc=dict(mp=MP,ident_radius=idr,ident_rev=rev,fix_same=(sorted(fg)==sorted(fx)),perms=len(permres),all_ok=bool(idr) and bool(rev) and all(permres.values()) and not any(len(b)>2 for b in bad))
        return pc,st,bad

    tot=dict(covers=0,ident_ok=0,ident_rev_ok=0,legnu=0,legnu_ok=0,perms=0,perms_ok=0,sig_in_rot=0,sig_not_rot=0,mp_covers=0,mp_fallback=0)
    for ci in sorted(need):
        if ci in superseded: per[ci]='superseded (gap result redone with tighter inputs, no N(V4) survivor)'; continue
        pc,st1,bad1=process(ci,False)
        if not pc['all_ok'] and not pc['mp']:
            pc2,st2,bad2=process(ci,True); pc2['fallback_from_double']=dict(bad=len(bad1)); tot['mp_fallback']+=1
            pc,st1,bad1=pc2,st2,bad2
        for k,v in st1.items(): tot[k]+=v
        bad+=bad1; per[ci]=pc
        print('cover',ci,pc,flush=True)
    st=tot
    res=dict(name=name,m=m,check1a_exact_nu=check1a,PI_exact=PIx,stats=st,bad=[list(map(str,b)) for b in bad],per={str(k):v for k,v in per.items()},t=round(time.time()-t0,1))
    print(json.dumps(res['stats']),'check1a',check1a,'bad',len(bad),bad[:10],'t',res['t'],flush=True)
    return res
if __name__=='__main__':
    res=main(sys.argv[1])
    out=sys.argv[2] if len(sys.argv)>2 else 'result_%s.json'%(res['name'] if ':' not in res['name'] else 'custom')
    json.dump(res,open(out,'w'),indent=1,default=str)
