import sys,subprocess
from math import comb, factorial
from fast import csize, subs, sz
P=4611686018427387847
REQ={};VAL={}
def req(n,cls):
    if n: REQ.setdefault((n,cls[0][2]),set()).add(cls)
def walk(n,cls,mode,memo):
    if (n,cls) in memo: return memo[(n,cls)]
    if mode==0: req(n,cls)
    t=Nd(n,cls) if mode else 0
    X,Y,Z=cls
    for xa,xb in subs(X):
        a=sz(xa)
        if a==0 or a==n: continue
        for ya,yb in subs(Y):
            if sz(ya)!=a: continue
            for za,zb in subs(Z):
                if sz(za)!=a or not (xa[2]==ya[2]==za[2]): continue
                Bc=(xb,yb,zb)
                if mode==0: req(n-a,Bc); walk(a,(xa,ya,za),0,memo)
                else: t=(t-comb(n-1,a-1)*walk(a,(xa,ya,za),1,memo)*Nd(n-a,Bc))%P
    memo[(n,cls)]=t;return t
def Nd(n,cls):
    if n==0: return 1
    return VAL[(n,cls)]
EFILE='EQ.txt'
def computeall(jobs,wmax):
    inp=[];meta=[]
    for n,g,tups in jobs:
        tups=sorted(tups)
        for i in range(0,len(tups),60):
            ch=tups[i:i+60]; meta.append((n,ch))
            inp.append('%d %d %d\n'%(n,g,len(ch))+'\n'.join(' '.join('%d %d %d'%c for c in cls) for cls in ch))
    out=subprocess.run(['./coreq',EFILE,str(wmax)],input='\n'.join(inp)+'\n',capture_output=True,text=True,check=True).stdout.split()
    k=0
    for n,ch in meta:
        F=factorial(n)%P;inv=pow(F*F%P,P-2,P)
        for cls in ch:
            sv=out[k];k+=1
            t=1
            for c in cls: t=t*(csize(n,c)%P)%P
            VAL[(n,cls)]=int(sv)*t%P*inv%P
def nV(n,a):
    m=(n-1)//2;r=m-a
    cls=((m//2,0,1),(a//2,m-a,1),(r//2,m-r,1))
    REQ.clear();VAL.clear();walk(n,cls,0,{})
    computeall([(nn,g,t) for (nn,g),t in sorted(REQ.items())],(n-1)//2)
    v=walk(n,cls,1,{})*pow(factorial(n)%P,P-2,P)%P
    return v if v<P//2 else v-P
if __name__=='__main__':
    a=int(sys.argv[1])
    for n in map(int,sys.argv[2:]): print(n,a,nV(n,a),flush=True)
