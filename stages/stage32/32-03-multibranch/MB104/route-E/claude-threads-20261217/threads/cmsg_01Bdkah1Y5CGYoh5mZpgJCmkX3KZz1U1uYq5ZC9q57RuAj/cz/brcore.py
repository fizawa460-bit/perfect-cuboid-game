def mul(a,b): return tuple(b[a[i]] for i in range(n))
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
I=tuple(range(n))
def ctype(a):
    seen=set();c=[]
    for i in range(n):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=a[j];l+=1
        c.append(l)
    return tuple(sorted(c))
def rinv(k):
    p=list(range(n));random.shuffle(p);a=list(range(n))
    for t in range(k): x,y=p[2*t],p[2*t+1];a[x]=y;a[y]=x
    return tuple(a)
def transitive(gs):
    s={0};st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in s: s.add(y);st.append(y)
    return len(s)==n
def canon(t):
    # t[0] has type (2^m,1): unique fixed point -> deterministic labelling
    s0=next(i for i in range(n) if t[0][i]==i)
    lab={s0:0};order=[s0];q=0
    while q<len(order):
        x=order[q];q+=1
        for g in t:
            y=g[x]
            if y not in lab: lab[y]=len(order);order.append(y)
    return tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in t)
def bmove(t,j,sgn):
    t=list(t);a,b=t[j],t[j+1]
    if sgn>0: t[j],t[j+1]=b,mul(mul(inv(b),a),b)
    else: t[j],t[j+1]=mul(mul(a,b),inv(a)),a
    return tuple(t)
def word(t,w):
    for (j,s) in w: t=bmove(t,j,s)
    return t
def A(j,k):
    pre=[(i,1) for i in range(k-1,j,-1)]
    post=[(i,-1) for i in range(j+1,k)]
    return pre+[(j,1),(j,1)]+post
