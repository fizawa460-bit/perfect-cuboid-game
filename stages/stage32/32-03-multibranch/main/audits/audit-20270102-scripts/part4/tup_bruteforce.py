import sys,itertools,random
sys.path.insert(0,'.')
from hur import Tup
def ctype(p):
    n=len(p); seen=[0]*n; out=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=1; j=p[j]; l+=1
            out.append(l)
    return tuple(sorted(out,reverse=True))
def brute(data):
    n=sum(data[0]); perms=list(itertools.permutations(range(n)))
    bycls={}
    for p in perms: bycls.setdefault(ctype(p),[]).append(p)
    cnt=0
    def comp(a,b): return tuple(a[b[i]] for i in range(n))
    # enumerate all but last, last determined
    def rec(i,prod):
        nonlocal cnt
        if i==len(data)-1:
            inv=[0]*n
            for x in range(n): inv[prod[x]]=x
            if ctype(inv)==data[-1]: cnt+=1
            return
        for s in bycls.get(data[i],[]): rec(i+1,comp(prod,s))
    rec(0,tuple(range(n)))
    return cnt
random.seed(2)
cls5=[(1,1,1,1,1),(2,1,1,1),(2,2,1),(3,1,1),(5,),(4,1),(3,2)]
bad=0
for t in range(25):
    n=5 if t<18 else 6
    C=cls5 if n==5 else [(1,)*6,(2,1,1,1,1),(2,2,1,1),(2,2,2),(3,1,1,1),(3,3),(6,)]
    r=random.choice([3,4]) if n==5 else 3
    data=tuple(random.choice(C) for _ in range(r))
    a=Tup(data); b=brute(data)
    bad+= a!=b
    if t<6 or a!=b: print(data,a,b)
print('mismatches',bad)
