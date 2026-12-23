# new claim (b), 2D part:  S2(L) + sum_{P in T} (S2(P) - E2(P)) >= 0
import pickle, sys, itertools, os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from mkA import terms2, unit, add, scal, ONE, SIGNS, E, NV
def gen(outdir):
    os.makedirs(outdir,exist_ok=True); files=[]
    for r in itertools.product((0,1),repeat=4):
        sig=unit(0,2,r[0]); cf=[unit(2+i,2,r[1+i]) for i in range(3)]
        S=scal(sig,2)
        dom=[E.ge(sig),E.ge(unit(1)),E.le(unit(1)),E.ge(cf[0],1),E.ge(add(cf[1],cf[0],-1)),E.ge(add(cf[2],cf[1],-1))]
        for j in range(8):
            h=scal(ONE,-2)
            for k in range(3): h=add(h,scal(cf[k],2*SIGNS[j][k]))
            Y=add(add(h,ONE,2),S,-1)
            base=dom+[E.ge(Y,0)]
            if not E.feas(base): continue
            nbr={1:((S,add(Y,ONE,-2)),[E.ge(S,2),E.ge(Y,4)]), 2:((add(S,ONE,-2),Y),[E.ge(S,4),E.ge(Y,2)])}
            TL=None
            for T in [(1,),(2,),(1,2)]:
                reg=list(base)
                for t in T: reg+=nbr[t][1]
                if not E.feas(reg): continue
                if TL is None: TL=terms2(S,Y,'START',cf,1)
                terms=list(TL)
                for t in T: terms+=terms2(*nbr[t][0],'START',cf,1)+terms2(*nbr[t][0],'END',cf,-1)
                fn=f'{outdir}/m_{"".join(map(str,r))}_{j}_{"".join(map(str,T))}.pkl'
                pickle.dump((terms,reg),open(fn,'wb')); files.append(fn)
    return files
if __name__=='__main__':
    fs=gen(sys.argv[1]); print(len(fs))
