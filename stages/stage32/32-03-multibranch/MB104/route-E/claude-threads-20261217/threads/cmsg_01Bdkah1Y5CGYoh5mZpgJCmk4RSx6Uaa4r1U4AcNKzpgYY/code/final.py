P=[2**61-1,10**9+7,998244353]
def load(fn,names):
    D={}
    for l in open(fn):
        a=l.split()
        if a[0] in names: D.setdefault(a[0],{})[int(a[1])]=[int(x) for x in a[3:6]]
    return D
D=load('results.txt',['U','V']); D.update(load('sneg/res.txt',['P1','B0']))
J=min(max(D[k]) for k in D)+1
print('J',J,'-> d up to',4*(J-1)+1)
def r(k):
    c=0
    n=0
    while 4*n*n<=k:
        m2=k-4*n*n; s=int(round(m2**0.5))
        if s*s==m2 and s%2==1: c+= (2 if n else 1)*2  # +-n, +-s
        n+=1
    return c//2
def sig(n): return sum(e for e in range(1,n+1) if n%e==0)
ok=True
for i,p in enumerate(P):
    s=lambda k:[D[k][j][i]%p for j in range(J)]
    U,V,P1,B0=s('U'),s('V'),s('P1'),s('B0')
    inv=[0]*J; inv[0]=pow(U[0],p-2,p)
    for j in range(1,J):
        inv[j]=(-sum(U[k]*inv[j-k] for k in range(1,j+1))*inv[0])%p
    mul=lambda a,b:[sum(a[k]*b[j-k] for k in range(j+1))%p for j in range(J)]
    i3=pow(3,p-2,p)
    Hc=[x*i3%p for x in mul(P1,inv)]; Vc=mul(V,inv); Bc=mul(B0,inv)
    S=[(Hc[j]+x)%p for j,x in enumerate(mul(Vc,Bc))]
    for j in range(J):
        d=4*j+1
        if Vc[j]!=r(d)%p: ok=False; print('Vc fail',p,d)
        t=8*sum(n*sig(n)*r(d-4*n) for n in range(1,j+1))
        if S[j]!=t%p: ok=False; print('S fail',p,d,S[j],t)
    if i==0: print('sample S', [ (4*j+1, 8*sum(n*sig(n)*r(4*j+1-4*n) for n in range(1,j+1))) for j in range(J)][:8])
print('ALL OK' if ok else 'FAIL')
