import re, itertools, sys
from collections import defaultdict
src=open('/tmp/r0.txt').read()
terms=re.findall(r'(\d+)\*Times@@\(#/\(1-#\)&/@\{([^}]*)\}\)',src)
V={'x':0,'y':1,'z1':2,'z2':3}
def mono(s):
    e=[0,0,0,0]
    for v in s.strip('()').split('*'): e[V[v]]+=1
    return tuple(e)
S=[]
for m,lst in terms:
    ms=[mono(t) for t in lst.split(',')]
    S.append((int(m),ms))
sw=lambda e:(e[0],e[1],e[3],e[2])
S=S+[(m,[sw(e) for e in ms]) for m,ms in S]
print(len(S),"terms")
add=lambda a,b:tuple(i+j for i,j in zip(a,b))
dbl=lambda a:tuple(2*i for i in a)
# each structure: numerator over prod (1-m^2)
num_total=defaultdict(int)
from collections import Counter
dens=[]
structs=[]
for mult,ms in S:
    P={ (0,0,0,0):mult }
    for m in ms:
        Q=defaultdict(int)
        for e,c in P.items():
            Q[add(e,m)]+=c; Q[add(e,dbl(m))]+=c
        P=Q
    # even part in z1,z2
    P={e:c for e,c in P.items() if e[2]%2==0 and e[3]%2==0}
    # G numerator: P_odd - xy P_even  (x parity)
    G=defaultdict(int)
    for e,c in P.items():
        if e[0]%2==1: G[e]+=c
        else: G[add(e,(1,1,0,0))]-=c
    den=Counter(dbl(m) for m in ms); den[(2,2,0,0)]+=1
    structs.append((dict(G),den))
L=Counter()
for G,den in structs:
    for k,v in den.items(): L[k]=max(L[k],v)
print("L",dict(L))
def mulpoly(A,B):
    R=defaultdict(int)
    for a,ca in A.items():
        for b,cb in B.items(): R[add(a,b)]+=ca*cb
    return R
NUM=defaultdict(int)
for G,den in structs:
    extra=L-den
    P=dict(G)
    for m,k in extra.items():
        for _ in range(k): P=mulpoly(P,{(0,0,0,0):1,m:-1})
    for e,c in P.items(): NUM[e]+=c
NUM={e:c for e,c in NUM.items() if c}
neg=sum(1 for c in NUM.values() if c<0)
print("numerator terms",len(NUM),"negative",neg)
import pickle; pickle.dump((NUM,dict(L)),open('num.pkl','wb'))
