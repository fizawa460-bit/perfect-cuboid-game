import itertools,sys
from collections import Counter
n=7
def mul(a,b): return tuple(a[b[i]] for i in range(n))  # a∘b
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
P=list(itertools.permutations(range(n)))
bytype={}
for p in P: bytype.setdefault(ctype(p),[]).append(p)
def nielsen(t1,t2,t3):
    a=bytype[t1][0]
    cent=[g for g in P if mul(g,a)==mul(a,g)]
    sols=[]
    for b in bytype[t2]:
        c=inv(mul(a,b))
        if ctype(c)==t3 and trans([a,b]): sols.append(b)
    # orbits under centralizer conj
    S=set(sols);orb=0;sizes=[]
    while S:
        b=S.pop();o={b}
        for g in cent:
            bb=mul(mul(g,b),inv(g)); o.add(bb)
        S-=o;orb+=1;sizes.append(len(o))
    return orb
for T in ['421','322','22111','331','511','61','52','43','7']:
    print(T, nielsen(T,'421','421'))
