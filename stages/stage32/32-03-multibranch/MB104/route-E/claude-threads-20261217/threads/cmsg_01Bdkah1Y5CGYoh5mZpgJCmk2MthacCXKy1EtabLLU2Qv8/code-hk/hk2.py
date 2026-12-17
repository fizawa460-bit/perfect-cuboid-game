# alt(d) via H_dis = (1/4) sum sgn2 * c * H_odd / H_4^2 over lambda with 4-core of size 3 (or 2), minus disconnected parts
import sys
from fractions import Fraction
def parts(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in parts(n-k,k): yield (k,)+r
def core_sign(lam,k):
    L=len(lam); beta=set(lam[i]+L-1-i for i in range(L)); sg=1; moved=True
    while moved:
        moved=False
        for b in sorted(beta,reverse=True):
            if b-k>=0 and (b-k) not in beta:
                sg*=(-1)**sum(1 for c in beta if b-k<c<b); beta.remove(b); beta.add(b-k); moved=True; break
    nb=sorted(beta,reverse=True); core=tuple(x for x in (nb[i]-(L-1-i) for i in range(L)) if x>0)
    return core,sg
def stats(lam):
    conj=[sum(1 for x in lam if x>j) for j in range(lam[0])] if lam else []
    Ho=1;H4=1;c=0
    for i,li in enumerate(lam):
        for j in range(li):
            h=li-j+conj[j]-i-1; c+=j-i
            if h%2: Ho*=h
            elif h%4==0: H4*=h
    return c,Ho,H4
def Hsum(n,cores,withc=True):
    tot=Fraction(0)
    for lam in parts(n):
        core,_=core_sign(lam,4)
        if core not in cores: continue
        _,s2=core_sign(lam,2)
        c,Ho,H4=stats(lam)
        tot+=Fraction(s2*(c if withc else 1)*Ho,H4*H4)
    return tot
N=int(sys.argv[1])
u=[Fraction(0)]*(N+1)
for b in range(0,N+1,4): u[b]=Hsum(b,[()],False)
print("u",[(b,u[b]) for b in range(0,N+1,4)],flush=True)
V={}
for n in range(1,N+1,4): V[n]=Hsum(n,[(1,)],False)
print("V",[(n,V[n]) for n in V],flush=True)
FA={};FB={}
for a in range(2,N+1,4):
    HB=Hsum(a,[(2,),(1,1)])/4
    FB[a]=HB-sum(FB[a-b]*u[b] for b in range(4,a,4) if a-b in FB)
    print("FB",a,FB[a],flush=True)
    d=a+1
    if d>N: break
    HA=Hsum(d,[(3,),(1,1,1)])/4
    FA[d]=HA-sum(FA[d-b]*u[b] for b in range(4,d,4) if d-b in FA)-sum(FB[x]*V[d-x] for x in FB if d-x in V)
    print("FA",d,FA[d],flush=True)
