# Engel II Thm 7.14 (appendix B form), n=1, N=4: predict <c(lambda)>_eta and compare with brute sums
import subprocess,sys
from fractions import Fraction as Fr
P=2305843009213693951
def S(n,core,withc):
    return int(subprocess.run(['./fast',str(P),str(n),core,str(withc)],capture_output=True,text=True).stdout.split()[0])
import fempty
from fempty import charges
N=4; M=int(sys.argv[1]) if len(sys.argv)>1 else 10
def mul(a,b):
    r=[Fr(0)]*(M+1)
    for i,x in enumerate(a):
        if x:
            for k,y in enumerate(b[:M+1-i]): r[i+k]+=x*y
    return r
def add(a,b,c=1): return [x+c*y for x,y in zip(a,b)]
def br(r): return r % N if r % N else N
def predict(eta):
    C=charges(eta)
    Mf=lambda r: C[(r-1)%N]-C[r%N]+(1 if r%N==0 else 0)-Fr(1,N)
    fempty.M=M; _,_,_,F0=fempty.series_F(eta)
    F0=[Fr(x if x<P//2 else x-P) for x in F0]
    E2=[Fr(1)]+[Fr(0)]*M
    for n in range(1,M+1):
        if 4*n<=M: E2[4*n]=Fr(-24*sum(d for d in range(1,n+1) if n%d==0))
    def alpha(n,r):  # series in q
        s=[Fr(0)]*(M+1)
        if n>0:
            s[0]-=Mf(r)
            for rp in range(N):
                for m in range(1,M+2):
                    e=n*(N*(m-1)+br(r-rp))
                    if e>M: break
                    s[e]-=Mf(rp)
        elif n<0:
            k=-n
            for rp in range(N):
                for m in range(1,M+2):
                    e=k*(N*(m-1)+br(rp-r))
                    if e>M: break
                    s[e]+=Mf(rp)
        return s
    out={}
    for r in range(N):
        A={n:alpha(n,r) for n in range(-M-1,3*M+3) if n!=0}
        g2=[Fr(0)]*(M+1)
        for n in range(1,M+2): g2=add(g2,mul(A[n],A[-n]),2)
        g3=[Fr(0)]*(M+1)
        # a+b+c=0, nonzero; at least one negative and one positive
        for a in range(-M-1,M+2):
            for b in range(-M-1,M+2):
                c=-a-b
                if a==0 or b==0 or c==0: continue
                negs=[x for x in (a,b,c) if x<0]
                if sum(-x for x in negs)>M+1 and True:
                    # q-order at least sum of |negatives|? each alpha(-k)=O(q^k)
                    continue
                if c not in A: continue
                g3=add(g3,mul(mul(A[a],A[b]),A[c]))
        p1=mul(F0,add([x/2 for x in g2],[x/24 for x in E2],-1))
        p2=mul(F0,[x/3 for x in g3])
        out[r]=(p1,p2)
    a=[N*C[r]+r+Fr(1,2)-Fr(N,2) for r in range(N)]
    K=sum(x**3 for x in a)/24
    c=[K*x for x in F0]
    for r in range(N):
        c=add(c,out[r][1],8); c=add(c,out[r][0],4*a[r])
    return c,out,F0
if __name__=="__main__":
    U=[S(4*k,'-',0) for k in range(M+1)]
    for eta,cs in [((3,),'3'),((1,1,1),'111'),((2,),'2'),((1,1),'11'),((1,),'1')]:
        pred,out,F0=predict(eta)
        sz=sum(eta); w0=S(sz,cs,0); inv=pow(w0,P-2,P)
        a=[S(sz+4*k,cs,1)*inv%P for k in range(M+1)]
        r=[0]*(M+1)
        for i in range(M+1): r[i]=(a[i]-sum(r[i-k]*U[k] for k in range(1,i+1)))%P
        pm=[x.numerator*pow(x.denominator,P-2,P)%P for x in pred]
        print(eta,"match",pm==r, [str(x) for x in pred[:6]])
