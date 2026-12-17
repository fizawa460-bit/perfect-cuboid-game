# explicit adj tuple (x1,y,x2,z,w) for e=2, types (o,T_2,o,o,T_{m-2}), product 1 ("first left"), transitive,
# with y containing (f1 f2), f1=fix(x1), f2=fix(x2)  => not in the image of the alt->adj injection.
import sys
def comp(*ps):  # first left: apply ps[0] then ps[1] ...
    n=len(ps[0]); r=list(range(n))
    for p in ps: r=[p[i] for i in r]
    return r
def cyc(p):
    n=len(p);seen=[0]*n;t=[]
    for i in range(n):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=p[j];l+=1
            t.append(l)
    return sorted(t,reverse=True)
def trans(gs):
    n=len(gs[0]);seen={0};st=[0]
    while st:
        x=st.pop()
        for g in gs:
            if g[x] not in seen: seen.add(g[x]);st.append(g[x])
    return len(seen)==n
def check(p):
    m=(p-1)//2
    x1=[(-i)%p for i in range(p)]
    yp={0:1,1:0,2:p-1,p-1:2}      # two 2-cycles of rho=x1 then c : i-> 1-i
    y=list(range(p))
    for a,b in yp.items(): y[x1[a]]=x1[b]
    x2=[(-2-i)%p for i in range(p)]
    z=[(-1-i)%p for i in range(p)]
    t=comp(x1,y,x2,z); w=[0]*p
    for i in range(p): w[t[i]]=i     # w = inverse
    assert comp(x1,y,x2,z,w)==list(range(p))
    o=[2]*m+[1]
    ok = cyc(x1)==o and cyc(x2)==o and cyc(z)==o and cyc(y)==[2,2]+[1]*(p-4) and cyc(w)==[2]*(m-2)+[1]*5 and trans([x1,y,x2,z,w])
    f1=x1.index(0) if x1[0]==0 else None
    f1=[i for i in range(p) if x1[i]==i][0]; f2=[i for i in range(p) if x2[i]==i][0]
    return ok and y[f1]==f2
print(all(check(p) for p in range(7,400,2)), [check(p) for p in (7,11,19,23)])
