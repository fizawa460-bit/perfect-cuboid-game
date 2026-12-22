import pickle,sys
import fit2
from fit2 import setup,basis2,P,smul
NB=int(sys.argv[1])
setup(NB)
coef=pickle.load(open('coef.pkl','rb'))
cache={}
def bas(w):
    if w not in cache: cache[w]=basis2(w)
    return cache[w]
def closed(k):
    ws,sol,_=coef[k];cols=[]
    for w in ws: cols+=bas(w)
    out=[0]*NB
    for c,s in zip(sol,cols):
        if c: out=[(x+c*y)%P for x,y in zip(out,s)]
    return out
B={k:closed(k) for k in coef}
def sub(a,b): return [(x-y)%P for x,y in zip(a,b)]
E210=B['c0_R2T'];E011=B['c0_TT'];E400=B['c0_R4']
Q=sub(sub(sub(B['c1_R5TT'],[2*x%P for x in smul(sub(B['c1_R3T'],E210),E210)]),B['c0_R4TT']),smul(sub(B['c1_TT'],E011),E400))
def sig(n,k): return sum(e**k for e in range(1,n+1) if n%e==0) if n>0 else 0
Fq=[sig(2*n+1,1)%P for n in range(NB)]
salt=smul(Fq,Q)   # coefficient n <-> d=2n+1
# prediction
# c8: q prod (1-q^n)^8 (1-q^{2n})^8
M=2*NB+2
eta=[1]+[0]*M
def mulser(a,b,L):
    c=[0]*L
    for i,x in enumerate(a[:L]):
        if x:
            for j in range(L-i):
                if b[j]: c[i+j]+=x*b[j]
    return c
prod=[1]+[0]*(M-1)
for n in range(1,M):
    for _ in range(8):
        # multiply by (1-q^n)
        for i in range(M-1,n-1,-1): prod[i]-=prod[i-n]
    if 2*n<M:
        for _ in range(8):
            for i in range(M-1,2*n-1,-1): prod[i]-=prod[i-2*n]
c8=[0]+prod[:M-1]
from fractions import Fraction as Fr
def sadj(d):
    s1,s3,s5=sig(d,1),sig(d,3),sig(d,5)
    v=Fr(d,5760)*(15*d**3*s1-60*d*d*s1-21*d*d*s3+78*d*s3+5*d*s5-18*s5+c8[d])
    assert v.denominator==1;return int(v)
def G(n):
    h=lambda f,k: f(n//2,k) if n%2==0 else 0
    v=Fr(2*n*sig(n,1)-2*n*h(sig,1))-Fr(5,3)*n*n*sig(n,1)+Fr(4,3)*n*n*h(sig,1)-2*sig(n,3)+2*h(sig,3)+Fr(5,3)*n*sig(n,3)-Fr(8,3)*n*h(sig,3)
    return v
bad=[]
for n in range(2,NB):
    d=2*n+1
    pred=(sadj(d)-sum(sig(d-2*k,1)*G(k) for k in range(1,(d-1)//2+1)))
    assert pred.denominator==1 and pred.numerator%2==0
    pred=pred.numerator//2
    if pred%P!=salt[n]: bad.append(d)
print('checked d=5..',2*NB-1,'mismatches',bad[:10],len(bad))
