# general: handle any prime of K above p (K_p of degree d)
import pickle, sys, cypari2
from fractions import Fraction as Fr
from clusters import newton_slopes, tree_stats
P=cypari2.Pari(); P.allocatemem(6*10**9); P('[x,t,y,th]')
NP=250
P('rndp(x,p,N)=if(x==0,x,if(type(x)=="t_POL",apply(c->if(c==0,0,truncate(c+O(p^N))),x),truncate(x+O(p^N))))')
RNDP=P('rndp')
def rnd(x,p):
    return RNDP(x,p,NP)
class KP:
    def __init__(s,m,p):
        s.m=m; s.p=p; s.d=int(P.poldegree(m))
    def red(s,c): # c poly in th
        c=P.lift(P.Mod(c,s.m)) if str(P.type(c))=='t_POL' else c
        return rnd(c,s.p)
    def inv(s,c): return s.red(P.lift(P.Mod(c,s.m)**-1))
    def val(s,c):
        if c==0: return None
        nm=P.polresultant(s.m,c,'th') if str(P.type(c))=='t_POL' and P.variable(c)==P('th') else c**s.d
        if nm==0: return None
        v=P.valuation(nm,s.p)
        return Fr(int(v),s.d)
def polcoefs(F,var): # list low->high
    return [P.polcoef(F,e,var) for e in range(int(P.poldegree(F,var))+1)]
def kgcd(K,A,B,var='t'):
    # A,B lists of K elements low->high
    def trim(L):
        while L:
            v=K.val(L[-1])
            if v is None or v> NP//3: L=L[:-1]
            else: break
        return L
    A=trim(A); B=trim(B)
    while B:
        # A = q B + r
        A=list(A)
        ib=K.inv(B[-1])
        while len(A)>=len(B):
            c=K.red(A[-1]*ib); sh=len(A)-len(B)
            for i in range(len(B)): A[sh+i]=K.red(A[sh+i]-c*B[i])
            A=A[:-1]; A=trim(A)
            if len(A)<len(B): break
        A,B=B,A
    il=K.inv(A[-1]); R=[K.red(c*il) for c in A]; R[-1]=P(1); return R
def prep2(Wth,mpoly,p,degfull):
    mm=P(mpoly); lc=P.pollead(mm,'th'); dm=int(P.poldegree(mm,'th'))
    mm=P.simplify(lc**(dm-1)*P.subst(mm,'th',P('th')/lc))
    Wth=[P.simplify(P.subst(P(c),'th',P('th')/lc)) for c in Wth]
    fm=P.factorpadic(P.subst(mm,'th','x'),p,NP)
    outs=[]
    for i in range(int(P.matsize(fm)[0])):
        mp_=fm[0][i]
        mp_=P.Pol([P.truncate(P.polcoef(mp_,e)) for e in range(int(P.poldegree(mp_)),-1,-1)],'th')
        K=KP(mp_,p)
        co=[K.red(c) for c in Wth]
        while co and K.val(co[-1]) is None: co.pop()
        if len(co)-1<degfull:
            # mobius t = cc + 1/s
            Wt=P.Pol(list(reversed(co)),'t')
            cc=2
            while True:
                val=K.val(K.red(P.subst(Wt,'t',cc)))
                if val is not None and val<3: break
                cc+=1
            Ws=P.simplify(P('t')**degfull*P.subst(Wt,'t',P(cc)+1/P('t')))
            co=[K.red(c) for c in polcoefs(Ws,'t')]
        il=K.inv(co[-1]); co=[K.red(c*il) for c in co]; co[-1]=P(1)
        dW=len(co)-1
        k=0
        while not all((K.val(co[e]) is None) or K.val(co[e])+(dW-e)*k>=0 for e in range(dW+1)): k+=1
        co=[K.red(co[e]*P(p)**((dW-e)*k)) for e in range(dW+1)]
        Wt=P.Pol(list(reversed(co)),'t')
        if K.d==1:
            th0=-P.polcoef(mp_,0)
            Wq=P.subst(Wt,'th',th0)
            fac=P.factorpadic(P.subst(Wq,'t','x'),p,NP)
            facs=[]
            for r in range(int(P.matsize(fac)[0])):
                g=fac[0][r]
                facs.append([P.truncate(P.polcoef(g,e)) for e in range(int(P.poldegree(g))+1)])
        else:
            for sh in range(0,20):
                Wsh=P.subst(Wt,'t',P('t')-sh*P('th'))
                Wh=P.polresultant(mp_,Wsh,'th')
                fac=P.factorpadic(P.subst(Wh,'t','x'),p,NP)
                if all(int(e)==1 for e in fac[1]): break
            facs=[]; tot=0
            for r in range(int(P.matsize(fac)[0])):
                g=fac[0][r]
                gpol=P.Pol([P.truncate(P.polcoef(g,e)) for e in range(int(P.poldegree(g)),-1,-1)],'t')
                gs=P.subst(gpol,'t',P('t')+sh*P('th'))
                gl=[K.red(P.polcoef(gs,e,'t')) for e in range(int(P.poldegree(gs,'t'))+1)]
                F=kgcd(K,list(co),gl)
                if len(F)>1: facs.append(F); tot+=len(F)-1
            if tot!=dW: raise Exception('factor degrees %d vs %d'%(tot,dW))
        outs.append((K,facs))
    return outs
