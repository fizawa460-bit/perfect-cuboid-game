import numpy as np, sys
p=7; m=3; pat=[0,0,3,3]
Bv=[1,-1,1j,-1j]; bl=np.array([Bv[k] for k in range(4) for _ in range(pat[k])]); nd=len(bl)
c=np.array([1,0,-1098172/7**8,0,-787059870/7**17,0,-2987633726444/7**26,0,-1/7**35])
roots=np.roots(c); print(np.abs(roots))
def res(z,a0):
    a=np.r_[a0,z[:m-1]]; b=z[m-1:2*m-1]; R=z[2*m-1:]
    N=lambda x: x**3+a[2]*x**2+a[1]*x+a[0]; dN=lambda x:3*x**2+2*a[2]*x+a[1]
    D=lambda x: x**3+b[2]*x**2+b[1]*x+b[0]; dD=lambda x:3*x**2+2*b[2]*x+b[1]
    G=R*N(R)**2-bl*D(R)**2; H=N(R)**2+2*R*N(R)*dN(R)-2*bl*D(R)*dD(R)
    return np.r_[G,H]
def jac(z,a0,h=1e-7):
    f0=res(z,a0); J=np.zeros((len(f0),len(z)),complex)
    for k in range(len(z)):
        dz=np.zeros(len(z),complex); dz[k]=h*max(1,abs(z[k])); J[:,k]=(res(z+dz,a0)-f0)/dz[k]
    return f0,J
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
k=int(sys.argv[1]); a0=roots[k]; best=None
for t in range(4000):
    sc=rng.choice([0.05,0.2,0.5,1,2])
    z=(rng.normal(size=2*m-1+nd)+1j*rng.normal(size=2*m-1+nd))*sc
    for it in range(60):
        f,J=jac(z,a0); dz=np.linalg.lstsq(J,f,rcond=None)[0]
        lam=1; nf=np.linalg.norm(f)
        while lam>1e-3:
            zn=z-lam*dz
            if np.linalg.norm(res(zn,a0))<nf: break
            lam/=2
        z=zn
        if np.linalg.norm(res(z,a0))<1e-12: break
    r=np.linalg.norm(res(z,a0))
    if r<1e-11:
        R=z[2*m-1:]
        sys.path.insert(0,'/home/user/scripts'); from chk import valid
        if valid(np.r_[a0,z[:m-1],z[m-1:2*m-1]],m,(0,0,3,3)):
            print('found',t,a0,'b0',z[m-1],'z',z[:2*m-1],flush=True); np.save('legB_%d.npy'%k,z); break
