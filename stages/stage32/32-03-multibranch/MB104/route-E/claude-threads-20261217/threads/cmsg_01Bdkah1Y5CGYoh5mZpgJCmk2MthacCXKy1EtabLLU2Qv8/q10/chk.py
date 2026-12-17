import sys,pickle,math; sys.path.insert(0,'/home/user/q10')
from inv import INV, analyze2
from t2 import *
R=pickle.load(open('cls_res.pkl','rb'))
sizes={3:[9,10,12,9],2:[8,8,16,8],'2+i':[25,15]}
for nm in ['a0','a1','b0','b1','R3','R12','S12','dN','dD','Res','DR3','NR3']:
    vals=INV[nm]; co=analyze2(vals); c=co[-1]
    # constant term = (-1)^40 prod -> norm
    v3=gv(c,3); v2=gv(c,2); v5=gvpi(c,(2,1)); v5b=gvpi(c,(2,-1))
    pred3=sum(a*b for a,b in zip(sizes[3],R[nm][3][0])); pred2=sum(a*b for a,b in zip(sizes[2],R[nm][2][0])); pred5=sum(a*b for a,b in zip(sizes['2+i'],R[nm]['2+i'][0]))
    la=sum(0.5*math.log(float(x[0]**2+x[1]**2)) for x in vals)
    pf=0.5*(-(v2*math.log(2)) - v3*math.log(9) - (v5+v5b)*math.log(5))
    print(nm,'v3',v3,pred3,'v2',v2,pred2,'v5',v5,v5b,pred5,'log|N|',round(la,4),'pf',round(pf,4))
