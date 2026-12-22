import pickle, sys
from collections import defaultdict
NUM,L=pickle.load(open('num.pkl','rb'))
add=lambda a,b:tuple(i+j for i,j in zip(a,b))
# sanity: expand NUM/L series and compare with direct structure count? check positivity of series on box
B=int(sys.argv[1]) if len(sys.argv)>1 else 3
def series(NUM,L,cap):
    S=dict(NUM)
    for m,k in L.items():
        for _ in range(k):
            T=defaultdict(int)
            for e,c in S.items():
                f=e
                while all(f[i]<=cap[i] for i in range(4)):
                    T[f]+=c; f=add(f,m)
            S=T
    return S
cap=(24,24,24,24)
S=series(NUM,L,cap)
neg=[(e,c) for e,c in S.items() if c<0]
print("series terms",len(S),"neg",len(neg),neg[:5])
# Polya rounds: multiply num by (1+m) for each factor
N2=dict(NUM); L2=dict(L)
for r in range(B):
    for m in list(L2):
        k=L2[m]
        for _ in range(k):
            T=defaultdict(int)
            for e,c in N2.items(): T[e]+=c; T[add(e,m)]+=c
            N2=T
        del L2[m]; L2[tuple(2*i for i in m)]=k
    N2={e:c for e,c in N2.items() if c}
    print("round",r+1,"terms",len(N2),"neg",sum(1 for c in N2.values() if c<0),flush=True)
