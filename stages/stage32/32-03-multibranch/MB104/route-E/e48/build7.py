# robust loader (no mpmath refine): odd fibre points = isolated roots of y1*p-y0*q (double-root clusters dropped)
import sys,os,pickle,glob,time
import numpy as np
H='/tmp/g4'; D='/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0'
sys.path.insert(0,D+'/numeric-upto5-20261118')
from common import BP,AUT
from covers import invariant
def analyse2(p,q,n,prof):
    s=np.abs(np.concatenate([p,q])).max(); p=p/s; q=q/s; out={}
    for y in range(6):
        f=(BP[y][1]*p-BP[y][0]*q)[::-1]
        k=0
        while k<len(f)-1 and abs(f[k])<1e-7*np.abs(f).max(): k+=1
        r=list(np.roots(f[k:])) if len(f)-k>1 else []
        odd=[None]*(k%2)+[]; used=[False]*len(r); dbl=[]
        for i in range(len(r)):
            if used[i]: continue
            near=[j for j in range(len(r)) if j!=i and not used[j] and abs(r[i]-r[j])<1e-4*(1+abs(r[i]))]
            if near:
                assert len(near)==1,(y,r); used[i]=used[near[0]]=True; dbl.append((r[i]+r[near[0]])/2)
            else: used[i]=True; odd.append(complex(r[i]))
        dbl=dbl+[None]*(k//2)
        assert len(odd)==n-2*prof[y] and len(dbl)==prof[y],(y,len(odd),prof,k)
        out[y]=(odd,dbl)
    return out
SKIP=[]
def full(n):
    allc=[]
    dd='/mnt/project-files/deg7covers'
    for fn in sorted(glob.glob(dd+f'/cov_{n}_*.pkl')):
        d=pickle.load(open(fn,'rb')); prof=d['prof']
        for x,aut in d['covers']:
            p,q=x[:n+1],x[n+1:]
            try: an=analyse2(p,q,n,prof)
            except AssertionError: SKIP.append(fn); continue
            for M,perm in AUT:
                allc.append((M[0,0]*p+M[0,1]*q,M[1,0]*p+M[1,1]*q,{perm[y]:an[y] for y in range(6)}))
    inv=np.array([invariant(c[2]) for c in allc]); o=np.argsort(inv[:,0].real); used=np.zeros(len(allc),bool); keep=[]
    r0=inv[o,0].real
    for a in range(len(o)):
        i=o[a]
        if used[i]: continue
        used[i]=True; keep.append(allc[i]); b=a+1
        while b<len(o) and r0[b]-r0[a]<1e-7*(1+abs(r0[a])):
            j=o[b]
            if not used[j] and np.abs(inv[j]-inv[i]).max()<1e-7*(1+np.abs(inv[i]).max()): used[j]=True
            b+=1
    return keep
if __name__=='__main__':
    n=int(sys.argv[1]); t=time.time(); K=full(n)
    pickle.dump(K,open(f'{H}/all2_{n}.pkl' if len(sys.argv)>2 else f'{H}/all_{n}.pkl','wb')); print(n,len(K),time.time()-t)
