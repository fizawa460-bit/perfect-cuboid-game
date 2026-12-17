import itertools,sys,math
p=int(sys.argv[1]); m=(p-1)//2
def invols(n,m):
    res=[]
    def rec(rem,pairs):
        if len(pairs)==m:
            perm=list(range(n))
            for a,b in pairs: perm[a]=b;perm[b]=a
            res.append(tuple(perm));return
        if len(rem)<2: return
        a=rem[0]
        # either a is fixed or paired
        rest=rem[1:]
        # a fixed (only allowed if fixed count < n-2m)
        fixed_allowed = (n-2*m) - (n-len(rem)-2*len(pairs))
        if fixed_allowed>0: rec(rest,pairs)
        for b in rest:
            rec([x for x in rest if x!=b],pairs+[(a,b)])
    rec(list(range(n)),[])
    return res
I=invols(p,m); print("class size",len(I))
Iset=set(I)
def mul(a,b): return tuple(a[b[i]] for i in range(p))  # a∘b
def inv(a):
    r=[0]*p
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def transitive(gens):
    seen={0};st=[0]
    while st:
        x=st.pop()
        for g in gens:
            y=g[x]
            if y not in seen: seen.add(y);st.append(y)
    return len(seen)==p
cnt=0
for a in I:
  for b in I:
    ab=mul(a,b)
    for c in I:
      d=inv(mul(ab,c))
      if d in Iset and transitive((a,b,c)): cnt+=1
print("tuples",cnt,"/p! =",cnt/math.factorial(p))
