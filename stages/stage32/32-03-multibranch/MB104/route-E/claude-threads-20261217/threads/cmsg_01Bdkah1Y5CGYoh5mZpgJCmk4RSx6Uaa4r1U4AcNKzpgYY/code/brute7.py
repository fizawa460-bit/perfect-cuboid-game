# brute force: tuples (s1 in C_o, s2 in C_t, s3 in C_T, s4 in C_T) with s1 s2 s3 s4 = 1, transitive; count/d!
import itertools, math, sys
d=int(sys.argv[1]); m=(d-1)//2; j=(m-1)//2
def ctype(p):
    seen=[0]*d; t=[]
    for i in range(d):
        if not seen[i]:
            l=0;k=i
            while not seen[k]: seen[k]=1;k=p[k];l+=1
            t.append(l)
    return tuple(sorted(t,reverse=True))
o=tuple([2]*m+[1]); T=tuple(sorted([4]*j+[2,1],reverse=True)); t=tuple([2]+[1]*(d-2))
perms=list(itertools.permutations(range(d)))
C={o:[],t:[],T:[]}
for p in perms:
    c=ctype(p)
    if c in C: C[c].append(p)
def comp(a,b): return tuple(a[b[i]] for i in range(d))  # a∘b
def inv(a):
    r=[0]*d
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
setT=set(C[T])
def transitive(gens):
    seen={0};st=[0]
    while st:
        x=st.pop()
        for g in gens:
            y=g[x]
            if y not in seen: seen.add(y);st.append(y)
    return len(seen)==d
tot=0;conn=0
for s1 in C[o]:
    for s2 in C[t]:
        a=comp(s1,s2)
        for s3 in C[T]:
            b=comp(a,s3); s4=inv(b)
            if s4 in setT:
                tot+=1
                if transitive([s1,s2,s3]): conn+=1
from fractions import Fraction
print(d,"dis",Fraction(tot,math.factorial(d)),"conn",Fraction(conn,math.factorial(d)))
