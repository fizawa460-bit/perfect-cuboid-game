# Lemma C0 with good radius rg: min over nontrivial k in Delta(2,3,8)^+ of max displacement over
# (a) the inscribed disk B(M, rg - l/2), (b) the lens B(v1,rg) cap B(v2,rg). Disk model, v1=0, M on real axis.
import numpy as np, math, itertools
pi=math.pi; L=math.acosh(1+math.sqrt(2))
def mob_rot(theta): # rotation about 0
    return np.array([[np.exp(1j*theta/2),0],[0,np.exp(-1j*theta/2)]])
def mob_trans(d): # translation along real axis by d
    return np.array([[math.cosh(d/2),math.sinh(d/2)],[math.sinh(d/2),math.cosh(d/2)]],dtype=complex)
def conj(A,B): return A@B@np.linalg.inv(A)
R8=mob_rot(2*pi/8)
H=conj(mob_trans(L/2),mob_rot(pi))   # half-turn about M (at hyperbolic distance l/2 on real axis)
def norm(A):
    A=A/np.sqrt(np.linalg.det(A))
    # canonical sign
    k=np.argmax(np.abs(A.flatten()))
    if A.flatten()[k].real<0 or (abs(A.flatten()[k].real)<1e-12 and A.flatten()[k].imag<0): A=-A
    return A
def key(A): return tuple(np.round(norm(A).flatten(),7))
gens=[R8,np.linalg.inv(R8),H]
elems={key(np.eye(2)):np.eye(2,dtype=complex)}
frontier=[np.eye(2,dtype=complex)]
import sys
DEPTH=int(sys.argv[1]) if len(sys.argv)>1 else 14
for depth in range(DEPTH):
    nf=[]
    for A in frontier:
        for g in gens:
            B=norm(A@g)
            if abs(B[0,1])>0.9999*abs(B[0,0])*0+50: continue
            k=key(B)
            if k not in elems:
                elems[k]=B; nf.append(B)
    frontier=nf
print("elements",len(elems))
def act(A,z): return (A[0,0]*z+A[0,1])/(A[1,0]*z+A[1,1])
def hd(z,w): return 2*np.arctanh(np.abs((z-w)/(1-np.conj(w)*z)))
def tdisk(d): return np.tanh(d/2)
def lens_pts(rg,n=60):
    v2=tdisk(L)
    xs=np.linspace(-1,1,2*n); pts=[]
    # sample in polar about M
    M=tdisk(L/2)
    for r in np.linspace(0,rg,n):
        for th in np.linspace(0,2*pi,4*n,endpoint=False):
            z0=tdisk(r)*np.exp(1j*th)
            z=act(mob_trans(L/2),z0)
            if hd(z,0)<=rg and hd(z,v2)<=rg: pts.append(z)
    return np.array(pts)
def disk_pts(rho,n=40):
    pts=[]
    for r in np.linspace(0,rho,n):
        for th in np.linspace(0,2*pi,4*n,endpoint=False):
            pts.append(act(mob_trans(L/2),tdisk(r)*np.exp(1j*th)))
    return np.array(pts)
Es=[A for k,A in elems.items() if not np.allclose(norm(A),np.eye(2),atol=1e-6)]
def mindisp(pts):
    best=(9,None)
    for A in Es:
        d=hd(act(A,pts),pts).max()
        if d<best[0]: best=(d,A)
    return best
for rg in ((1.0,1.15,1.2) if DEPTH!=14 else (1.0,1.05,1.1,1.15,1.2,1.25,1.3)):
    dD,AD=mindisp(disk_pts(rg-L/2)); dL,AL=mindisp(lens_pts(rg))
    face=2*math.asinh(math.sin(pi/3)*math.sinh(rg-math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))))
    print("rg=%.2f  C0-disk eps<%.4f (2rho=%.4f)  C0-lens eps<%.4f  face %.4f"%(rg,dD/2,rg-L/2,dL/2,face))
