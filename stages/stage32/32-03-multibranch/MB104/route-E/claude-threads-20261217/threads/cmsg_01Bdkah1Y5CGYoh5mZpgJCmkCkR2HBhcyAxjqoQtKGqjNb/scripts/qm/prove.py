import pickle,sys
from fractions import Fraction as Fr
N=160
MK=pickle.load(open('MK_160.pkl','rb'))
def mul(a,b):
    c=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(N-i):
                if b[j]: c[i+j]+=x*b[j]
    return c
def sig(n): return sum(x for x in range(1,n+1) if n%x==0)
E2=[Fr(1)]+[Fr(-24*sig(n)) for n in range(1,N)]
one=[Fr(1)]+[Fr(0)]*(N-1)
E2p=[one]
for j in range(4): E2p.append(mul(E2p[-1],E2))
W=int(sys.argv[1]); L=int(sys.argv[2])  # weight bound, use coefficients n<L
basis=[]
for k in range(W+1):
    for j in range(k//2+1):
        for f in MK[k-2*j]: basis.append(mul(f,E2p[j]))
print('dim QM<=%d:'%W,len(basis))
data={}
for line in open('/home/user/yneg/fast/a2all.txt'):
    n,a,v=map(int,line.split()); data[n]=v
target=[Fr(data.get(n,0)) if n%4==1 else Fr(0) for n in range(N)]
target[1]=Fr(0)
# rows: n<L
rows=[[b[n] for b in basis]+[target[n]] for n in range(L)]
def rref(M):
    M=[r[:] for r in M];piv=[];r=0
    for c in range(len(M[0])-1):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r];inv=1/M[r][c];M[r]=[x*inv for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c];M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        piv.append(c);r+=1
    return M,piv,r
M,piv,r=rref(rows)
print('rank',r,'of',len(basis),'inconsistent',sum(1 for i in range(r,len(M)) if M[i][-1]!=0))
if r==len(basis):
    sol=[Fr(0)]*len(basis)
    for i,c in enumerate(piv): sol[c]=M[i][-1]
    pred=[sum(s*b[n] for s,b in zip(sol,basis)) for n in range(N)]
    print('pred 117,121,125:',pred[117],pred[121],pred[125])
    bad=[n for n in range(N) if n%4!=1 and pred[n]!=0]
    print('nonzero off 1 mod 4 up to',N,':',bad[:10])
    pickle.dump(pred,open('pred.pkl','wb'))
