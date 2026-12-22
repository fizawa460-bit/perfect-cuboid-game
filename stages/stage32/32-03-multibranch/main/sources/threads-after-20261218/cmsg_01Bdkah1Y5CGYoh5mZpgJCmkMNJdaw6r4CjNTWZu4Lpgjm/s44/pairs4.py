import sys
from nb2 import elems,cs
from collections import Counter
def sig(e,n):
    x1,x2,T1,T2,_=e
    P1=list(range(n));P2=list(range(n))
    for a,b in T1:P1[a]=b;P1[b]=a
    for a,b in T2:P2[a]=b;P2[b]=a
    return x1,x2,P1,P2
def diff(e,f,n):
    A=sig(e,n);B=sig(f,n);return {i for k in range(4) for i in range(n) if A[k][i]!=B[k][i]}
parts=tuple(map(int,sys.argv[1].split(',')))
a=list(map(int,sys.argv[2:4])) if len(sys.argv)>2 else [None,None]
show=int(sys.argv[4]) if len(sys.argv)>4 else 4
n,nu,E=elems(parts,*a)
print('nu',cs(nu))
ttf=[e for e in E if e[4]==(True,True,False)]
tgt=[e for e in E if e[4][2] and not (e[4][0] and e[4][1])]
deg=Counter();tdeg=Counter()
for i,e in enumerate(ttf):
    nb=[j for j,f in enumerate(tgt) if len(diff(e,f,n))<=4]
    deg[len(nb)]+=1
    for j in nb: tdeg[j]+=1
    if i<show:
        print('TTF x1',cs(e[0]),'x2',cs(e[1]),'T1',e[2],'T2',e[3])
        for j in nb:
            f=tgt[j];print('    ',f[4],'x1',cs(f[0]),'x2',cs(f[1]),'T1',f[2],'T2',f[3],'diff',sorted(diff(e,f,n)))
print('ttf degree dist',deg,' target degree dist',Counter(tdeg[j] for j in range(len(tgt))))
