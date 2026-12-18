from rr import *
import sys
P_=int(sys.argv[3]) if len(sys.argv)>3 else P
import rr as R
D1=load(sys.argv[1]);D0=load(sys.argv[2]);NN=min(len(D1),len(D0))
def col(D,i): return [D[n][i]%P_ for n in range(NN)]
def smul(a,b):
    c=[0]*NN
    for i,x in enumerate(a):
        if x:
            for j in range(NN-i): c[i+j]=(c[i+j]+x*b[j])%P_
    return c
def sdiv(num,den):
    inv0=pow(den[0],P_-2,P_);out=[]
    for k in range(NN):
        out.append((num[k]-sum(den[j]*out[k-j] for j in range(1,k+1)))*inv0%P_)
    return out
def sub(a,b): return [(x-y)%P_ for x,y in zip(a,b)]
Z1=col(D1,0);U=col(D0,0)
br1={k:sdiv(col(D1,i),Z1) for i,k in enumerate(['1','R5D','R3w2','D','R5TT','R3T','TT'])}
br0={k:sdiv(col(D0,i),U) for i,k in enumerate(['1','R4D','R2w2','D','R4','R4TT','R2T','TT'])}
def sig(n,k): return sum(e**k for e in range(1,n+1) if n%e==0)
Fq=[sig(2*n+1,1)%P_ for n in range(NN)]
E21=br0['R2w2'];E02=br0['D'];E40=br0['R4']
Qadj=sub(sub(sub(br1['R5D'],smul(sub(br1['R3w2'],E21),E21)),br0['R4D']),smul(sub(br1['D'],E02),E40))
sadj=smul(Fq,Qadj)
adj={int(l.split()[0]):int(l.split()[1]) for l in open('/home/user/w11/a2/adj2f.txt') if l.strip()}
print('sadj vs direct',[(2*n+1,sadj[n]==adj[2*n+1]%P_) for n in range(NN) if 2*n+1 in adj])
import pickle;pickle.dump((br1,br0),open('brk_adj_%d.pkl'%P_,'wb'))
