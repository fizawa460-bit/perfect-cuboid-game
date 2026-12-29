# Independent brute-force check for Lemma S0: genus-0 degree-p covers with four (2^m,1) branch points number p+1.
import itertools, sys
from math import factorial
def cyc(q):
    n=len(q); seen=[0]*n; c=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=1; j=q[j]; l+=1
            c.append(l)
    return tuple(sorted(c,reverse=True))
for p in [5,7]:
    m=(p-1)//2; target=tuple([2]*m+[1])
    C=[q for q in itertools.permutations(range(p)) if cyc(q)==target]
    def mul(a,b): return tuple(a[b[i]] for i in range(p))
    def inv(a):
        r=[0]*p
        for i,x in enumerate(a): r[x]=i
        return tuple(r)
    Cs=set(C); cnt=0
    for s1 in C:
        for s2 in C:
            s12=mul(s1,s2)
            for s3 in C:
                s4=inv(mul(s12,s3))
                if s4 in Cs:
                    # transitivity
                    seen={0}; st=[0]
                    while st:
                        x=st.pop()
                        for g in (s1,s2,s3):
                            if g[x] not in seen: seen.add(g[x]); st.append(g[x])
                    if len(seen)==p: cnt+=1
    print(p, cnt/factorial(p), 'expected', p+1)
