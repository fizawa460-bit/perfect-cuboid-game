#!/usr/bin/env python3
import numpy as np, itertools, sys
from collections import Counter
from identify111333 import Tracker, loop_path, match_perm, Z0
TYPE='112233'; O=[3,0,5,2,1,4]; prof=[int(c) for c in TYPE]; ang=[prof[O[k]] for k in range(6)]
def comp(a,b): return tuple(a[b[i]] for i in range(7))
def inv(a):
    r=[0]*7
    for i,v in enumerate(a): r[v]=i
    return tuple(r)
def cyc(a):
    seen=[0]*7;lens=[]
    for i in range(7):
        if not seen[i]:
            j=i;l=0
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            lens.append(l)
    return tuple(sorted(lens,reverse=True))
H0=(1,0,3,2,4,5,6)
CENT=[s for s in itertools.permutations(range(7)) if comp(comp(s,H0),inv(s))==H0]
def canonical(h):
    pairs=[];fixed=[];seen=[0]*7
    for i in range(7):
        if seen[i]: continue
        if h[0][i]==i: fixed.append(i);seen[i]=1
        else: pairs.append((i,h[0][i]));seen[i]=seen[h[0][i]]=1
    if len(pairs)!=2 or len(fixed)!=3: return None
    s=[0]*7; s[pairs[0][0]]=0;s[pairs[0][1]]=1;s[pairs[1][0]]=2;s[pairs[1][1]]=3
    for i,v in enumerate(fixed): s[v]=4+i
    s=tuple(s);si=inv(s); h=tuple(comp(comp(s,gg),si) for gg in h)
    return min(tuple(comp(comp(t,gg),inv(t)) for gg in h) for t in CENT)
reps=[tuple(tuple(int(ch) for ch in p) for p in line.split()) for line in open(f'nielsen_{TYPE}_reps.txt')]
index={g:i for i,g in enumerate(reps)}
CT={0:(1,)*7,1:(2,1,1,1,1,1),2:(2,2,1,1,1),3:(2,2,2,1)}
EXPECTED=[CT[d] for d in ang]
def identify(Usub):
    out=[]
    for start in range(0,len(Usub),500):
        Us=Usub[start:start+500]; tr=Tracker(Us); x0=tr.roots_at(Z0); allperms=[]
        for i in range(6):
            x1=tr.track(x0,loop_path(i)); perms,maxd=match_perm(x0,x1); allperms.append(perms)
        for n in range(len(Us)):
            g=[allperms[i][n] for i in range(6)]; h=tuple(g[O[k]] for k in range(6))
            if [cyc(x) for x in h]!=EXPECTED: out.append(-1);continue
            out.append(index.get(canonical(h),-2))
        print(' identify',start+len(Us),flush=True)
    return out
def legs_to_U(legs):
    U=np.zeros((len(legs),25),complex)
    for n,(a2,a1,a0,b2,b1,b0) in enumerate(legs):
        N=np.array([a0,a1,a2,1],complex); D=np.array([b0,b1,b2,1],complex)
        UU=np.zeros(8,complex); UU[1:]=np.convolve(N,N)
        V=np.zeros(8,complex); V[:7]=np.convolve(D,D)
        P=1j*(V+UU); Q=V-UU
        U[n,:8]=P; U[n,8:16]=Q
    return U
def sign_flip(lg):
    a2,a1,a0,b2,b1,b0=lg; return np.array([-a2,a1,-a0,-b2,b1,-b0])
def swap(lg):
    a2,a1,a0,b2,b1,b0=lg; k=(b0/a0)**2
    return np.array([k*b1/b0, k**2*b2/b0, k**3/b0, k*a1/a0, k**2*a2/a0, k**3/a0])
def main():
    order=np.load(f'covers{TYPE}_order.npy'); L=np.load(f'covers{TYPE}_legs.npy',allow_pickle=True).astype(complex)
    sols=np.load(f'covers{TYPE}_sols.npy')
    print('known',len(order),'missing',sorted(set(range(3080))-set(order.tolist())))
    for name,fn in [('sign',sign_flip),('swap',swap)]:
        legs2=np.array([fn(lg) for lg in L]); U=legs_to_U(legs2); cls=identify(U)
        print(name,'bad',sum(1 for c in cls if c<0),'distinct',len(set(c for c in cls if c>=0)),
              'new',sorted(set(c for c in cls if c>=0)-set(order.tolist())))
        np.save(f'sigma_{name}_classes.npy',np.array(cls)); np.save(f'sigma_{name}_legs.npy',legs2)
if __name__=='__main__': main()
