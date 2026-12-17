import itertools,sys
n=11
def mul(a,b): return tuple(a[b[i]] for i in range(n))
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def ctype(a):
    seen=[0]*n;t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            t.append(l)
    return ''.join(map(str,sorted(t,reverse=True)))
def trans(gs):
    s={0};st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in s: s.add(y);st.append(y)
    return len(s)==n
def cycles_perm(cycs):
    p=list(range(n))
    for c in cycs:
        for k in range(len(c)): p[c[k]]=c[(k+1)%len(c)]
    return tuple(p)
def cyc_orders(s):
    s=list(s); f=s[0]
    for r in itertools.permutations(s[1:]): yield (f,)+r
def class_4421():
    U=set(range(n))
    for s1 in itertools.combinations(range(n),4):
        R1=U-set(s1)
        for s2 in itertools.combinations(sorted(R1),4):
            if min(s2)<min(s1): continue
            R2=sorted(R1-set(s2))
            for s3 in itertools.combinations(R2,2):
                for c1 in cyc_orders(s1):
                    for c2 in cyc_orders(s2):
                        yield cycles_perm([c1,c2,s3])
def rep(t):
    p=list(range(n));i=0
    for l in map(int,t):
        cyc=list(range(i,i+l))
        for k in range(l): p[cyc[k]]=cyc[(k+1)%l]
        i+=l
    return tuple(p)
T=sys.argv[1]
a=rep(T); sols=[]; tot=0
for b in class_4421():
    tot+=1
    c=inv(mul(a,b))
    if ctype(c)=='4421' and trans([a,b]): sols.append(b)
# centralizer orbits: count via |sols|/|cent| assuming free action? compute cent size
import math
from collections import Counter
cnt=Counter(map(int,T))
cs=1
for l,k in cnt.items(): cs*=l**k*math.factorial(k)
print(T,'classsize',tot,'tuples',len(sols),'centralizer',cs,'tuples/cent',len(sols)/cs)
