# PGL2(F_p) acting on P^1(F_p); for p=5, B̄ = {0,inf,1,-1,i=2,-i=3} = all of P^1(F_5).
import itertools,sys
p=int(sys.argv[1]) if len(sys.argv)>1 else 5
INF='inf'
def ap(M,x):
    a,b,c,d=M
    if x==INF: return INF if c%p==0 else a*pow(c,-1,p)%p
    num=(a*x+b)%p; den=(c*x+d)%p
    return INF if den==0 else num*pow(den,-1,p)%p
els=set()
for a,b,c,d in itertools.product(range(p),repeat=4):
    if (a*d-b*c)%p==0: continue
    # normalize
    for s in (a,b,c,d):
        if s%p: inv=pow(s,-1,p); break
    M=tuple(v*inv%p for v in (a,b,c,d)); els.add(M)
print('|PGL2|',len(els))
I={5:2,13:5}.get(p)
assert I is not None and I*I%p==p-1
B=[0,INF,1,p-1,I,p-I]
lab={0:0,INF:0,1:1,p-1:1,I:2,p-I:2}
V4=[]
from collections import Counter
cnt=Counter(); ex={}
for M in els:
    img=[ap(M,x) for x in B]
    T=[x for x,y in zip(B,img) if y in lab and lab[y]==lab[x]]
    inB=sum(1 for y in img if y in lab)
    if len(T)==6 and all(ap(M,x)==x or True for x in B):
        pass
    # sum_K |K Δ N^{-1}K|
    S=0
    for K in range(3):
        Kset={x for x in B if lab[x]==K}
        pre={x for x in B if ap(M,x) in lab and lab[ap(M,x)]==K}
        S+=len(Kset^pre)
    key=(len(T),inB,S)
    cnt[key]+=1; ex.setdefault(key,[]).append(M)
for k in sorted(cnt): print(k,cnt[k])
for M in ex.get((3,6,6),[])[:12]:
    print(M,[ (x,ap(M,x)) for x in B])
