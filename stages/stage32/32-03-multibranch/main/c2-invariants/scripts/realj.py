# 全点が実数直線上にある配置での複素共役 J: g'_j = h_{j-1} g_j h_{j-1}^{-1} (h_j = g_1...g_j) を層 X_T 全体の上で調べる。
# 確かめること: J は対合か、F_T = J の固定点の数、隣り合う値の違う2点を入れ替えた T' と F_T ≡ F_T' (mod 4) か、
# そして sgn(A_12 on X_T) = sgn(J on X_T)·sgn(J on X_T')（反射の関係 (ρσ)^2=1 から）。
import random, sys
def make(n):
    def mul(a,b): return tuple(b[a[i]] for i in range(n))
    def inv(a):
        r=[0]*n
        for i,x in enumerate(a): r[x]=i
        return tuple(r)
    return mul,inv
def allX(n,types,tries=40000,seed=1):
    mul,inv=make(n); I=tuple(range(n)); r=len(types)
    def ctype(a):
        seen=set();c=0
        for i in range(n):
            if a[i]!=i and i not in seen: seen.add(i);seen.add(a[i]);c+=1
        return c
    def isinv(a): return all(a[a[i]]==i for i in range(n))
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
        best=None
        for s0 in range(n):
            lab={s0:0};order=[s0];q=0
            while q<len(order):
                x=order[q];q+=1
                for g in t:
                    y=g[x]
                    if y not in lab: lab[y]=len(order);order.append(y)
            c=tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in t)
            if best is None or c<best: best=c
        return best
    def bmove(t,j):
        t=list(t);a,b=t[j],t[j+1]
        t[j],t[j+1]=b,mul(mul(inv(b),a),b)
        return tuple(t)
    def pure_gens():
        gs=[]
        for j in range(r):
            for k in range(j+1,r):
                w=[i for i in range(k-1,j,-1)]+[j,j]+[('i',i) for i in range(j+1,k)]
                gs.append(w)
        return gs
    def bmoveinv(t,j):
        t=list(t);a,b=t[j],t[j+1]
        t[j],t[j+1]=mul(mul(a,b),inv(a)),a
        return tuple(t)
    def word(t,w):
        for s in w:
            t=bmoveinv(t,s[1]) if isinstance(s,tuple) else bmove(t,s)
        return t
    random.seed(seed)
    X=set(); gens=pure_gens(); miss=0
    while miss<tries:
        gs=[rinv(k) for k in types[:-1]]
        pr=I
        for g in gs: pr=mul(pr,g)
        last=inv(pr)
        if not (isinv(last) and ctype(last)==types[-1] and transitive(gs+[last])): continue
        c=canon(tuple(gs+[last]))
        if c in X: miss+=1; continue
        miss=0
        stack=[c]; X.add(c)
        while stack:
            t=stack.pop()
            for w in gens:
                u=canon(word(t,w))
                if u not in X: X.add(u); stack.append(u)
    return X,canon,mul,word,gens
def sgn_perm(p):
    seen=set();par=0
    for i in range(len(p)):
        if i in seen: continue
        m=i;l=0
        while m not in seen: seen.add(m);m=p[m];l+=1
        par+=l-1
    return par%2
def analyze(n,types):
    X,canon,mul,word,gens=allX(n,types)
    L=sorted(X); idx={t:i for i,t in enumerate(L)}
    def J(t):
        out=[];h=tuple(range(n))
        for g in t:
            # g' = h g h^{-1}; with our mul (a then b), conj: hinv * g * h  in "left-to-right" convention
            hinv=tuple(sorted(range(n),key=lambda i:h[i]))
            out.append(mul(mul(h,g),hinv))
            h=mul(h,g)
        return canon(tuple(out))
    jp=[idx.get(J(t)) for t in L]
    return L,idx,jp,word,canon,gens
if __name__=='__main__':
    n=int(sys.argv[1]); T=tuple(int(c) for c in sys.argv[2])
    Tp=(T[1],T[0])+T[2:]
    L,idx,jp,word,canon,gens=analyze(n,T)
    L2,idx2,jp2,_,_,_=analyze(n,Tp)
    print('N',len(L),len(L2),'J closed',None not in jp, None not in jp2)
    inv_ok=all(jp[jp[i]]==i for i in range(len(L)))
    F=sum(1 for i in range(len(L)) if jp[i]==i); F2=sum(1 for i in range(len(L2)) if jp2[i]==i)
    A=[idx[canon(word(t,gens[0]))] for t in L]
    print('J involution',inv_ok,'F_T',F,'F_T\'',F2,'F mod4',F%4,F2%4,'sgnA',sgn_perm(A),'sgnJ+sgnJ\'',(sgn_perm(jp)+sgn_perm(jp2))%2)
