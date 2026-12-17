import sys
from math import comb
from fast import parts, fromquot, fdim, content, chiq
P=2305843009213693951
smax=int(sys.argv[1])
with open('E.txt','w') as fo:
    for s in range(0,smax+1,2):
        L=[]
        for a in range(s//2+1):
            for p in parts(a):
                for q in parts(s//2-a): L.append(fromquot((),(p,q),2))
        fo.write('%d %d\n'%(s,len(L)))
        for nu in L:
            f=fdim(nu)
            fc=f*content(nu)//comb(s,2) if s>=2 else f
            X0=chiq(nu,s//2,0)
            X2=chiq(nu,s//2-1,2) if s>=2 else f
            fo.write('%d %s %d %d %d %d\n'%(len(nu),' '.join(map(str,nu)),f%P,fc%P,X0%P,X2%P))
        print(s,len(L),flush=True)
        fdim.cache_clear(); chiq.cache_clear()
