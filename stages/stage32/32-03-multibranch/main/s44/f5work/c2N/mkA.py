# claim 2 part (A): for axis point Q and subset T of walls:
#   sum of 2D STARTs at Q (site Q+(1,1))  -  sum_{h in T} 2D ENDs at P_h (site P_h)  >= 0
import pickle, sys, itertools, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob'))
from fractions import Fraction as Fr
from eng import Eng
D=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob','d5.pkl'),'rb'))
NV=5; E=Eng(NV)
def unit(i,m=1,c=0):
    v=[Fr(0)]*(NV+1); v[i]=Fr(m); v[NV]=Fr(c); return tuple(v)
def add(p,q,m=1): return tuple(a+m*b for a,b in zip(p,q))
def scal(p,m): return tuple(m*x for x in p)
ONE=unit(0,0,1)
SIGNS=[(a,b,c) for a in (1,-1) for b in (1,-1) for c in (1,-1)]
I2=[k for k,o in enumerate(D) if len(o['free'])==2]
def comp(f,S,T,cf):
    r=add(scal(S,f[0]),scal(T,f[1]))
    for i in range(3): r=add(r,scal(cf[i],f[2+i]))
    return add(r,scal(ONE,f[5]))
def terms2(P0,P1,kind,cf,sgn):
    sh=Fr(0) if kind=='END' else Fr(1)
    S,T=add(P0,ONE,sh),add(P1,ONE,sh)
    out=[]
    for k in I2:
        o=D[k]
        if o['kind']!=kind: continue
        eqs=[comp(c,S,T,cf) for c in o['cons']]
        # an equality must be identically satisfiable: skip if some eq is a nonzero constant
        if any(all(x==0 for x in g[:NV]) and g[NV]!=0 for g in eqs): continue
        if any(any(x.denominator!=1 for x in g) for g in eqs): continue
        need={e:(2 if e in o['ge2'] else 1) for e,_,_ in o['ys']}
        ys=[(add(comp(f,S,T,cf),ONE,-need[e]),tuple(Fr(x) for x in cff)) for e,f,cff in o['ys']]  # g - cf.(u,v) >= 0
        out.append(dict(k=k,mu=sgn*o['w'],eqs=[g for g in eqs if any(x!=0 for x in g[:NV])],ys=ys))
    return out
def gen(axis,outdir):
    os.makedirs(outdir,exist_ok=True); files=[]
    for r in itertools.product((0,1),repeat=4):
        sig=unit(0,2,r[0]); cf=[unit(2+i,2,r[1+i]) for i in range(3)]
        S=scal(sig,2)
        def hform(sg):
            h=scal(ONE,-2)
            for k in range(3): h=add(h,scal(cf[k],2*sg[k]))
            return h
        dom=[E.ge(sig),E.ge(unit(1)),E.le(unit(1)),E.ge(cf[0],1),E.ge(add(cf[1],cf[0],-1)),E.ge(add(cf[2],cf[1],-1))]
        Qs=(S,scal(ONE,0)) if axis=='s' else (scal(ONE,0),S)
        TQ=terms2(*Qs,'START',cf,1); TH={}; RH={}
        for j in range(8):
            h=hform(SIGNS[j]); other=add(h,S,-1)
            if axis=='s': RH[j]=[E.ge(other,2),E.ge(add(S,other,-1),0)]; P=(S,other)
            else: RH[j]=[E.ge(other,2),E.ge(add(S,other,-1),2)]; P=(other,S)
            if E.feas(dom+RH[j]): TH[j]=terms2(*P,'END',cf,-1)
        for T in itertools.chain.from_iterable(itertools.combinations(sorted(TH),k) for k in range(1,len(TH)+1)):
            reg=list(dom)
            for j in T: reg+=RH[j]
            if not E.feas(reg): continue
            terms=list(TQ)
            for j in T: terms+=TH[j]
            fn=f'{outdir}/a_{axis}_{"".join(map(str,r))}_{"".join(map(str,T))}.pkl'
            pickle.dump((terms,reg),open(fn,'wb')); files.append(fn)
    return files
if __name__=='__main__':
    fs=gen(sys.argv[1],sys.argv[2]); print(len(fs))
    t,reg=pickle.load(open(fs[-1],'rb'))
    from collections import Counter
    print('terms',len(t),'S',sum(1 for x in t if x['mu']>0),'E',sum(1 for x in t if x['mu']<0))
    print(Counter(tuple(c for _,c in x['ys']) for x in t).most_common(8))
