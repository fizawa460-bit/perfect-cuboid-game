# random search: p=2m+1, s_inf type (2^m,1), s2 type (4^al,1), s_inf*s2 inverse type (4^al,1), transitive
import random,sys
def ctype(s):
    n=len(s);seen=[0]*n;t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=s[j];l+=1
            t.append(l)
    return sorted(t,reverse=True)
def rand_type(n,parts):
    pts=list(range(n));random.shuffle(pts);s=list(range(n));k=0
    for L in parts:
        cyc=pts[k:k+L];k+=L
        for i in range(L): s[cyc[i]]=cyc[(i+1)%L]
    return s
def comp(a,b): return [a[b[i]] for i in range(len(a))]  # a after b
def trans(gens,n):
    seen={0};st=[0]
    while st:
        x=st.pop()
        for g in gens:
            y=g[x]
            if y not in seen: seen.add(y);st.append(y)
    return len(seen)==n
al=int(sys.argv[1]);m=2*al;n=2*m+1
want=sorted([4]*al+[1],reverse=True)
for it in range(10**7):
    a=rand_type(n,[2]*m+[1]);b=rand_type(n,[4]*al+[1])
    c=comp(a,b)
    if ctype(c)==want and trans([a,b],n):
        print("found",it);print("sinf",a);print("s2",b);print("prod",c);break
