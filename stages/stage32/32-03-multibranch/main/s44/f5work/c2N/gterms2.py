import os
# generic term generation (integrality of y-rows enforced via integ.integralize): all events (nf 0,1,2) at given points, as (mu, nf, rows) with rows (g(p), c) : g - c.z >= 0
import pickle, sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob'))
from fractions import Fraction as Fr
from lp import lp_min
D=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob','d5.pkl'),'rb'))
NV=5
def add(p,q,m=1): return tuple(a+m*b for a,b in zip(p,q))
def scal(p,m): return tuple(m*x for x in p)
ONE=tuple([Fr(0)]*NV+[Fr(1)])
def comp(f,S,T,cf):
    r=add(scal(S,f[0]),scal(T,f[1]))
    for i in range(3): r=add(r,scal(cf[i],f[2+i]))
    return add(r,scal(ONE,f[5]))
def terms_at(P0,P1,cf,sgn=1,kinds=('START','END'),nfs=(0,1,2)):
    out=[]
    for k,o in enumerate(D):
        if o['kind'] not in kinds: continue
        nf=len(o['free'])
        if nf not in nfs: continue
        sh=Fr(0) if o['kind']=='END' else Fr(1)
        S,T=add(P0,ONE,sh),add(P1,ONE,sh)
        rows=[]; bad=False
        for c in o['cons']:
            g=comp(c,S,T,cf)
            if all(x==0 for x in g[:NV]):
                if g[NV]!=0: bad=True; break
                continue
            if any(x.denominator!=1 for x in g[:NV]): raise ValueError('fractional coefficient in equality')
            if g[NV].denominator!=1: bad=True; break
            rows.append((g,(Fr(0),)*nf)); rows.append((scal(g,-1),(Fr(0),)*nf))
        if bad: continue
        need={e:(2 if e in o['ge2'] else 1) for e,_,_ in o['ys']}
        for e,f,cff in o['ys']:
            g=add(comp(f,S,T,cf),ONE,-need[e])
            c=tuple(Fr(x) for x in cff)[:nf] if nf else ()
            if nf==0 or all(x==0 for x in c):
                if all(x==0 for x in g[:NV]):
                    if g[NV]<0 or g[NV].denominator!=1: bad=True; break
                    continue
            rows.append((g,c))
        if bad: continue
        for i,fv in enumerate(o['free']):
            n_=2 if fv in o['ge2'] else 1
            c=[Fr(0)]*nf; c[i]=Fr(-1)
            rows.append((add(scal(ONE,0),ONE,-n_),tuple(c)))     # -n - (-z_i) >= 0
        mu=sgn*(o['w'] if o['kind']=='START' else -o['w'])
        from integ import integralize
        for R,rho in integralize(rows,nf):
            out.append((mu,nf,tuple(sorted(set(R)))))
    return out
def feasible(nf,rows,reg):
    A=[];b=[]
    for a,bb in reg: A.append(list(a)+[0]*nf); b.append(bb)
    for g,c in rows: A.append([-x for x in g[:NV]]+list(c)); b.append(g[NV])
    return lp_min([0]*(NV+nf),A,b)[0]!='inf'
def merge(terms,reg):
    M={}
    for mu,nf,rows in terms: M[(nf,rows)]=M.get((nf,rows),0)+mu
    return [(mu,nf,rows) for (nf,rows),mu in M.items() if mu!=0 and feasible(nf,rows,reg)]
