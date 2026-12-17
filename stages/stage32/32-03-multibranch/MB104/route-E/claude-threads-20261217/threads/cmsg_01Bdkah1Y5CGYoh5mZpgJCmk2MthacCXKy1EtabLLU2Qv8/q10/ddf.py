import pickle
from math import lcm
from collections import Counter
res=pickle.load(open('layerpoly_a0.pkl','rb'))
def primes(n):
    s=[True]*(n+1); out=[]
    for i in range(2,n+1):
        if s[i]:
            out.append(i)
            for j in range(i*i,n+1,i): s[j]=False
    return out
def trim(a):
    while a and a[-1]==0: a.pop()
    return a
def pmod(a,b,p):  # coeff lists low->high
    a=a[:]; inv=pow(b[-1],p-2,p)
    while len(a)>=len(b):
        c=a[-1]*inv%p; sh=len(a)-len(b)
        for i,bi in enumerate(b): a[sh+i]=(a[sh+i]-c*bi)%p
        trim(a)
    return a
def pmul(a,b,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return trim(r)
def pgcd(a,b,p):
    while b: a,b=b,pmod(a,b,p)
    inv=pow(a[-1],p-2,p); return [x*inv%p for x in a]
def powmod(base,e,f,p):
    r=[1]; b=pmod(base,f,p)
    while e:
        if e&1: r=pmod(pmul(r,b,p),f,p)
        b=pmod(pmul(b,b,p),f,p); e>>=1
    return r
def deriv(a,p): return trim([(i*a[i])%p for i in range(1,len(a))])
def ddf(f,p):
    degs=[]; h=[0,1]; g=f[:]; d=0
    while len(g)>1:
        d+=1
        if 2*d>len(g)-1: degs+= [len(g)-1]; break
        h=powmod(h,p,g,p)
        t=h[:]+[0]*0
        t=trim([(t[i] if i<len(t) else 0)-(1 if i==1 else 0) for i in range(max(len(t),2))]); t=[x%p for x in t]; trim(t)
        c=pgcd(g,t,p) if t else g
        k=(len(c)-1)//d
        degs+=[d]*k
        if len(c)>1:
            # divide g by c
            q=[]; a=g[:]; inv=pow(c[-1],p-2,p); qd=[0]*(len(a)-len(c)+1)
            while len(a)>=len(c):
                co=a[-1]*inv%p; sh=len(a)-len(c); qd[sh]=co
                for i,ci in enumerate(c): a[sh+i]=(a[sh+i]-co*ci)%p
                trim(a)
            g=trim(qd); h=pmod(h,g,p)
    return sorted(degs,reverse=True)
for L in (32,8):
    co=res[L][::-1]  # low->high
    den=lcm(*[c.denominator for c in co])
    ints=[int(c*den) for c in co]
    pats=Counter(); big=[]
    for p in primes(3000)[3:]:
        if den%p==0: continue
        f=[x%p for x in ints]; trim(f)
        if len(f)-1!=L: continue
        if len(pgcd(f,deriv(f,p),p))>1: continue
        pt=tuple(ddf(f,p)); pats[pt]+=1
        if any(d>L//2 and all(d%q for q in range(2,d)) for d in pt): big.append((p,pt))
    print('layer',L,'primes used',sum(pats.values()),'distinct patterns',len(pats))
    print(' top',pats.most_common(8))
    print(' prime-cycle > n/2 witnesses',big[:5])
