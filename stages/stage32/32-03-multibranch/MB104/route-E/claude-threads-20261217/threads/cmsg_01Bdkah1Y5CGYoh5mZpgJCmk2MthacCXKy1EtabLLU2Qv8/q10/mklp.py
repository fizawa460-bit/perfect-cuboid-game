import pickle,math,json
from fractions import Fraction as Fr
from decimal import Decimal as Dm, getcontext
getcontext().prec=60
R=pickle.load(open('cls_res.pkl','rb'))
INV=pickle.load(open('inv0211.pkl','rb'))
names=[k for k in R if all(isinstance(R[k][l],list) and len(R[k][l])==1 for l in (3,2,'2+i'))]
print(names)
v3={k:R[k][3][0] for k in names}; v2={k:R[k][2][0] for k in names}; v5={k:R[k]['2+i'][0] for k in names}
# equalities: 3-adic each class value =0 (P,C,M); 2-adic K1-K3, K2-K3, K4-K3 = 0
Aeq=[]
for c in (0,2,3): Aeq.append([float(v3[k][c]) for k in names])
for c in (0,1,3): Aeq.append([float(v2[k][c]-v2[k][2]) for k in names])
srow=[float(v5[k][0]) for k in names]  # bad-leg 5-adic slope
c2row=[float(v2[k][2]) for k in names]
L=[]
for j in range(40):
    row=[]
    for k in names:
        a,b=INV[k][j]; a=Dm(a[:60]) if 'E' not in a else Dm(a); b=Dm(b[:60]) if 'E' not in b else Dm(b)
        row.append(0.5*math.log(float(a*a+b*b)))
    L.append([row[i]-c2row[i]*math.log(2)/2 for i in range(len(names))])
json.dump({'names':names,'Aeq':Aeq,'srow':srow,'L':L},open('lp.json','w'))
print(len(L),len(names))
