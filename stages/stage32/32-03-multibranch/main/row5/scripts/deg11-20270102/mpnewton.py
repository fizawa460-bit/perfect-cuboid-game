"""60桁の Newton（decimal の複素数）で脚を解き直し、奇数の点を出す。qtrack の出力形式（文字列の組）で返す。"""
from decimal import Decimal as Dm, getcontext
getcontext().prec=70
class C:
    __slots__=('r','i')
    def __init__(s,r,i=Dm(0)): s.r=r if isinstance(r,Dm) else Dm(r); s.i=i if isinstance(i,Dm) else Dm(i)
    def __add__(s,o): return C(s.r+o.r,s.i+o.i)
    def __sub__(s,o): return C(s.r-o.r,s.i-o.i)
    def __mul__(s,o): return C(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    def __truediv__(s,o):
        d=o.r*o.r+o.i*o.i; return C((s.r*o.r+s.i*o.i)/d,(s.i*o.r-s.r*o.i)/d)
    def __neg__(s): return C(-s.r,-s.i)
    def ab2(s): return s.r*s.r+s.i*s.i
    def s(s_,dig=40): return ('%.'+str(dig)+'e %.'+str(dig)+'e')%(s_.r,s_.i) if False else (format(s_.r,'.'+str(dig)+'e')+' '+format(s_.i,'.'+str(dig)+'e'))
Z=C(0); ONE=C(1)
def fromstr(a,b): return C(Dm(a),Dm(b))
def fromc(z): return C(Dm(float(z.real)),Dm(float(z.imag)))
def solve(A,b):
    m=len(b); A=[row[:] for row in A]; b=b[:]
    for col in range(m):
        piv=max(range(col,m),key=lambda r: A[r][col].ab2())
        A[col],A[piv]=A[piv],A[col]; b[col],b[piv]=b[piv],b[col]
        inv=ONE/A[col][col]
        for r in range(col+1,m):
            f=A[r][col]*inv
            if f.r==0 and f.i==0: continue
            Ar=A[r]; Ac=A[col]
            for j in range(col,m): Ar[j]=Ar[j]-f*Ac[j]
            b[r]=b[r]-f*b[col]
    x=[Z]*m
    for r in range(m-1,-1,-1):
        s=b[r]
        for j in range(r+1,m): s=s-A[r][j]*x[j]
        x[r]=s/A[r][r]
    return x
def FJ(u,n,ys,fixed,L,W):
    K=len(ys); m=2*(n+1)+K-3; p=u[:n+1]; q=u[n+1:2*n+2]; c=fixed+u[2*n+2:]
    F=[Z]*m; J=[[Z]*m for _ in range(m)]
    for k in range(K):
        y=ys[k]; y0,y1=W[y]
        V=[ONE]
        for i in range(n): V.append(V[-1]*c[k])
        D=[Z]+[C(i)*V[i-1] for i in range(1,n+1)]
        D2=[Z,Z]+[C(i*(i-1))*V[i-2] for i in range(2,n+1)]
        Pv=Qv=Pd=Qd=Pdd=Qdd=Z
        for i in range(n+1):
            Pv=Pv+V[i]*p[i]; Qv=Qv+V[i]*q[i]; Pd=Pd+D[i]*p[i]; Qd=Qd+D[i]*q[i]; Pdd=Pdd+D2[i]*p[i]; Qdd=Qdd+D2[i]*q[i]
        F[k]=y1*Pv-y0*Qv; F[K+k]=y1*Pd-y0*Qd
        for i in range(n+1):
            J[k][i]=y1*V[i]; J[k][n+1+i]=-(y0*V[i]); J[K+k][i]=y1*D[i]; J[K+k][n+1+i]=-(y0*D[i])
        if k>=3:
            J[k][2*n+2+k-3]=y1*Pd-y0*Qd; J[K+k][2*n+2+k-3]=y1*Pdd-y0*Qdd
    s=Z
    for i in range(2*n+2): s=s+u[i]*L[i]
    F[2*K]=s-ONE
    for i in range(2*n+2): J[2*K][i]=L[i]
    return F,J
def newton(u,n,ys,fixed,L,W,its=12):
    for it in range(its):
        F,J=FJ(u,n,ys,fixed,L,W); dx=solve(J,F)
        u=[a-b for a,b in zip(u,dx)]
        nd=max(d.ab2() for d in dx).sqrt()
        if nd<Dm('1e-58'): break
    return u,nd
def oddpoints(u,n,ys,fixed,W,labels):
    K=len(ys); p=u[:n+1]; q=u[n+1:2*n+2]; c=fixed+u[2*n+2:]; out={}
    for y in labels:
        y0,y1=W[y]; g=[y1*p[i]-y0*q[i] for i in range(n+1)]; deg=n
        for k in range(K):
            if ys[k]!=y: continue
            for _ in range(2):
                h=[Z]*deg; h[deg-1]=g[deg]
                for i in range(deg-1,0,-1): h[i-1]=g[i]+c[k]*h[i]
                g=h; deg-=1
        mx=max(x.ab2() for x in g[:deg+1])
        while deg>0 and g[deg].ab2()<mx*Dm('1e-80'): deg-=1
        import cmath
        z=[fromc(0.4*cmath.exp(1j*(0.7+2*cmath.pi*i/max(deg,1)))*(1+0.1*i)) for i in range(deg)]
        for it in range(500):
            ch=Dm(0)
            for i in range(deg):
                v=g[deg]
                for j in range(deg-1,-1,-1): v=v*z[i]+g[j]
                den=g[deg]
                for j in range(deg):
                    if j!=i: den=den*(z[i]-z[j])
                dz=v/den; z[i]=z[i]-dz; ch=max(ch,dz.ab2())
            if ch<Dm('1e-110'): break
        out[y]=z
    return out
