# fit each needed normalized bracket in QM_{<=w}(Gamma0(2)), then build closed forms to high order and compare with prediction
import sys
import fit2
from fit2 import setup,basis2,solve,P
import asm as A
from rr import rr
NN=A.NN
setup(NN)
def nb(D,poly,Z): return A.sdiv(A.S(D,poly),Z)
pm=A.pmul
br={
 'c1_R5TT':(nb(A.D1,pm(A.fR5,pm(A.fT,A.fT)),A.Z1),10),
 'c1_R3T':(nb(A.D1,pm(A.fR3,A.fT),A.Z1),4),
 'c1_TT':(nb(A.D1,pm(A.fT,A.fT),A.Z1),6),
 'c0_R2T':(nb(A.D0,pm(A.fR2,A.fT),A.U),4),
 'c0_TT':(nb(A.D0,pm(A.fT,A.fT),A.U),6),
 'c0_R4':(nb(A.D0,A.fR4,A.U),4),
 'c0_R4TT':(nb(A.D0,pm(A.fR4,pm(A.fT,A.fT)),A.U),10),
}
coef={}
for k,(y,w) in br.items():
    ws=list(range(0,w+1,2));cols=[]
    for ww in ws: cols+=basis2(ww)
    sol,inc,rk=solve(cols,y,NN)
    rat=[rr(x) for x in sol]
    print(k,'w<=',w,'dim',len(cols),'rank',rk,'extra eqs',NN-rk,'inconsistent',inc,'all rational small',all(r is not None for r in rat))
    coef[k]=(ws,sol,rat)
import pickle;pickle.dump(coef,open('coef.pkl','wb'))
