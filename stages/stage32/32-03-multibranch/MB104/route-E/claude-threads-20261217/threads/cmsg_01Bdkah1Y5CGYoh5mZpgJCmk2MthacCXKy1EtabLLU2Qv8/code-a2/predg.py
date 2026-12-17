import sys
TRAIN=int(sys.argv[1]) if len(sys.argv)>1 else 55
WS=sys.argv[2] if len(sys.argv)>2 else '0-6'
sys.argv=['x',WS,'t,F,E']
exec(open('fit4.py').read().split("T=[0]*X")[0].replace("X=max(a)+1","X=max(a)+30"))
from adjf import sadj
P=(1<<61)-1
def series_div_F(T):
    Qs=[0]*X; R=T[:]
    for i in range(X-1):
        c=R[i+1]; Qs[i]=c
        for j in range(1,X-i): R[i+j]-=c*F[j]
    return Qs
g=[0]*X
for d in range(5,TRAIN+1,2): g[d]=int(sadj(d))-2*a[d]
G=series_div_F(g)  # only valid up to x^{TRAIN-1}
cols=list(range(4,TRAIN,2))+[0,2]
# solve coefficients c: sum c_i rows_i[col] = G[col]
n=len(rows)
A=[[r[1][c]%P for r in rows]+[ (G[c] if c>=4 else 0)%P] for c in cols]
rk=0;piv=[]
for c in range(n):
    p=next((i for i in range(rk,len(A)) if A[i][c]),None)
    if p is None: continue
    A[rk],A[p]=A[p],A[rk];iv=pow(A[rk][c],P-2,P);A[rk]=[x*iv%P for x in A[rk]]
    for i in range(len(A)):
        if i!=rk and A[i][c]:
            f=A[i][c];A[i]=[(x-f*y)%P for x,y in zip(A[i],A[rk])]
    piv.append(c);rk+=1
print('rank',rk,'eqs',len(cols),'incons',sum(1 for i in range(rk,len(A)) if A[i][n]))
sol=[0]*n
for k,c in enumerate(piv): sol[c]=A[k][n]
Gp=[sum(sol[i]*rows[i][1][j] for i in range(n))%P for j in range(X)]
# s_alt pred = (sadj - F*Gp)/2
FG=[sum(F[i]*Gp[j-i] for i in range(1,j+1))%P for j in range(X)]
def sym(v): v%=P; return v if v<P//2 else v-P
for d in range(TRAIN+2,X,2):
    pred=sym((int(sadj(d))-FG[d])*pow(2,P-2,P))
    print(d,pred,a.get(d,'?'), 'OK' if a.get(d)==pred else '')
