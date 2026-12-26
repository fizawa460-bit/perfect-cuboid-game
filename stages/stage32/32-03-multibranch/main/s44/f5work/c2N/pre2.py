import os
# preprocess a 2D-part instance: keep S terms at L (generic, no param equalities), all E terms
import pickle, sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob'))
from fractions import Fraction as Fr
from lp import lp_min
D=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pcjob','d5.pkl'),'rb'))
NV=5
def nk(k):
    o=D[k]; return [2 if f in o['ge2'] else 1 for f in o['free']]
def canon(t,src):
    eqs=[]
    for g in t['eqs']:
        nz=[x for x in g if x!=0]; s=1 if nz[0]>0 else -1
        eqs.append(tuple(s*x for x in g))
    n=nk(t['k'])
    ys=[(tuple(g),tuple(c)) for g,c in t['ys']]
    # implicit lower bounds on free vars: z_i >= n_i  <=>  (-n_i) - (-e_i).z >= 0
    z=tuple([Fr(0)]*NV)
    ys.append((z+(Fr(-n[0]),),(Fr(-1),Fr(0)))); ys.append((z+(Fr(-n[1]),),(Fr(0),Fr(-1))))
    rows=[]
    for g,c in ys:
        if c==(0,0):
            if all(x==0 for x in g[:NV]):
                if g[NV]<0: return None
                continue
        rows.append((g,c))
    return (tuple(sorted(set(eqs))),tuple(sorted(set(rows))))
def feasible(key,reg):
    eqs,ys=key; A=[];b=[]
    for a,bb in reg: A.append(list(a)+[0,0]); b.append(bb)
    for g in eqs:
        A.append(list(g[:NV])+[0,0]); b.append(-g[NV]); A.append([-x for x in g[:NV]]+[0,0]); b.append(g[NV])
    for g,c in ys: A.append([-x for x in g[:NV]]+[c[0],c[1]]); b.append(g[NV])
    return lp_min([0]*(NV+2),A,b)[0]!='inf'
def prep(fn, keep_S_eq=False):
    terms,reg=pickle.load(open(fn,'rb'))
    nL=None
    M={}
    for i,t in enumerate(terms):
        k=canon(t,None)
        if k is None: continue
        M[k]=M.get(k,0)+t['mu']
    out=[]
    Eeqs=[set(k[0]) for k,mu in M.items() if mu<0 and k[0]]
    for k,mu in M.items():
        if mu>0 and k[0]:
            if not keep_S_eq: continue
            # a start living on a hyperplane is only needed where an end on the same hyperplane lives
            if not any(set(k[0])<=e for e in Eeqs): continue
        if mu!=0 and feasible(k,reg): out.append((k,mu))
    return out,reg
if __name__=='__main__':
    out,reg=prep(sys.argv[1])
    print(len(out),'S',sum(1 for k,m in out if m>0),'E',sum(1 for k,m in out if m<0),'E with eqs',sum(1 for k,m in out if m<0 and k[0]))
