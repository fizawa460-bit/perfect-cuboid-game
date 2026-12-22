import sys
from construct import compose,cycles,transitive
from tree import invols
from hang import hangtree
from collections import Counter
def ct(x): return Counter(len(c) for c in cycles(x))
def comps(n,e,cols):
    adj={i:[] for i in range(n)}
    for u,v,c in e:
        if c in cols: adj[u].append(v);adj[v].append(u)
    seen=set();out=[]
    for s in range(n):
        if s in seen: continue
        st=[s];seen.add(s);cc=[]
        while st:
            x=st.pop();cc.append(x)
            for y in adj[x]:
                if y not in seen: seen.add(y);st.append(y)
        out.append(cc)
    return out
def build(a,r):
    m=a+r; n=2*m+1
    e=hangtree(m,a,a); t=invols(n,e)
    t=[{i:t[k][i] for i in range(n)} for k in range(3)]
    X=compose(t[0],t[1])
    si={};s0={}
    for cc in comps(n,e,(0,1)):
        k=len(cc)
        f0=sum(1 for x in cc if t[0][x]==x); f1=sum(1 for x in cc if t[1][x]==x)
        if k%2==0:
            # fp-free one becomes si
            if f0==0:   # si=t0, s0 = t0*X  (si*s0 = X) -> s0 = t0^{-1} X = t0 t0 t1 = t1
                for x in cc: si[x]=t[0][x]; s0[x]=t[1][x]
            else:       # si=t1, s0 = t1 X = t1 t0 t1
                for x in cc: si[x]=t[1][x]; s0[x]=t[1][t[0][t[1][x]]]
        else:
            for x in cc: si[x]=t[0][x]; s0[x]=t[1][x]
    assert all(si[s0[x]]==X[x] for x in range(n))
    s2=compose(t[1],t[2]); sm=compose(t[2],t[0])
    fi=sum(1 for x in range(n) if si[x]==x); f0=sum(1 for x in range(n) if s0[x]==x)
    assert fi==1 and f0==n-2*r,(a,r,fi,f0)
    s0p=compose(si,compose(s0,si)); s2p=compose(si,compose(s2,si))
    idn=compose(s0p,compose(s2p,compose(si,sm))); assert all(idn[x]==x for x in range(n))
    A=ct(compose(s0p,s2p)); B=ct(compose(sm,s0p))
    tgt=Counter({4:a//2,2:r,1:1})
    okty=(ct(s2)==tgt and ct(sm)==tgt and transitive([si,s0,s2,sm],list(range(n))))
    # bandwidth in tree distance
    return A,B,okty
if __name__=="__main__":
 bad=0
 for a in range(2,int(sys.argv[1])+1,2):
     for r in range(2,int(sys.argv[1])+1,2):
         A,B,ok=build(a,r)
         expA=Counter({4:a//2-1,3:1,2:1,1:2*r}) if a>=2 else None
         expB=Counter({2*r+4:1,4:a//2-1,1:1})
         expA=+expA; expB=+expB
         if not (ok and A==expA and B==expB):
             bad+=1
             if bad<6: print("diff",a,r,dict(A),dict(B),ok)
 print("done bad",bad)
