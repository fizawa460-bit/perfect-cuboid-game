# new claim (b), 1D part: line point L on s+t=h+2, neighbours P1=L-(0,2), P2=L-(2,0) on wall h:
#   sum of 1D/0D events at L + sum_{P in T} same at P  >= 0   (START +w at pt+(1,1), END -w at pt)
import pickle, sys, itertools, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob'))
from fractions import Fraction as Fr
from eng import Eng, build_terms
D=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob','d5.pkl'),'rb'))
NV=5; E=Eng(NV)
def unit(i,m=1,c=0):
    v=[Fr(0)]*(NV+1); v[i]=Fr(m); v[NV]=Fr(c); return tuple(v)
def add(p,q,m=1): return tuple(a+m*b for a,b in zip(p,q))
def scal(p,m): return tuple(m*x for x in p)
ONE=unit(0,0,1)
SIGNS=[(a,b,c) for a in (1,-1) for b in (1,-1) for c in (1,-1)]
idx=[k for k,o in enumerate(D) if len(o['free'])<2]
mu=[D[k]['w'] if D[k]['kind']=='START' else -D[k]['w'] for k in idx]
outdir=sys.argv[1]; os.makedirs(outdir,exist_ok=True); files=[]
for r in itertools.product((0,1),repeat=4):
    sig=unit(0,2,r[0]); cf=[unit(2+i,2,r[1+i]) for i in range(3)]
    S=scal(sig,2)
    dom=[E.ge(sig),E.ge(unit(1)),E.le(unit(1)),E.ge(cf[0],1),E.ge(add(cf[1],cf[0],-1)),E.ge(add(cf[2],cf[1],-1))]
    def terms_at(P0,P1):
        def site(kind):
            sh=Fr(0) if kind=='END' else Fr(1)
            return add(P0,ONE,sh),add(P1,ONE,sh)
        return build_terms(D,idx,mu,NV,site,cforms=cf)
    for j in range(8):
        h=scal(ONE,-2)
        for k in range(3): h=add(h,scal(cf[k],2*SIGNS[j][k]))
        Y=add(add(h,ONE,2),S,-1)          # L=(S,Y), S+Y=h+2
        base=dom+[E.ge(Y,0)]
        if not E.feas(base): continue
        nbr={1:((S,add(Y,ONE,-2)),[E.ge(S,2),E.ge(Y,4)]), 2:((add(S,ONE,-2),Y),[E.ge(S,4),E.ge(Y,2)])}
        TL=None
        for T in [(1,),(2,),(1,2)]:
            reg=list(base)
            for t in T: reg+=nbr[t][1]
            if not E.feas(reg): continue
            if TL is None: TL=terms_at(S,Y)
            terms=list(TL)
            for t in T: terms+=terms_at(*nbr[t][0])
            fn=f'{outdir}/n_{"".join(map(str,r))}_{j}_{"".join(map(str,T))}.pkl'
            pickle.dump((terms,reg,[]),open(fn,'wb')); files.append(fn)
print(len(files))
