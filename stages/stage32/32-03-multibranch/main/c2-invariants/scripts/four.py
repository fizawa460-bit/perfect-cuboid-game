# 4点・すべて対合の層 X を全部列挙し（c = g1 g2 の型ごと）、一周ねじれの偶奇を出す。
import sys, itertools
sys.setrecursionlimit(10000)
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'realj.py')).read().split("def allX")[0])
def invols(n,k):
    res=[]
    def rec(rem,perm,t):
        if t==k: res.append(tuple(perm)); return
        if len(rem)<2*(k-t): return
        i=rem[0]; rest=rem[1:]
        rec(rest,perm,t)
        for j in rest:
            p=perm[:]; p[i]=j; p[j]=i
            rec([x for x in rest if x!=j],p,t+1)
    rec(list(range(n)),list(range(n)),0)
    return res
def partitions(n):
    if n==0: yield (); return
    def rec(n,mx):
        if n==0: yield (); return
        for k in range(min(n,mx),0,-1):
            for r in rec(n-k,k): yield (k,)+r
    yield from rec(n,n)
PART={}
def run(n,T):
    mul,inv=make(n)
    I=tuple(range(n))
    def ntr(a): return sum(1 for i in range(n) if a[i]>i)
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
            if len(order)<n: continue
            c=tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in t)
            if best is None or c<best: best=c
        return best
    I1=invols(n,T[0]); I3=invols(n,T[2])
    X=set()
    for part in partitions(n):
        # c = canonical permutation with this cycle type
        c=[0]*n; pos=0
        for l in part:
            for i in range(l): c[pos+i]=pos+(i+1)%l
            pos+=l
        c=tuple(c); ci=inv(c)
        # x of type T0 with y = x^{-1} c... our product convention: mul(a,b) = apply a then b. tuple product g1 g2 g3 g4 = I.
        # set g1 g2 = c  -> g2 = mul(inv(g1), c)  (as "apply g1^{-1} then c")
        xs=[x for x in I1 if ntr(mul(inv(x),c))==T[1] and all(mul(inv(x),c)[mul(inv(x),c)[i]]==i for i in range(n))]
        # g3 g4 = c^{-1}: g4 = mul(inv(g3), ci)
        zs=[z for z in I3 if ntr(mul(inv(z),ci))==T[3] and all(mul(inv(z),ci)[mul(inv(z),ci)[i]]==i for i in range(n))]
        for x in xs:
            y=mul(inv(x),c)
            for z in zs:
                w=mul(inv(z),ci)
                t=(x,y,z,w)
                if transitive(t): X.add(canon(t)); PART[canon(t)]=part
    return X,canon,mul,inv
if __name__=='__main__':
    n=int(sys.argv[1]); T=tuple(int(c) for c in sys.argv[2])
    X,canon,mul,inv=run(n,T)
    L=sorted(X); idx={t:i for i,t in enumerate(L)}
    def bmove(t,j):
        t=list(t);a,b=t[j],t[j+1]; t[j],t[j+1]=b,mul(mul(inv(b),a),b); return tuple(t)
    A=[idx[canon(bmove(bmove(t,0),0))] for t in L]
    from collections import Counter
    seen=set();cyc=Counter()
    for i in range(len(L)):
        if i in seen: continue
        m=i;l=0
        while m not in seen: seen.add(m);m=A[m];l+=1
        cyc[l]+=1
    par=sum((l-1)*c for l,c in cyc.items())%2
    print(n,T,'|X|',len(L),'A_12 cycles',dict(cyc),'parity',par)
    bp=Counter(PART[t] for t in L)
    for p,cnt in bp.items():
        sub=[i for i,t in enumerate(L) if PART[t]==p]
        ss=set();cc=Counter()
        for i in sub:
            if i in ss: continue
            m=i;l=0
            while m not in ss: ss.add(m);m=A[m];l+=1
            cc[l]+=1
        print('   c type',p,'classes',cnt,'cycles',dict(cc))
