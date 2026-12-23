import pickle, sys, itertools, os
from fractions import Fraction as Fr
from math import lcm
from eng import Eng, build_terms
from collections import defaultdict
D=pickle.load(open('d5.pkl','rb'))
G2,resid=pickle.load(open(os.environ.get('GRP','groups_rat.pkl'),'rb'))
NV=5; E=Eng(NV)
byg=defaultdict(list)
for k,o in enumerate(D): byg[o['g']].append(k)
def unit(i,m=1,c=0):
    v=[Fr(0)]*(NV+1); v[i]=Fr(m); v[NV]=Fr(c); return tuple(v)
import os
JS=int(os.environ.get('JS','40'))
def write(name,members):
    D2=[]
    den=1
    for h,v in members.items(): den=lcm(den,v.denominator)
    idx=[];mu=[]
    for h,v in members.items():
        for k in byg[h]:
            w=D[k]['w']*int(v*den)
            if D[k]['kind']=='START' and len(D[k]['free'])==2:
                for j in range(JS):
                    D2.append(dict(D[k],_slice=j)); idx.append(len(D)+len(D2)-1); mu.append(w)
                continue
            idx.append(k); mu.append(w if D[k]['kind']=='START' else -w)
    files=[]
    for r in itertools.product((0,1),repeat=5):
        sig=unit(0,2,r[0]); tau=unit(1,2,r[1]); cf=[unit(2+i,2,r[2+i]) for i in range(3)]
        def site(kind,sig=sig,tau=tau):
            sh=Fr(0) if kind=='END' else Fr(1)
            S=tuple(2*x for x in sig); S=S[:NV]+(S[NV]+sh,)
            T=tuple(2*x for x in tau); T=T[:NV]+(T[NV]+sh,)
            return S,T
        T=build_terms(D+D2,idx,mu,NV,site,cforms=cf)
        add=lambda p,q,m=1: tuple(a+m*b for a,b in zip(p,q))
        dom=[E.ge(sig),E.ge(tau),E.ge(cf[0],1),E.ge(add(cf[1],cf[0],-1)),E.ge(add(cf[2],cf[1],-1))]
        walls=[]
        for a in (1,-1):
            for b in (1,-1):
                for c in (1,-1):
                    h=add(add(sig,tau),add(add(scal(cf[0],a),scal(cf[1],b)),scal(cf[2],c)),-1)
                    h=h[:NV]+(h[NV]+1,)
                    walls.append(h)
        fn=f'/tmp/c_{name}_{"".join(map(str,r))}.pkl'
        pickle.dump((T,dom,walls),open(fn,'wb')); files.append(fn)
    return files
def scal(p,m): return tuple(m*x for x in p)
if __name__=="__main__":
    mode,i=sys.argv[1],int(sys.argv[2])
    mem=G2[i] if mode=='group' else {i:Fr(1)}
    for f in write(('g' if mode=='group' else 'h')+str(i),mem): print(f)
