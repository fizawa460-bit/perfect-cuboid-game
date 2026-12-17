# tiny dense simplex: minimize c.x s.t. A x <= b, x free (split), using numpy floats; Bland's rule.
import numpy as np
def linprog_free(c,A,b):
    A=np.array(A,float); b=np.array(b,float); c=np.array(c,float)
    m,n=A.shape
    # x = xp - xn ; slack s>=0 ; if b<0 multiply row by -1 and add artificial
    A2=np.hstack([A,-A,np.eye(m)]); c2=np.concatenate([c,-c,np.zeros(m)])
    neg=b<0
    A2[neg]*=-1; b2=b.copy(); b2[neg]*=-1
    nart=int(neg.sum()); N=A2.shape[1]
    art=np.zeros((m,nart)); 
    k=0; basis=[]
    for i in range(m):
        if neg[i]: art[i,k]=1; basis.append(N+k); k+=1
        else: basis.append(2*n+i)
    T=np.hstack([A2,art]); NT=T.shape[1]
    def simplex(T,b2,basis,cost):
        while True:
            cb=cost[basis]; y=cb@T  # reduced costs
            red=cost-y
            ent=next((j for j in range(T.shape[1]) if red[j]<-1e-9),None)
            if ent is None: return T,b2,basis
            col=T[:,ent]; rows=[i for i in range(len(b2)) if col[i]>1e-12]
            if not rows: raise Exception("unbounded")
            r=min(rows,key=lambda i:(b2[i]/col[i],basis[i]))
            piv=T[r,ent]; T[r]/=piv; b2[r]/=piv
            for i in range(len(b2)):
                if i!=r and abs(T[i,ent])>0: f=T[i,ent]; T[i]-=f*T[r]; b2[i]-=f*b2[r]
            basis[r]=ent
    cost1=np.zeros(NT); cost1[N:]=1
    T,b2,basis=simplex(T,b2,basis,cost1)
    if cost1[basis]@b2>1e-7: raise Exception("infeasible")
    cost2=np.concatenate([c2,np.full(nart,1e6)])
    T,b2,basis=simplex(T,b2,basis,cost2)
    x=np.zeros(NT); x[basis]=b2
    return x[:n]-x[n:2*n]
