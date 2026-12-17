# y-count LP.  y(Omega) := #smooth - #cone.  Gauss-Bonnet on D' gives, per seedless component H,
#   2 y_H = sum_Z Q_Z - 12 + sum_{interior b}(6 - deg b)            (no cone inequality, no factor 3/2, no e)
# so each fan gets alpha/2 instead of (3/2)alpha + e  (alpha = its circle allocation, lpK3 candidates),
# a singleton/pair component keeps the direct candidate 1/4 (y_H <= |H|), an interior b gets (6-deg)/2.
# Shell vertices (d_P(b) < r <= Lambda - l) are smooth and all their Omega_r-neighbours are smooth (cone points of
# Omega_r are anchors of A_T outside P, hence at distance >= Lambda from P).  Classes n = 2..7 as in lpshell.py,
# restricted to smooth b without 'C' labels; K_f (floor vertices) over all configurations.
import json, math, sys
from fractions import Fraction as Fr
from lp import linprog_free
import lpK3
from lpshell import taus, L
P=lpK3.P; h=Fr(3,2)
def ycands(j,pat,bsm):
    e=pat.count('C'); out=[]
    for const,co in lpK3.cands(j,pat,bsm):
        if j==2 and const==Fr(1,4) and not co: out.append((Fr(1,4),{})); continue   # singleton / H-pair, direct
        out.append(((const-e)/3,{k:v/3 for k,v in co.items()}))
    return out
def build(shell_only_smoothS=True):
    C=json.load(open('confsRun.json'))
    types={}; confs=[]
    for deg in ('8','4'):
        for conf,m_all,m_G in C[deg]:
            const=Fr(0); ts=[]; hasC=False
            for f in conf:
                if f[0]=='int': const+=Fr(6-int(deg),2); hasC|=f[1]>0
                else:
                    key=(f[0],f[1],deg=='8'); types.setdefault(key,len(types)); ts.append(types[key]); hasC|=('C' in f[1])
            shell = (deg=='8') and not hasC
            confs.append((deg,conf,const,ts,m_all if shell else 0))
    return types,confs
def solve(lam,R=5.0,ret=False,fl=1e-3):
    tau=taus(R); types,confs=build()
    nP=len(P); nT=len(types); iK={n:nP+nT+n-1 for n in range(1,8)}; nv=nP+nT+7
    A=[];b=[]
    for key,i in types.items():
        for const,co in ycands(*key):
            row=[0.0]*nv; row[nP+i]=-1
            for k,v in co.items(): row[P.index(k)]+=float(v)
            A.append(row); b.append(-float(const))
    for deg,conf,const,ts,m in confs:
        for n in [1]+list(range(2,min(m,7)+1)):
            row=[0.0]*nv; row[iK[n]]=-1
            for i in ts: row[nP+i]+=1
            A.append(row); b.append(-float(const))
    row=[0.0]*nv; row[P.index('t')]=-1; A.append(row); b.append(0.0)   # transfer t >= 0 (audit-seedless2)
    for n in range(2,7):
        row=[0.0]*nv; row[iK[n+1]]=1; row[iK[n]]=-1; A.append(row); b.append(0.0)
    c=[0.0]*nv
    for n in range(2,8): c[iK[n]]=math.exp(lam*tau[n+1])-math.exp(lam*tau[n])
    c[iK[1]]=fl
    x=linprog_free(c,A,b)
    phi=sum(c[iK[n]]*x[iK[n]] for n in range(2,8))
    if ret: return phi,{n:x[iK[n]] for n in range(1,8)},{k:x[P.index(k)] for k in P},tau
    return phi
def best_rate(R=5.0):
    lo,hi=0.0,3.0
    for _ in range(30):
        m=(lo+hi)/2
        if solve(m,R)<=1: lo=m
        else: hi=m
    return lo
if __name__=="__main__":
    lam=best_rate(); phi,K,p,tau=solve(lam,ret=True)
    print("y-count: rate lambda=%.5f  K_eq=%.4f  phi=%.6f"%(lam,1/(math.exp(lam*L)-1),phi))
    print("  K_n:",{n:round(v,4) for n,v in K.items()}); print("  p:",{k:round(v,4) for k,v in p.items()})
