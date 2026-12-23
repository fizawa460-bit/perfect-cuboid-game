# claim 2 part (B): for axis point Q and subset T of walls:
#   sum over 1D/0D events at Q (START +w at Q+(1,1), END -w at Q) + sum_{h in T} same at P_h  >= 0
# 2D events are excluded (2D STARTs are >=0 and dropped; 2D ENDs only live on walls and are handled in part (A)).
import pickle, sys, itertools, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from eng import Eng, build_terms
D=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'d5.pkl'),'rb'))
NV=5; E=Eng(NV)
def unit(i,m=1,c=0):
    v=[Fr(0)]*(NV+1); v[i]=Fr(m); v[NV]=Fr(c); return tuple(v)
def add(p,q,m=1): return tuple(a+m*b for a,b in zip(p,q))
def scal(p,m): return tuple(m*x for x in p)
ONE=unit(0,0,1)
SIGNS=[(a,b,c) for a in (1,-1) for b in (1,-1) for c in (1,-1)]
idx=[k for k,o in enumerate(D) if len(o['free'])<2]
axis=sys.argv[1]; outdir=sys.argv[2]; os.makedirs(outdir,exist_ok=True)
files=[]
for r in itertools.product((0,1),repeat=4):
    sig=unit(0,2,r[0]); cf=[unit(2+i,2,r[1+i]) for i in range(3)]
    S=scal(sig,2)       # the free axis coordinate (even)
    def hform(sg): # h = 2(a c1 + b c2 + c c3) - 2
        h=ONE; h=scal(h,-2)
        for k in range(3): h=add(h,scal(cf[k],2*sg[k]))
        return h
    dom=[E.ge(sig),E.ge(unit(1)),E.le(unit(1)),E.ge(cf[0],1),E.ge(add(cf[1],cf[0],-1)),E.ge(add(cf[2],cf[1],-1))]
    if axis=='s': Qs=(S,scal(ONE,0))
    else: Qs=(scal(ONE,0),S)
    mu=[D[k]['w'] if D[k]['kind']=='START' else -D[k]['w'] for k in idx]
    def terms_at(P0,P1):
        def site(kind):
            sh=Fr(0) if kind=='END' else Fr(1)
            return add(P0,ONE,sh),add(P1,ONE,sh)
        return build_terms(D,idx,mu,NV,site,cforms=cf)
    TQ=terms_at(*Qs); TH={}; RH={}
    for j in range(8):
        h=hform(SIGNS[j]); other=add(h,S,-1)
        if axis=='s':
            RH[j]=[E.ge(other,2),E.ge(add(S,other,-1),0)]; P=(S,other)
        else:
            RH[j]=[E.ge(other,2),E.ge(add(S,other,-1),2)]; P=(other,S)
        if E.feas(dom+RH[j]): TH[j]=terms_at(*P)
    for T in itertools.chain.from_iterable(itertools.combinations(sorted(TH),k) for k in range(len(TH)+1)):
        reg=list(dom)
        for j in T: reg+=RH[j]
        if not E.feas(reg): continue
        terms=list(TQ)
        for j in T: terms+=TH[j]
        fn=f'{outdir}/b_{axis}_{"".join(map(str,r))}_{"".join(map(str,T)) or "e"}.pkl'
        pickle.dump((terms,reg,[]),open(fn,'wb')); files.append(fn)
print(len(files))
