import sys
from functools import lru_cache
from math import comb
from fast import parts, fromquot, fdim, content, chiq, beta, frombeta
P=4611686018427387847
K=3  # D[k]=chi(2^k,1^{s-2k}), k<=K ; X[j]=chi(2^{s/2-j},1^{2j}), j<=K
@lru_cache(None)
def chid(nu,k):
    if k==0: return fdim(nu)
    L=len(nu)+2; B=beta(nu,L); S=set(B); t=0
    for b in B:
        if b>=2 and (b-2) not in S:
            sg=-1 if (b-1) in S else 1
            nb=[x for x in B if x!=b]+[b-2]
            t+=sg*chid(frombeta(nb),k-1)
    return t
smax=int(sys.argv[1]); out=sys.argv[2] if len(sys.argv)>2 else 'E2.txt'
with open(out,'w') as fo:
    for s in range(0,smax+1,2):
        L=[]
        for a in range(s//2+1):
            for p in parts(a):
                for q in parts(s//2-a): L.append(fromquot((),(p,q),2))
        fo.write('%d %d\n'%(s,len(L)))
        for nu in L:
            D=[chid(nu,k)%P for k in range(s//2+1)]
            fo.write('%d %s %s\n'%(len(nu),' '.join(map(str,nu)),' '.join(map(str,D))))
        print(s,len(L),flush=True)
        pass
