import itertools,sys
from math import comb
p=int(sys.argv[1]); m=(p-1)//2; r=m-1
def mul(a,b): return tuple(a[b[i]] for i in range(p))  # (a*b)(i)=a(b(i))
def inv(a):
    r_=[0]*p
    for i,x in enumerate(a): r_[x]=i
    return tuple(r_)
def ctype(a):
    seen=[0]*p; t=[]
    for i in range(p):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            t.append(l)
    return sorted(t)
c=tuple((i+1)%p for i in range(p))
I=tuple(range(p))
def tr(i,j):
    a=list(I);a[i],a[j]=j,i;return tuple(a)
T1=[tr(i,j) for i in range(p) for j in range(i+1,p)]
# involutions with r 2-cycles
Tr=[]
def gen(rem,a,cnt):
    if cnt==r: Tr.append(tuple(a));return
    if not rem: return
    i=rem[0]
    gen(rem[1:],a,cnt) # i fixed
    for j in rem[1:]:
        b=list(a);b[i],b[j]=j,i
        gen([x for x in rem[1:] if x!=j],b,cnt+1)
gen(list(range(p)),list(I),0)
Trs=set(Tr)
A=0; low=0
for t1 in T1:
    for t2 in T1:
        pi=mul(inv(mul(t1,t2)),c)
        cnt=sum(1 for g in Tr if mul(g,pi) in Trs)
        A+=cnt
        ct=ctype(pi)
        if len(ct)==3 and all(x%2 for x in ct): low+=ct[0]*ct[1]*ct[2]
S=sum(comb(3,i)*comb(m+4-i,5) for i in range(4))
print(p,"A",A,"formula",p**3*(p*p-1)**2//576,"low",low,"p*S",p*S,"bound",(m+1)*comb(p+1,3))
low3=0
for t1 in T1:
    for t2 in T1:
        s1={i for i in range(p) if t1[i]!=i}; s2={i for i in range(p) if t2[i]!=i}
        if len(s1&s2)!=1: continue
        ct=ctype(mul(inv(mul(t1,t2)),c))
        if len(ct)==3 and all(x%2 for x in ct): low3+=ct[0]*ct[1]*ct[2]
print("3-cycle part",low3,"p*S",p*S)
