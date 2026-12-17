# test Engel Prop 7.15 F(empty) against our sums  sum_{core eta} w x^|lam| / U
import subprocess
P=2305843009213693951
def S(n,core,withc=0):
    return int(subprocess.run(['./fast',str(P),str(n),core,str(withc)],capture_output=True,text=True).stdout.split()[0])
def charges(eta,N=4):
    L=len(eta)+N*3
    lam=list(eta)+[0]*(L-len(eta))
    beads=set(lam[i]-(i+1) for i in range(L))   # lambda_i - i  (i from 1)
    vac=set(-(i+1) for i in range(L))
    C=[0]*N
    for b in beads-vac: C[b%N]+=1
    for b in vac-beads: C[b%N]-=1
    return C
def D(C,t,N=4):
    g=lambda r:C[r%N]
    return g(t-1)-g(t)+g(-t-1)-g(-t)+sum((g(r-1)-g(r))*(g(r-t-1)-g(r-t)) for r in range(N))
M=12  # q-precision
def series_F(eta):
    C=charges(eta); N=4
    s=[0]*(M+1); s[0]=1
    for t in range(N):
        e=D(C,t)
        tt=t if t>0 else N
        for m in range(1,M+2):
            k=N*(m-1)+tt
            if k>M: break
            # multiply by (1-q^k)^e  (e integer, maybe negative)
            for _ in range(abs(e)):
                if e>0:
                    for i in range(M,k-1,-1): s[i]=(s[i]-s[i-k])%P
                else:
                    for i in range(k,M+1): s[i]=(s[i]+s[i-k])%P
    w=sum(C[r]**0 for r in [])  
    wt=C[3]-C[0]+sum((C[r-1]-C[r])**2 for r in range(N))/2
    return C,[D(C,t) for t in range(N)],wt,s
if __name__=='__main__':
  U=[S(4*k,'-') for k in range(M+1)]
  invU0=1
  def divU(a):
      # a/U as q-series
      r=[0]*(M+1)
      for i in range(M+1):
          r[i]=(a[i]-sum(r[i-k]*U[k] for k in range(1,i+1)))%P
      return r
  def sm(x): return x-P if x>P//2 else x
  for eta,cs in [((1,),'1'),((3,),'3'),((1,1,1),'111'),((2,),'2'),((1,1),'11')]:
      C,Ds,wt,F=series_F(eta)
      sz=sum(eta)
      a=[S(sz+4*k,cs) for k in range(M+1)]
      w0=a[0]; inv=pow(w0,P-2,P)
      ours=divU([x*inv%P for x in a])
      print(eta,"C",C,"D",Ds,"wt",wt,"w(eta)",sm(w0))
      print("  Engel",[sm(x) for x in F])
      print("  ours ",[sm(x) for x in ours])
