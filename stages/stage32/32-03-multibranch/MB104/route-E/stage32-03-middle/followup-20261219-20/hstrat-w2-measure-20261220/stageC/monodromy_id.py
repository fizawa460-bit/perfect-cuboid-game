#!/usr/bin/env python3
"""Identify Nielsen tuple of a numeric cover by tracking preimages around
loops around branch values. Base point z0, paths: segment to near B_i,
small circle around B_i, segment back. For B=inf use large circle."""
import numpy as np
from twist_hunt import load_system, Bvals
from mono_own import theta_of

def roots_at(p,q,z):
    # P - z Q = 0 ; z=inf -> Q=0
    if np.isinf(z):
        f=q[::-1]
    else:
        f=(p-z*q)[::-1]
    f=np.trim_zeros(np.where(np.abs(f)<1e-12*np.abs(f).max(),0,f),'f')
    r=list(np.roots(f))
    while len(r)<7: r.append(np.inf+0j)
    return np.array(r)

def track_roots(p,q,zpath,x0):
    x=x0.copy()
    # derivatives coefficients
    pd=np.array([k*p[k] for k in range(1,8)]+[0],complex)  # low->high, deg<=6 padded
    qd=np.array([k*q[k] for k in range(1,8)]+[0],complex)
    def val(c,xx):
        # c low->high length8
        return sum(c[k]*xx**k for k in range(len(c)))
    for za,zb in zip(zpath[:-1],zpath[1:]):
        # substeps
        nsub=8
        for s in range(1,nsub+1):
            z=za+(zb-za)*s/nsub
            dz=(zb-za)/nsub
            for it in range(20):
                if np.isinf(z):
                    F=val(q,x); dF=val(qd,x)
                else:
                    F=val(p,x)-z*val(q,x); dF=val(pd,x)-z*val(qd,x)
                step=F/dF
                x=x-step
                if np.max(np.abs(step))<1e-13: break
    return x

def loop_path(z0,Bi,r=0.25,ang=0.7,ncirc=24):
    if np.isinf(Bi):
        # go out to large circle, loop around inf (i.e. around all finite), return
        R=4.0
        P=R*np.exp(1j*ang)
        pts=[z0]
        for t in np.linspace(0,1,9)[1:]: pts.append(z0*(1-t)+P*t)
        for k in range(1,ncirc+1): pts.append(R*np.exp(1j*(ang+2*np.pi*k/ncirc)))
        for t in np.linspace(0,1,9)[1:]: pts.append(P*(1-t)+z0*t)
        return pts
    P=Bi+r*np.exp(1j*ang)
    pts=[z0]
    for t in np.linspace(0,1,9)[1:]: pts.append(z0*(1-t)+P*t)
    for k in range(1,ncirc+1): pts.append(Bi+r*np.exp(1j*(ang+2*np.pi*k/ncirc)))
    for t in np.linspace(0,1,9)[1:]: pts.append(P*(1-t)+z0*t)
    return pts

def tuple_of_cover(u,z0=0.37+0.21j):
    p,q=u[:8],u[8:16]
    x0=roots_at(p,q,z0)
    gens=[]
    for Bi in Bvals:
        path=loop_path(z0,Bi)
        x1=track_roots(p,q,path,x0)
        # match x1 to x0
        perm=[]
        used=set()
        for v in x1:
            d=[abs(v-x0[k]) if np.isfinite(v) and np.isfinite(x0[k]) else (0 if not np.isfinite(v) and not np.isfinite(x0[k]) else 9) for k in range(7)]
            k=int(np.argmin(d)); perm.append(k); used.add(k)
        gens.append(tuple(perm))
    return gens,x0

def cycle_type(a):
    seen=[0]*7; lens=[]
    for i in range(7):
        if not seen[i]:
            j=i;l=0
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            lens.append(l)
    return tuple(sorted(lens,reverse=True))

if __name__=='__main__':
    S,U,L=load_system('mono_sols_111333_polished.npy')
    for idx in range(5):
        gens,x0=tuple_of_cover(U[idx])
        print(idx,'theta a1',theta_of(S,U[idx])[1])
        for Bi,g in zip(Bvals,gens):
            print('  B',Bi,'perm',g,'type',cycle_type(g))
