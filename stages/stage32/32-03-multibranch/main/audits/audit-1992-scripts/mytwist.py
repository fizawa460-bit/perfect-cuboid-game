# independent: 4 involutions g1..g4 in S_n with k_i transpositions, product 1, transitive, mod conjugation.
# parity of full twist A_{jk} acting on X.
import itertools,sys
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
    rec(list(range(n)),list(range(n)),0); return res
def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))   # (a*b)(i)=a(b(i))
def inv(a):
    r=[0]*len(a)
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def canon(gs,n):
    # canonical form under simultaneous conjugation: relabel by BFS from each start
    best=None
    for s in range(n):
        lab={s:0}; order=[s]; q=0
        while q<len(order):
            x=order[q]; q+=1
            for g in gs:
                y=g[x]
                if y not in lab: lab[y]=len(order); order.append(y)
        if len(order)<n: return None
        key=tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in gs)
        if best is None or key<best: best=key
    return best
n=int(sys.argv[1]); K=[int(x) for x in sys.argv[2].split(',')]
I=tuple(range(n))
X=set()
for g1 in invols(n,K[0]):
    for g2 in invols(n,K[1]):
        for g3 in invols(n,K[2]):
            g4=inv(mul(mul(g1,g2),g3))
            if sum(1 for i in range(n) if g4[i]!=i)!=2*K[3] or mul(g4,g4)!=I: continue
            c=canon((g1,g2,g3,g4),n)
            if c: X.add(c)
X=sorted(X); idx={x:i for i,x in enumerate(X)}
def sig(gs,i): # braid sigma_i: (gi,gi+1)->(gi gi+1 gi^-1, gi)
    gs=list(gs); a,b=gs[i],gs[i+1]; gs[i]=mul(mul(a,b),inv(a)); gs[i+1]=a; return tuple(gs)
def sinv(gs,i):
    gs=list(gs); a,b=gs[i],gs[i+1]; gs[i]=b; gs[i+1]=mul(mul(inv(b),a),b); return tuple(gs)
def act(word,x):
    gs=x
    for (i,e) in word: gs=sig(gs,i) if e>0 else sinv(gs,i)
    return canon(gs,n)
def parity(p):
    seen=[0]*len(p); par=0
    for i in range(len(p)):
        if not seen[i]:
            j=i;L=0
            while not seen[j]: seen[j]=1; j=p[j]; L+=1
            par^=(L-1)&1
    return par
words={(0,1):[(0,1),(0,1)],(1,2):[(1,1),(1,1)],(2,3):[(2,1),(2,1)],(0,2):[(1,1),(0,1),(0,1),(1,-1)],(1,3):[(2,1),(1,1),(1,1),(2,-1)],(0,3):[(2,1),(1,1),(0,1),(0,1),(1,-1),(2,-1)]}
out=[]
for jk,w in words.items():
    p=[idx[act(w,x)] for x in X]
    out.append((jk,parity(p)))
print(n,K,'|X|',len(X),out)
