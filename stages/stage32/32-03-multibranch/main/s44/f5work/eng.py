# generic exact B&B verifier over integer vars x (NV), terms with coefficients
from fractions import Fraction as Fr
from lp import lp_min
import itertools
class Eng:
    def __init__(s,NV): s.NV=NV
    def ge(s,g,v=0): return (tuple(-x for x in g[:s.NV]), g[s.NV]-v)
    def le(s,g,v=0): return (tuple(g[:s.NV]), v-g[s.NV])
    def LP(s,node,obj,sense=1):
        st,v=lp_min([sense*x for x in obj[:s.NV]],[a for a,b in node],[b for a,b in node])
        return sense*v+obj[s.NV] if st=='opt' else st
    def feas(s,node): return lp_min([0]*s.NV,[a for a,b in node],[b for a,b in node])[0]!='inf'
    def mn(s,node,g): return s.LP(node,g,1)
    def mx(s,node,g): return s.LP(node,g,-1)
def add(p,q,m=1): return tuple(a+m*b for a,b in zip(p,q))
def scal(p,m): return tuple(m*a for a in p)
def build_terms(D, idxs, coefs, NV, site_fn, cforms=None):
    """D events over (s,t,c..,1). site_fn(kind) -> (S,T) affine over x (len NV+1) for s,t of evaluation point."""
    ONE=tuple([Fr(0)]*NV+[Fr(1)])
    def comp(f,S,T):
        r=scal(S,f[0]); r=add(r,scal(T,f[1]))
        for i in range(NV-2):
            if cforms is None:
                e=[Fr(0)]*(NV+1); e[2+i]=Fr(1); e=tuple(e)
            else: e=cforms[i]
            r=add(r,scal(e,f[2+i]))
        return add(r,scal(ONE,f[-1]))
    out=[]
    for k,mu in zip(idxs,coefs):
        o=D[k]; S,T=site_fn(o['kind'])
        conds=[]; ok=True
        for c in o['cons']:
            g=comp(c,S,T)
            if any(x.denominator!=1 for x in g): ok=False;break
            conds.append(add(g,ONE)); conds.append(add(scal(g,-1),ONE))
        if not ok: continue
        need={e:(2 if e in o['ge2'] else 1) for e,_,_ in o['ys']}
        fr=o['free']
        if not fr:
            for e,f,cf in o['ys']:
                g=comp(f,S,T)
                if any(x.denominator!=1 for x in g): ok=False;break
                conds.append(add(g,ONE,-(need[e]-1)))
            if ok: out.append(dict(k=k,mu=mu,conds=conds,cnt=None))
            continue
        fix2=None
        if len(fr)==2 and mu>0 and '_proj' in o:
            q=o['_proj']; e_=1-q
            nq=2 if fr[q] in o['ge2'] else 1; ne_=2 if fr[e_] in o['ge2'] else 1
            # forms: value(e)=g - a_q kq - a_e ke >= n
            LO=[(scal(ONE,ne_),Fr(0))]; UP=[]; QL=[scal(ONE,nq)]; QU=[]
            okp=True
            for e,f,cf in o['ys']:
                g=comp(f,S,T)
                if any(x.denominator!=1 for x in g): okp=False;break
                n_=need[e]; aq=Fr(cf[q]); ae=Fr(cf[e_])
                base=add(g,ONE,-n_)      # base - aq kq - ae ke >= 0
                if ae==0:
                    if aq==0: conds.append(add(base,ONE))
                    elif aq>0: QU.append(scal(base,1/aq))
                    else: QL.append(scal(base,1/aq))
                elif ae>0: UP.append((scal(base,1/ae),-aq/ae))   # ke <= B + c*kq
                else: LO.append((scal(base,1/ae),-aq/ae))        # ke >= B + c*kq
            if not okp: continue
            for (lb,lc) in LO:
                for (ub,uc) in UP:
                    A=add(ub,lb,-1); Bc=uc-lc     # (A + Bc kq) >= 1
                    if Bc==0: conds.append(A)      # A>=1
                    elif Bc>0: QL.append(scal(add(ONE,A,-1),1/Bc))
                    else: QU.append(scal(add(A,ONE,-1),1/(-Bc)))
            if not QU: continue
            def fx(b):
                if all(x.denominator==1 for x in b[:NV]): return None
                return b
            Lq=[]; Uq=[]
            for b in QL:
                if all(x.denominator==1 for x in b[:NV]): Lq.append(b[:NV]+(Fr(-((-b[NV].numerator)//b[NV].denominator)),))
                else: Lq.append(('cl',b,Fr(b[NV].denominator-1,b[NV].denominator) if b[NV].denominator>1 else Fr(0)))
            for b in QU:
                if all(x.denominator==1 for x in b[:NV]): Uq.append(b[:NV]+(Fr(b[NV].numerator//b[NV].denominator),))
                else: Uq.append(('fl',b,Fr(1)))
            out.append(dict(k=k,mu=mu,conds=conds,cnt=(Lq,Uq))); continue
        if len(fr)==2:
            if mu<0 or '_slice' not in o: out.append(dict(k=k,mu=mu,conds=conds,cnt='2D',raw=o)); continue
            fix2=(2 if fr[1] in o['ge2'] else 1)+o.get('_slice',0)
        elif len(fr)!=1: out.append(dict(k=k,mu=mu,conds=conds,cnt='2D',raw=o)); continue
        nk=2 if fr[0] in o['ge2'] else 1
        L=[scal(ONE,nk)]; U=[]
        for e,f,cf in o['ys']:
            g=comp(f,S,T); a=cf[0]
            if fix2 is not None: g=g[:NV]+(g[NV]-cf[1]*fix2,)
            # integrality: g - a k integer for integer k: need g integer if a integer
            if any(x.denominator!=1 for x in g[:NV]) : ok=False;break
            if g[NV].denominator!=1: ok=False;break
            n=need[e]
            if a==0: conds.append(add(g,ONE,-(n-1)))
            elif a>0:
                b=scal(add(g,ONE,-n),Fr(1,a))    # k <= (g-n)/a
                if a==1: U.append(b)
                elif all(x.denominator==1 for x in b[:NV]):
                    U.append(b[:NV]+(Fr(b[NV].numerator//b[NV].denominator),))
                else:
                    U.append(('fl',b,Fr(a-1,a)))
            else:
                b=scal(add(g,ONE,-n),Fr(1,a))    # k >= (g-n)/a  (a<0)
                if a==-1: L.append(b)
                elif all(x.denominator==1 for x in b[:NV]):
                    L.append(b[:NV]+(Fr(-((-b[NV].numerator)//b[NV].denominator)),))
                else: L.append(('cl',b,Fr(-a-1,-a)))
        if not ok: continue
        out.append(dict(k=k,mu=mu,conds=conds,cnt=(L,U)))
    return out
def resolve_bounds(L,U,lower):
    """lower=True: want lower bound on count -> use ceil(L)<= L+frac, floor(U)>=U-frac ; else upper bound."""
    ONEfix=None
    Ls=[];Us=[]
    for l in L:
        if isinstance(l,tuple) and len(l)==3 and l[0]=='cl':
            b,fr=l[1],l[2]; Ls.append(add(b,tuple([0]*(len(b)-1)+[fr])) if lower else b)
        else: Ls.append(l)
    for u in U:
        if isinstance(u,tuple) and len(u)==3 and u[0]=='fl':
            b,fr=u[1],u[2]; Us.append(add(b,tuple([0]*(len(b)-1)+[-fr])) if lower else b)
        else: Us.append(u)
    return Ls,Us
def verify(E, terms, region, walls=(), axisvars=(0,1), maxdepth=80, find_one=False):
    """check sum mu*cnt >= 0 on integer points of region, excluding wall-interior points
       (walls: forms h; a point is wall-interior if h==0 and all axisvars >=1). returns list of bad nodes."""
    NV=E.NV; ZERO=tuple([Fr(0)]*(NV+1)); ONE=tuple([Fr(0)]*NV+[Fr(1)])
    bad=[]; stats={'nodes':0}
    def status(node,t):
        for g in t['conds']:
            m=E.mn(node,g)
            if m!='unb' and m>=1: continue
            M=E.mx(node,g)
            if M!='unb' and M<=0: return 'in',None
            return 'und',g
        return 'act',None
    def piece(node,t,lower):
        L,U=resolve_bounds(*t['cnt'],lower)
        def pick(lst,big):
            for i,l in enumerate(lst):
                if all((lambda r: r!='unb' and r>=0)(E.mn(node,add(l,l2,-1) if big else add(l2,l,-1))) for j,l2 in enumerate(lst) if j!=i): return i,None
            for i in range(len(lst)):
                for j in range(i+1,len(lst)):
                    d=add(lst[i],lst[j],-1); a=E.mn(node,d); b=E.mx(node,d)
                    if (a=='unb' or a<0) and (b=='unb' or b>0): return None,d
            return 0,None
        i,d=pick(L,True)
        if i is None: return None,[E.ge(d,0),E.le(d,0)]
        j,d=pick(U,False)
        if j is None: return None,[E.ge(d,0),E.le(d,0)]
        val=add(add(U[j],L[i],-1),ONE)
        a=E.mn(node,val); b=E.mx(node,val)
        if a!='unb' and a>=0: return val,None
        if b!='unb' and b<=0: return ZERO,None
        return None,[E.ge(val,0),E.le(val,0)]
    def rec(node,depth,wallmode):
        stats['nodes']+=1
        if stats['nodes']%200==0: print('nodes',stats['nodes'],'depth',depth,flush=True)
        if find_one and bad: return
        acc=ZERO; und_pos=[]
        for t in terms:
            st,g=status(node,t)
            if st=='in': continue
            if st=='und':
                if t['mu']>0: und_pos.append(('c',g)); continue
                for c in (E.ge(g,1),E.le(g,0)):
                    n2=node+[c]
                    if E.feas(n2): rec(n2,depth+1,wallmode)
                return
            if t['cnt'] is None: acc=add(acc,ONE,t['mu']); continue
            if t['cnt']=='2D': 
                if t['mu']>0: continue
                # must be on a wall: exclude if wall-interior, else branch on axis
                onw=any((lambda a,b: a!='unb' and b!='unb' and a==0 and b==0)(E.mn(node,h),E.mx(node,h)) for h in walls)
                if onw:
                    ax=[tuple([Fr(1) if i==v else Fr(0) for i in range(NV)]+[Fr(0)]) for v in axisvars]
                    br=None
                    for g in ax:
                        a2=E.mn(node,g)
                        if not (a2!='unb' and a2>=1): br=g;break
                    if br is None: return
                    for c in (E.ge(br,1),E.le(br,0)):
                        n2=node+[c]
                        if E.feas(n2): rec(n2,depth+1,wallmode)
                    return
                # not known on wall: branch on a cons-like wall form intersecting
                for h in walls:
                    a=E.mn(node,h); b=E.mx(node,h)
                    if (a=='unb' or a<=0) and (b=='unb' or b>=0):
                        for c in ([E.ge(h,1)],[E.le(h,-1)],[E.ge(h,0),E.le(h,0)]):
                            n2=node+c
                            if E.feas(n2): rec(n2,depth+1,wallmode)
                        return
                bad.append((node,'2D END')); return
            val,br=piece(node,t,t['mu']>0)
            if val is None:
                if t['mu']>0: und_pos.append(('b',br)); continue
                for c in br:
                    n2=node+[c]
                    if E.feas(n2): rec(n2,depth+1,wallmode)
                return
            acc=add(acc,val,t['mu'])
        m=E.mn(node,acc)
        if m!='unb' and m>=0: return
        if und_pos and depth<maxdepth:
            kind,x=und_pos[0]
            brs=[E.ge(x,1),E.le(x,0)] if kind=='c' else x
            for c in brs:
                n2=node+[c]
                if E.feas(n2): rec(n2,depth+1,wallmode)
            return
        # wall exclusion
        for h in walls:
            a=E.mn(node,h); b=E.mx(node,h)
            if (a=='unb' or a<=0) and (b=='unb' or b>=0) and not (a!='unb' and b!='unb' and a==0 and b==0):
                for c in (E.ge(h,1),E.le(h,-1),E.ge(h,0)):
                    pass
                # split: h>=1 | h<=-1 | h==0
                for c in ([E.ge(h,1)],[E.le(h,-1)],[E.ge(h,0),E.le(h,0)]):
                    n2=node+c
                    if E.feas(n2): rec(n2,depth+1,wallmode)
                return
            if a!='unb' and b!='unb' and a==0 and b==0:
                # on wall: excluded if axisvars>=1
                ax=[tuple([Fr(1) if i==v else Fr(0) for i in range(NV)]+[Fr(0)]) for v in axisvars]
                if all((lambda r:r!='unb' and r>=1)(E.mn(node,g)) for g in ax): return
                for g in ax:
                    a2=E.mn(node,g)
                    if not (a2!='unb' and a2>=1):
                        for c in (E.ge(g,1),E.le(g,0)):
                            n2=node+[c]
                            if E.feas(n2): rec(n2,depth+1,wallmode)
                        return
        # integer branching at LP minimizer
        import lp as _lp
        st_,v_=_lp.lp_min(list(acc[:NV]),[a for a,b in node],[b for a,b in node])
        if st_=='opt':
            xs=_lp.LASTX
            fr_=[i for i,v in enumerate(xs) if v.denominator!=1]
            if fr_ and depth<maxdepth+40:
                i=fr_[0]; import math
                e_=tuple(Fr(1) if j==i else Fr(0) for j in range(NV))+(Fr(0),)
                for c in (E.le(e_,math.floor(xs[i])),E.ge(e_,math.ceil(xs[i]))):
                    n2=node+[c]
                    if E.feas(n2): rec(n2,depth+1,wallmode)
                return
            bad.append((node,acc,('intpt',xs))); return
        bad.append((node,acc))
    rec(list(region),0,False)
    return bad,stats
