# corner claim, 2D part on region c3 >= 6:  S2(Q) + S2(P) - E2(P) >= 0  (P single wall point sent to axis point Q)
import pickle, sys, itertools, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from mkA import terms2, unit, add, scal, ONE, SIGNS, E, NV
axis=sys.argv[1]; outdir=sys.argv[2]; os.makedirs(outdir,exist_ok=True); n=0
for r in itertools.product((0,1),repeat=4):
    sig=unit(0,2,r[0]); cf=[unit(2+i,2,r[1+i]) for i in range(3)]
    S=scal(sig,2)
    dom=[E.ge(sig),E.ge(unit(1)),E.le(unit(1)),E.ge(cf[0],1),E.ge(add(cf[1],cf[0],-1)),E.ge(add(cf[2],cf[1],-1)),E.ge(cf[2],6)]
    Qs=(S,scal(ONE,0)) if axis=='s' else (scal(ONE,0),S)
    TQ=None
    for j in range(8):
        h=scal(ONE,-2)
        for k in range(3): h=add(h,scal(cf[k],2*SIGNS[j][k]))
        other=add(h,S,-1)
        if axis=='s': RH=[E.ge(other,2),E.ge(add(S,other,-1),0)]; P=(S,other)
        else: RH=[E.ge(other,2),E.ge(add(S,other,-1),2)]; P=(other,S)
        reg=dom+RH
        if not E.feas(reg): continue
        if TQ is None: TQ=terms2(*Qs,'START',cf,1)
        terms=TQ+terms2(*P,'START',cf,1)+terms2(*P,'END',cf,-1)
        fn=f'{outdir}/k_{axis}_{"".join(map(str,r))}_{j}.pkl'
        pickle.dump((terms,reg),open(fn,'wb')); n+=1
print(n)
