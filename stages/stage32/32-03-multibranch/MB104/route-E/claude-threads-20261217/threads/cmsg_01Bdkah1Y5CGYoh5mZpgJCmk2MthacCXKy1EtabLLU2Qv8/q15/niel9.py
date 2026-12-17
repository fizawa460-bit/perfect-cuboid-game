import itertools,sys
n=int(sys.argv[1]); t1,t2,t3=sys.argv[2:5]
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
def rep(t):
    p=list(range(n));i=0
    for l in map(int,t):
        cyc=list(range(i,i+l))
        for k in range(l): p[cyc[k]]=cyc[(k+1)%l]
        i+=l
    return tuple(p)
a=rep(t1)
cnt=0;sols=[]
for b in itertools.permutations(range(n)):
    if ctype(b)!=t2: continue
    c=inv(mul(a,b))
    if ctype(c)==t3 and trans([a,b]): sols.append(b)
# centralizer of a
cent=[g for g in itertools.permutations(range(n)) if mul(g,a)==mul(a,g)]
S=set(sols);orb=0
while S:
    b=S.pop();o={mul(mul(g,b),inv(g)) for g in cent}
    S-=o;orb+=1
print(t1,t2,t3,'classes',orb,'tuples',len(sols))
