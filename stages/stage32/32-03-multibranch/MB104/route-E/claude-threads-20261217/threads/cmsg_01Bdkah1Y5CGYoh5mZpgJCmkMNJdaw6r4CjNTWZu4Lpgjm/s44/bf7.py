from itertools import combinations
p=7
def inv_of_type(k):  # involutions with k transpositions
    res=[]
    def rec(pts,cur,k):
        if k==0:
            perm=list(range(p))
            for a,b in cur: perm[a]=b;perm[b]=a
            res.append(tuple(perm));return
        if len(pts)<2: return
        f=pts[0]
        # f unpaired
        rec(pts[1:],cur,k) if len(pts)-1>=2*k else None
        for j in range(1,len(pts)):
            rec(pts[1:j]+pts[j+1:],cur+[(f,pts[j])],k-1)
    rec(list(range(p)),[],k)
    return sorted(set(res))
def mul(a,b): return tuple(a[b[i]] for i in range(p))  # a∘b
def ntr(g): return sum(1 for i in range(p) if g[i]!=i)//2 if all(g[g[i]]==i for i in range(p)) else -1
O=inv_of_type(3);TA=inv_of_type(2);TR=inv_of_type(1)
print(len(O),len(TA),len(TR))
def trans(gs):
    seen={0};st=[0]
    while st:
        v=st.pop()
        for g in gs:
            w=g[v]
            if w not in seen: seen.add(w);st.append(w)
    return len(seen)==p
pi0=O[0]
tot=F1=F12=0
for y2 in TR:
  for x in TA:
    yx=mul(y2,x)
    for y1 in TR:
      yxy=mul(yx,y1)
      for si in O:
        w=mul(yxy,si)   # y2 x y1 s_inf
        # y2 x y1 sinf sA2 s0 = 1  => sA2 = w^{-1} s0^{-1}
        winv=[0]*p
        for i in range(p): winv[w[i]]=i
        sA2=tuple(winv[pi0[i]] for i in range(p))
        if ntr(sA2)!=2: continue
        if not trans((y2,x,y1,si,sA2,pi0)): continue
        tot+=1
        f1 = ntr(mul(x,y1))==3
        f2 = ntr(mul(y2,x))==3
        F1+=f1; F12+=(f1 and f2)
from math import factorial
c=len(O)/factorial(p)
print("N",tot*c,"F1",F1*c,"F1&F2",F12*c)
