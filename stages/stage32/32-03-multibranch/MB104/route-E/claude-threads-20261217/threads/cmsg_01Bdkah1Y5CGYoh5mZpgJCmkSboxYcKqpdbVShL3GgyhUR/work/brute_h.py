# independent brute force: number of iso classes of degree-p covers with 4 branch types
# (2^m,1),(2^r,1^..),(4^{a/2},2^{m-a},1),(4^{c/2},2^{m-c},1)  = #transitive tuples(prod=1)/p!
import itertools,sys
from math import factorial
from collections import Counter
def ctype(s):
    n=len(s);seen=[0]*n;t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=s[j];l+=1
            t.append(l)
    return tuple(sorted(t,reverse=True))
def T(n,parts): return tuple(sorted(parts+[1]*(n-sum(parts)),reverse=True))
def elements(n,typ):
    return [s for s in itertools.permutations(range(n)) if ctype(s)==typ]
def comp(a,b): return tuple(a[b[i]] for i in range(len(a)))
def inv(a):
    r=[0]*len(a)
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def transitive(gens,n):
    seen={0};st=[0]
    while st:
        x=st.pop()
        for g in gens:
            y=g[x]
            if y not in seen: seen.add(y);st.append(y)
    return len(seen)==n
p=int(sys.argv[1]);m=(p-1)//2
allp=list(itertools.permutations(range(p)))
bytype={}
for s in allp: bytype.setdefault(ctype(s),[]).append(s)
def count(types):
    t0,t1,t2,t3=types
    C0=bytype.get(t0,[]);C1=bytype.get(t1,[]);C2=bytype.get(t2,[])
    if not C0: return 0
    g0=C0[0];cnt=0
    for g1 in C1:
        g01=comp(g0,g1)
        for g2 in C2:
            g3=inv(comp(g01,g2))
            if ctype(g3)==t3 and transitive([g0,g1,g2],p): cnt+=1
    tot=cnt*len(C0)
    assert tot%factorial(p)==0
    return tot//factorial(p)
res=[]
for r in range(m+1):
    for a in range(0,2*m-2*r+1):
        c=2*m-2*r-a
        if a>c: continue
        if a>m or c>m: res.append(((a,c,r,r),'n/a'));continue
        if a%2 or c%2: res.append(((a,c,r,r),0));continue
        res.append(((a,c,r,r),count((T(p,[2]*m),T(p,[2]*r),T(p,[4]*(a//2)+[2]*(m-a)),T(p,[4]*(c//2)+[2]*(m-c))))))
print(p,res)
