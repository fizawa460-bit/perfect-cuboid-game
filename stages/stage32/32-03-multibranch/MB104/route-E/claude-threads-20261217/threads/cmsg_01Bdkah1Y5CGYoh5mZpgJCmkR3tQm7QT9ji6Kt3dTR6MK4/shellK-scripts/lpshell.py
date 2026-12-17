# Joint LP for the shell weights.  One discharging parameter vector p (lpK3.P) for all boundary vertices of Omega_r;
# class n (n=2..7) = configurations whose star has a run of >= n consecutive non-Omega positions; K_n bounds the
# weight of class n, K_1 = K_f bounds all configurations (floor vertices).  For fixed lambda minimise
#   Phi = sum_n K_n (e^{lambda tau_{n+1}} - e^{lambda tau_n}),   tau_2 = 0, tau_8 = l,
# the decay rate lambda is admissible iff Phi <= 1 (renewal inequality, see sub-shellK.md).
import json, math, sys
import numpy as np
from fractions import Fraction as Fr
from lp import linprog_free
import lpK3
P=lpK3.P
CH=1+math.sqrt(2); L=math.acosh(CH); SH=math.sinh(L)
def cospsi(t,R):  # cos of the half-width of the gap of the nearest anchor (distance R) when r = R + t
    return (math.cosh(R)*CH-math.cosh(R+t))/(math.sinh(R)*SH)
def taus(R):
    """tau_n = inf{t: psi*(t) > 22.5 n deg}: for t>tau_n the gap contains >= n consecutive positions."""
    out={2:0.0}
    for n in range(3,8):
        target=math.cos(math.radians(22.5*n)); lo,hi=0.0,L
        for _ in range(200):
            m=(lo+hi)/2
            if cospsi(m,R)<target: hi=m
            else: lo=m
        out[n]=hi
    out[8]=L
    assert cospsi(1e-12,R)<math.cos(math.radians(45)), "R too small for the 2-position gap"
    return out
def build(G=False):
    C=json.load(open('confsRun.json'))
    types={}; confs=[]
    for deg in ('8','4'):
        for conf,m_all,m_G in C[deg]:
            m=m_G if G else m_all
            if m<0: continue
            const=Fr(0); ts=[]
            for f in conf:
                if f[0]=='int': const+=Fr(3,2)*(6-int(deg))+f[1]
                else:
                    key=(f[0],f[1],deg=='8'); types.setdefault(key,len(types)); ts.append(types[key])
            confs.append((deg,conf,const,ts,m))
    return types,confs
def solve(lam,R=5.0,G=False,ret=False):
    tau=taus(R); types,confs=build(G)
    nP=len(P); nT=len(types); iK={n:nP+nT+n-1 for n in range(1,8)}; nv=nP+nT+7
    A=[];b=[]
    for key,i in types.items():
        for const,co in lpK3.cands(*key):
            row=[0.0]*nv; row[nP+i]=-1
            for k,v in co.items(): row[P.index(k)]+=float(v)
            A.append(row); b.append(-float(const))
    for deg,conf,const,ts,m in confs:
        for n in range(1,min(m,7)+1):
            row=[0.0]*nv; row[iK[n]]=-1
            for i in ts: row[nP+i]+=1
            A.append(row); b.append(-float(const))
    for n in range(2,7):      # K nonincreasing (needed for the renewal argument)
        row=[0.0]*nv; row[iK[n+1]]=1; row[iK[n]]=-1; A.append(row); b.append(0.0)
    c=[0.0]*nv
    for n in range(2,8): c[iK[n]]=math.exp(lam*tau[n+1])-math.exp(lam*tau[n])
    c[iK[1]]=1e-6            # tie-break: small floor constant
    x=linprog_free(c,A,b)
    phi=sum(c[iK[n]]*x[iK[n]] for n in range(2,8))
    if ret: return phi,{n:x[iK[n]] for n in range(1,8)},{k:x[P.index(k)] for k in P},tau
    return phi
def best_rate(R=5.0,G=False):
    lo,hi=0.0,1.0
    for _ in range(40):
        m=(lo+hi)/2
        if solve(m,R,G)<=1: lo=m
        else: hi=m
    return lo
if __name__=="__main__":
    print("tau_n (R=5):",{n:round(v,4) for n,v in taus(5.0).items()})
    for G in (False,True):
        lam=best_rate(G=G); phi,K,p,tau=solve(lam,G=G,ret=True)
        Keq=1/(math.exp(lam*L)-1)
        print("G=%s rate lambda=%.5f (K=10: %.5f) equivalent constant K_eq=%.3f phi=%.6f"%(G,lam,math.log(1.1)/L,Keq,phi))
        print("   K_n:",{n:round(v,4) for n,v in K.items()}); print("   p:",{k:round(v,4) for k,v in p.items()})
