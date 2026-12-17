import pickle,math,json,sys
from fractions import Fraction as F
from decimal import Decimal as Dm, getcontext
getcontext().prec=80
R=pickle.load(open('cls_res.pkl','rb')); INV=pickle.load(open('inv0211.pkl','rb'))
names=['a0','b0','R3','R4','R12','dN','dD','Res','DR3','DR4','NR3','NR4','DR12','NR12','R34','R12d2','R1234']
V={k:{3:list(R[k][3][0]),2:list(R[k][2][0]),5:list(R[k]['2+i'][0])} for k in names}
V['q']={3:[a-b for a,b in zip(R['a1'][3][0],R['b1'][3][0])],2:[a-b for a,b in zip(R['a1'][2][0],R['b1'][2][0])],5:[a-b for a,b in zip(R['a1']['2+i'][0],R['b1']['2+i'][0])]}
def lg(k,j):
    if k=='q':
        a1=INV['a1'][j]; b1=INV['b1'][j]
        return lg2(a1)-lg2(b1)
    return lg2(INV[k][j])
def lg2(ab):
    a,b=Dm(ab[0]),Dm(ab[1]); return 0.5*math.log(float(a*a+b*b))
names=names+['q']
# equality rows
rows=[]
for c in (0,2,3): rows.append([V[k][3][c] for k in names])
for c in (0,1,3): rows.append([V[k][2][c]-V[k][2][2] for k in names])
# nullspace over Q
def nullspace(A,n):
    A=[r[:] for r in A]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(A)) if A[i][c]!=0),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]; pv=A[r][c]; A[r]=[x/pv for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]!=0:
                f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[r])]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]; B=[]
    for fc in free:
        v=[F(0)]*n; v[fc]=F(1)
        for i,pc in enumerate(piv): v[pc]=-A[i][fc]
        B.append(v)
    return B
n=len(names); B=nullspace([[F(x) for x in r] for r in rows],n)
print(names); print(len(B))
s=[V[k][5][0] for k in names]; c2=[V[k][2][2] for k in names]
Lm=[[lg(k,j)-float(c2[i])*math.log(2)/2 for i,k in enumerate(names)] for j in range(40)]
A=[[sum(Lm[j][i]*float(b[i]) for i in range(n)) for b in B] for j in range(40)]
sB=[float(sum(s[i]*b[i] for i in range(n))) for b in B]
for b in B:
    tot=sum(sum(Lm[j][i]*float(b[i]) for i in range(n)) for j in range(40)); se=float(sum(s[i]*b[i] for i in range(n)))
    print('check',round(tot,4),round(25*se*math.log(5),4),'s',se)
json.dump({'names':names,'B':[[str(x) for x in b] for b in B],'A':A,'sB':sB},open('lp3.json','w'))
f=lambda M: '{'+','.join('{'+','.join('%.5f'%x for x in r)+'}' for r in M)+'}'
code='A=%s;sB={%s};k=%d;y=Array[w,k];res=LinearOptimization[-t,Join[{sB.y==1},Thread[A.y>=t],Thread[-100<=y<=100],{-100<=t<=100}],Append[y,t]];{t,y}/.res'%(f(A),','.join('%.5f'%x for x in sB),len(B))
open('lp3.wl','w').write(code); print(len(code))
