import pickle, sys, cypari2
from fractions import Fraction as Fr
P=cypari2.Pari(); P.allocatemem(4*10**9)
NPREC=300
def newton_slopes(vals):
    # vals: list of (m, v) with v Fraction or None(inf); return list of root valuations (with mult)
    pts=[(m,v) for m,v in vals if v is not None]
    pts.sort()
    hull=[]
    for pt in pts:
        while len(hull)>=2:
            (x1,y1),(x2,y2)=hull[-2],hull[-1]
            if (y2-y1)*(pt[0]-x1) >= (pt[1]-y1)*(x2-x1): hull.pop()
            else: break
        hull.append(pt)
    out=[]
    for (x1,y1),(x2,y2) in zip(hull,hull[1:]):
        s=Fr(y1-y2)/(x2-x1); out += [s]*(x2-x1)
    return out
def vp_int(z,p):
    z=int(z)
    if z==0: return None
    return int(P.valuation(z,p))
def profiles(factors,p):
    # factors: list of monic integer polys (pari, var x) approximating p-adic irreducible factors
    m=len(factors); prof={}
    for j,gj in enumerate(factors):
        dj=int(P.poldegree(gj)); gy=P.subst(gj,'x','y')
        for k,gk in enumerate(factors):
            h=P.subst(gk,'x',P('x+y'))  # poly in x with coeffs in Z[y]
            dk=int(P.poldegree(gk))
            vals=[]
            for e in range(dk+1):
                c=P.polcoef(h,e,'x'); c=P.lift(P.Mod(c,gy)) if dj>0 else c
                if k==j and e==0: continue
                if c==0: vals.append((e,None)); continue
                r=P.polresultant(gy,P.subst(c,'y','y')+0*P('y'),'y') if P.poldegree(c,'y')>0 else c**dj
                v=vp_int(r,p)
                vals.append((e if not(k==j) else e-1, None if (v is None or v>NPREC//2) else Fr(v,dj)))
            sl=newton_slopes(vals)
            prof[(j,k)]=sl
    return prof
def tree_stats(factors,prof,p,thr=0):
    m=len(factors); deg=[int(P.poldegree(g)) for g in factors]; tot=sum(deg)
    def comp_ge(j,rho,strict=False):
        return [sum(1 for v in prof[(j,k)] if (v>rho if strict else v>=rho))+(1 if k==j else 0) for k in range(m)]
    levels={j:sorted(set(v for k in range(m) for v in prof[(j,k)])) for j in range(m)}
    b1=Fr(1); sumg=Fr(0); nlong=Fr(0); clusters=[]
    for j in range(m):
        Lv=levels[j]
        for idx,rho in enumerate(Lv):
            comp=comp_ge(j,rho); size=sum(comp)
            isR=(size==tot)
            nch=Fr(0); nodd=Fr(0)
            for k in range(m):
                if comp[k]==0: continue
                ck=comp_ge(k,rho,strict=True); sk=sum(ck)
                nch+=Fr(comp[k],sk)
                if sk%2==1: nodd+=Fr(comp[k],sk)
            w=Fr(deg[j],size)
            cntv=2 if nodd==0 else 1
            b1-=w*cntv
            if not isR:
                parent=Lv[idx-1]
                rel=rho-parent
                b1+=w*(2 if size%2==0 else 1)
                if size%2==0 and rel>thr: nlong+=w
            kodd=nodd+(1 if (not isR and size%2==1) else 0)
            gs=max(Fr(0),(kodd-2)/2); sumg+=w*gs
            clusters.append((size,rho,isR,nodd,nch,w))
    return b1,sumg,nlong
def prep(Wcoeffs_th, mpoly, p, degfull):
    """Wcoeffs in Q[th] strings (low->high), embed th in Q_p via each root; return list of integer factor lists"""
    m=P(mpoly)
    roots=P.polrootspadic(P.subst(m,'th','x'),p,NPREC)
    outs=[]
    for r in roots:
        co=[P.subst(P(c),'th',r) for c in Wcoeffs_th]
        W=P.Pol(list(reversed(co)),'x')
        # root at infinity -> mobius
        if len(co)-1<degfull:
            cc=2
            while True:
                if P.valuation(P.subst(W,'x',cc),p) < 5: break
                cc+=1
            W=P.substpol(W*0+W,'x',P('x'))  # noop
            W=P('x')**degfull*P.subst(W,'x',P(cc)+1/P('x'))
            W=P.simplify(W)
        W=W/P.pollead(W)
        # make integral: scale x -> x/p^k
        k=0
        dW=int(P.poldegree(W))
        while True:
            ok=all(P.valuation(P.polcoef(W,e),p)+ (dW-e)*k >= 0 for e in range(dW+1) if P.polcoef(W,e)!=0)
            if ok: break
            k+=1
        W2=P.Pol([P.polcoef(W,e)*P(p)**((dW-e)*k) for e in range(dW,-1,-1)],'x')
        fac=P.factorpadic(W2,p,NPREC)
        facs=[]
        for i in range(int(P.matsize(fac)[0])):
            g=fac[0][i]; e=int(fac[1][i])
            if e!=1: raise Exception('repeated factor')
            gi=P.Pol([P.truncate(P.lift(P.polcoef(g,d))) if P.polcoef(g,d)!=0 else 0 for d in range(int(P.poldegree(g)),-1,-1)],'x')
            facs.append(gi)
        outs.append((r,facs))
    return outs
def analyze(fn,primes):
    D=pickle.load(open(fn,'rb'))
    degfull=D['degW'] if D['degW']%2==0 else D['degW']+1
    g=(degfull-2)//2
    res=[]
    for p in primes:
        try: outs=prep(D['W'],D['m'],p,degfull)
        except Exception as e:
            res.append((p,'ERR',str(e)[:80])); continue
        if len(outs)==0: res.append((p,'no Q_p embedding')); continue
        for r,facs in outs[:2]:
            pr=profiles(facs,p)
            b1,sg,nl=tree_stats(facs,pr,p,thr=4)
            res.append((p,'g=%d'%g,'t_tame=%s'%b1,'abel=%s'%sg,'chk=%s'%(b1+sg==g),'#even reldepth>4v(2): %s'%nl if p==2 else ''))
    return res
if __name__=="__main__":
    fn=sys.argv[1]; primes=list(map(int,sys.argv[2].split(',')))
    for r in analyze(fn,primes): print(*r)
