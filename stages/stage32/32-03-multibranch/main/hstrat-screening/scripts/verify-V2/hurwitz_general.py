"""VERIFY-V2: brute-force Hurwitz number in S_n for a list of cycle types (fixed branch points, connected).
usage: python3 hurwitz_general.py n "2,2,1;2,1,1,1;..." """
import itertools, sys
from math import factorial
n = int(sys.argv[1])
types = [tuple(sorted(map(int, t.split(',')), reverse=True)) for t in sys.argv[2].split(';')]
perms = list(itertools.permutations(range(n)))
def ctype(p):
    seen=[0]*n; t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=p[j];l+=1
            t.append(l)
    return tuple(sorted(t,reverse=True))
cls={}
for p in perms: cls.setdefault(ctype(p),[]).append(p)
def comp(a,b): return tuple(b[a[i]] for i in range(n))
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def transitive(gs):
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==n
total=0
def rec(i, acc, gs):
    global total
    if i==len(types)-1:
        last=inv(acc)
        if ctype(last)==types[-1] and transitive(gs+[last]): total+=1
        return
    for g in cls[types[i]]:
        rec(i+1, comp(acc,g), gs+[g])
rec(0, tuple(range(n)), [])
print(types, 'tuples', total, 'tuples/n! =', total/factorial(n))
