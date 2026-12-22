import sys,itertools
from collections import Counter
from construct import compose,cycles,transitive,isprime
def invols(n,edges):
    t=[list(range(n)) for _ in range(3)]
    for (u,v,c) in edges: t[c][u]=v;t[c][v]=u
    return t
def ctype(x): return Counter(len(c) for c in cycles(x))
def target(m,k): return Counter({4:k//2,2:m-k,1:1}) - Counter()
def check(n,edges,a,c):
    m=(n-1)//2;r=m-(a+c)//2
    t=invols(n,edges)
    s2=compose(t[1],t[2]);sm=compose(t[2],t[0]);X=compose(t[0],t[1])
    tx=ctype(X)
    okx = sum(v for k,v in tx.items())==m-r+1 and sum(v for k,v in tx.items() if k%2)==1 and max(tx)>=3
    return ctype(s2)==target(m,a) and ctype(sm)==target(m,c) and okx and transitive([X,s2,sm],list(range(n)))
def linepat(m,a,c):
    if a==0: return '01'*(m-c)+'0201'*(c//2)
    z=m+1-a-c
    if z<0: return None
    return '01'*z+'0201'*(c//2)+'2101'*(a//2-1)+'21'
if __name__=='__main__':
    P=int(sys.argv[1]);tot=ok=0;miss=[]
    for p in range(5,P+1,2):
        if not isprime(p): continue
        m=(p-1)//2
        for a in range(0,m+1,2):
            for c in range(0,m+1,2):
                if 2*m-a-c<2 or (a==0 and c==0): continue
                s=linepat(m,a,c)
                if s is None: miss.append((p,a,c));continue
                tot+=1
                e=[(i,i+1,int(ch)) for i,ch in enumerate(s)]
                if check(p,e,a,c): ok+=1
                else: print("FAIL",p,a,c,s)
    print("line ok",ok,"/",tot,"outside region",len(miss))