def profiles2(K,facs):
    m=len(facs); prof={}
    Fy=[P.Pol(list(reversed(F)),'y') for F in facs]
    for j in range(m):
        dj=len(facs[j])-1
        for k in range(m):
            Fk=P.Pol(list(reversed(facs[k])),'x')
            h=P.subst(Fk,'x',P('x+y'))
            dk=len(facs[k])-1; vals=[]
            for e in range(dk+1):
                if k==j and e==0: continue
                c=P.polcoef(h,e,'x')
                c=P.lift(P.Mod(c,Fy[j])) if dj>1 or True else c
                # norm down: Res_y then Res_th
                if c==0: vals.append((e-(1 if k==j else 0),None)); continue
                r1=P.polresultant(Fy[j],c,'y') if P.poldegree(c,'y')>0 else c**dj
                r2=P.polresultant(K.m,r1,'th') if (K.d>1 and str(P.type(r1))=='t_POL' and P.poldegree(r1,'th')>0) else r1**K.d
                if r2==0: v=None
                else:
                    v=int(P.valuation(r2,K.p))
                    v=None if v>NP//2 else Fr(v,dj*K.d)
                vals.append((e-(1 if k==j else 0),v))
            prof[(j,k)]=newton_slopes(vals)
    return prof
def analyze(fn,primes):
    D=pickle.load(open(fn,'rb'))
    degfull=D['degW']+(D['degW']%2)
    g=(degfull-2)//2
    res=[]
    for p in primes:
        try:
            outs=prep2(D['W'],D['m'],p,degfull)
        except Exception as e:
            res.append((p,'ERR',repr(e)[:100])); continue
        for K,facs in outs:
            pr=profiles2(K,facs)
            b1,sg,nl=tree_stats(facs,pr,p,thr=4) if False else tstats(facs,pr,thr=4)
            res.append((p,'[Kp:Qp]=%d'%K.d,'g=%d'%g,'t_tame=%s'%b1,'abel=%s'%sg,'ok=%s'%(b1+sg==g),('#even reldepth>4: %s'%nl) if p==2 else ''))
    return res
def tstats(facs,prof,thr):
    class F: pass
    import clusters
    clusters.P.poldegree  # noop
    degs=[len(f)-1 for f in facs]
    return tree_stats_deg(degs,prof,thr)
def tree_stats_deg(deg,prof,thr):
    m=len(deg); tot=sum(deg)
    def comp_ge(j,rho,strict=False):
        return [sum(1 for v in prof[(j,k)] if (v>rho if strict else v>=rho))+(1 if k==j else 0) for k in range(m)]
    levels={j:sorted(set(v for k in range(m) for v in prof[(j,k)])) for j in range(m)}
    b1=Fr(1); sumg=Fr(0); nlong=Fr(0)
    for j in range(m):
        Lv=levels[j]
        for idx,rho in enumerate(Lv):
            comp=comp_ge(j,rho); size=sum(comp); isR=(size==tot)
            nodd=Fr(0)
            for k in range(m):
                if comp[k]==0: continue
                sk=sum(comp_ge(k,rho,strict=True))
                if sk%2==1: nodd+=Fr(comp[k],sk)
            w=Fr(deg[j],size)
            b1-=w*(2 if nodd==0 else 1)
            if not isR:
                rel=rho-Lv[idx-1]
                b1+=w*(2 if size%2==0 else 1)
                if size%2==0 and rel>thr: nlong+=w
            kodd=nodd+(1 if (not isR and size%2==1) else 0)
            sumg+=w*max(Fr(0),(kodd-2)/2)
    return b1,sumg,nlong
if __name__=="__main__":
    fn=sys.argv[1]; primes=list(map(int,sys.argv[2].split(',')))
    for r in analyze(fn,primes): print(*r)
