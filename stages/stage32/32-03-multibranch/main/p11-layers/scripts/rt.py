"""Root-coordinate tracker for p=11 legs of type (0,1,4,5) at zeta=(1,-1,i,-i).
f(x) = x * prod(x-r_i)^2 / prod(x-s_i)^2   (r: zeros of N, s: zeros of D; f ~ x at infinity)
Unknowns v = r(5), s(5), and for zeta_j (j=1,2,3): alpha_j (k_j critical points), beta_j (11-2k_j simple preimages).
Equations: f(alpha)/zeta - 1 = 0, f'/f(alpha) = 0, f(beta)/zeta - 1 = 0.  33 x 33.
Step control in the scale-invariant metric |dx_i| / (distance from x_i to the nearest other point)."""
import flint
from flint import acb, arb, acb_poly, acb_mat, ctx
ctx.prec=500
P=11; M=5; KS=[0,1,4,5]; ACT=[1,2,3]
OFF={}; _i=2*M
for j in ACT: OFF[j]=_i; _i+=P-KS[j]
NU=_i
ZB=[acb(1),acb(-1),acb(0,1),acb(0,-1)]
def mid(x): return x.mid()
def ab(x): return float(abs(x).mid())
def rows_layout():
    L=[]  # (kind, var index, j)
    for j in ACT:
        o=OFF[j]; k=KS[j]
        for a in range(k): L.append(('f',o+a,j)); L.append(('c',o+a,j))
        for b in range(P-2*k): L.append(('f',o+k+b,j))
    return L
ROWS=rows_layout()
def eqs_J(v,z,needJ=True):
    r=v[:M]; s=v[M:2*M]
    F=[]; J=acb_mat(NU,NU) if needJ else None
    cache={}
    for row,(kind,i,j) in enumerate(ROWS):
        x=v[i]
        if i not in cache:
            dr=[x-ri for ri in r]; ds=[x-si for si in s]
            f=x
            for d in dr: f*=d*d
            for d in ds: f/=d*d
            g=1/x+sum(2/d for d in dr)-sum(2/d for d in ds)
            cache[i]=(dr,ds,f,g)
        dr,ds,f,g=cache[i]
        if kind=='f':
            q=f/z[j]; F.append(q-1)
            if needJ:
                J[row,i]=q*g
                for t in range(M): J[row,t]=q*(-2/dr[t]); J[row,M+t]=q*(2/ds[t])
        else:
            F.append(g)
            if needJ:
                J[row,i]=-1/(x*x)-sum(2/(d*d) for d in dr)+sum(2/(d*d) for d in ds)
                for t in range(M): J[row,t]=2/(dr[t]*dr[t]); J[row,M+t]=-2/(ds[t]*ds[t])
    return F,J
def rhs_t(v,z,dz):
    # J vdot = -dE/dt ; dE/dt = -(f/z^2) z' for 'f' rows
    out=[]
    r=v[:M]; s=v[M:2*M]
    for kind,i,j in ROWS:
        if kind=='c': out.append(acb(0)); continue
        x=v[i]; f=x
        for ri in r: f*=(x-ri)**2
        for si in s: f/=(x-si)**2
        out.append(f/(z[j]*z[j])*dz[j])
    return out
def solve(J,b):
    r=J.solve(acb_mat([[x] for x in b])); return [mid(r[i,0]) for i in range(len(b))]
def scales(v):
    pts=[acb(0)]+list(v); sc=[]
    for i,x in enumerate(v):
        m=min(ab(x-q) for k,q in enumerate(pts) if k!=i+1)
        sc.append(m+1e-300)
    return sc
def serr(a,b,sc=None):
    sc=sc or scales(b)
    return max(ab(x-y)/c for x,y,c in zip(a,b,sc))
def newton(v,z,it=8,tol=1e-25):
    for n in range(it):
        F,J=eqs_J(v,z)
        try: dv=solve(J,[-f for f in F])
        except Exception: return v,False,n
        sc=scales(v)
        v=[mid(a+b) for a,b in zip(v,dv)]
        e=max(ab(d)/c for d,c in zip(dv,sc))
        if e<tol: return v,True,n+1
        if e>0.5: return v,False,n+1
    return v,False,it
def vel(v,z,dz):
    F,J=eqs_J(v,z); return solve(J,rhs_t(v,z,dz))
def track(v,zf,maxit=2000,verb=False,hmax=0.15,hmin=1e-9,ctol=1e-2):
    s=0.0;h=0.02;it=0
    ax=lambda u,k,a:[mid(x+a*y) for x,y in zip(u,k)]
    while s<1-1e-15:
        it+=1
        if it>maxit: return None,('maxit',s,it,min(scales(v)))
        h=min(h,1-s)
        ok=False
        try:
            z0,d0=zf(s); k1=vel(v,z0,d0)
            z1,d1=zf(s+h/2); k2=vel(ax(v,k1,h/2),z1,d1); k3=vel(ax(v,k2,h/2),z1,d1)
            z2,d2=zf(s+h); k4=vel(ax(v,k3,h),z2,d2)
            vp=[mid(a+h*(p+2*q+2*r+t)/6) for a,p,q,r,t in zip(v,k1,k2,k3,k4)]
            sc=scales(v)
            x,ok,_=newton(vp,z2,it=6,tol=1e-22)
            if ok: ok = serr(x,vp,sc)<ctol
        except Exception:
            ok=False
        if ok:
            v=x;s+=h;h=min(h*1.6,hmax)
            if verb and it%10==0: print('  s %.5f h %.2e it %d'%(s,h,it),flush=True)
        else:
            h/=2
            if h<hmin: return None,('h',s,it,min(scales(v)))
    return v,it
def coeffs_from_roots(rs):
    p=acb_poly.from_roots(rs); return [p[i] for i in range(len(rs))]
def key(v):
    N=coeffs_from_roots(v[:M]); D=coeffs_from_roots(v[M:2*M])
    return tuple((x.real.mid().str(25,radius=False),x.imag.mid().str(25,radius=False)) for x in N+D)
def ser(v): return [(x.real.mid().str(150,radius=False),x.imag.mid().str(150,radius=False)) for x in v]
def deser(s): return [acb(arb(a),arb(b)) for a,b in s]
