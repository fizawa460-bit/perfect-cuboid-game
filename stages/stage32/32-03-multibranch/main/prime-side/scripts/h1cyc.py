# Lemma S4 check (H=1 layers of types with cyclic A_T = C2v, C2e, C3, C4):
# bad*(1) >= bad_gen(T) - bad_gen(Q^sigma)  (sigma = unique minimal subgroup; equivariant semicontinuity on M_sigma)
# bad_gen(T) >= p^{r-3} prod F(C_k)  (K''' with P'' on each outer pair; needs a pairing with outer sums <= p-2)
# bad_gen(Q^sigma) <= UB: 3pt: B; 4pt with involution pair (b+c<=p-2) or two full: p*prod F; 5pt two full: p^2 prod F
import sys, itertools; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from place import placements
from symfix import ALLSUB, preserves, ID
from octa import group
from symclass import gname
from s2exact import Bq
from tgen import types
from lemk_ref import F
from fractions import Fraction
def isinv(x): return all(v<=2 for v in x)
def full(p,x): return x==tuple([2]*((p-1)//2)+[1])
def ind(x): return sum(x)-len(x)
def pairing_ok(p,ks):
    r=len(ks)
    if r==3: return True
    if r==4: return any(ks[a]+ks[b]<=p-2 and ks[c]+ks[d]>=0 for a,b in itertools.combinations(range(4),2) for c,d in [tuple(i for i in range(4) if i not in (a,b))])
    if r==5:
        for c in range(5):
            o=[i for i in range(5) if i!=c]
            for a,b in itertools.combinations(o,2):
                e=[i for i in o if i not in (a,b)]
                if ks[a]+ks[b]<=p-2 and ks[e[0]]+ks[e[1]]<=p-2: return True
        return False
    return any(all(ks[q[2*i]]+ks[q[2*i+1]]<=p-2 for i in range(3)) for q in itertools.permutations(range(6)))
def UB(p,d):
    r=len(d)
    if r==3: return Bq(p,d),'B'
    pr=1
    for x in d: pr*=F(x)
    if r==4:
        ok=any(isinv(d[i]) and isinv(d[j]) and ind(d[i])+ind(d[j])<=p-2 and ind(d[i])>0 and ind(d[j])>0 for i,j in itertools.combinations(range(4),2))
        ok=ok or sum(1 for x in d if full(p,x))>=2
        return (p*pr,'4') if ok else (None,'4?')
    if r==5 and sum(1 for x in d if full(p,x))>=2: return p*p*pr,'5f'
    return None,'%d?'%r
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
if __name__=='__main__':
    for p in range(int(sys.argv[1]),int(sys.argv[2])+1):
        if not isprime(p) or p<11: continue
        worst={}; fails=[]; cnt=0
        for T in types(p):
            AT=frozenset(g for g in group if preserves(g,T))
            nm=gname(AT)
            if nm not in ('C2v','C2e','C3','C4'): continue
            sig=AT if nm!='C4' else [S for S in ALLSUB if S<AT and len(S)==2][0]
            ks=[k for k in T if k>0]
            if not pairing_ok(p,ks): fails.append((T,nm,'no pairing')); continue
            L=Fraction(p)**(len(ks)-3)
            for k in ks: L*=F(tuple([2]*k+[1]*(p-2*k)))
            R=0; tags=[]
            for d in placements(p,T,sig):
                u,tag=UB(p,d); tags.append(tag)
                if u is None: R=None; break
                R+=u
            if R is None: fails.append((T,nm,tags)); continue
            cnt+=1
            q=float(L/R) if R else float('inf')
            if nm not in worst or q<worst[nm][0]: worst[nm]=(q,T,int(L),int(R),tags)
        print(p,'layers',cnt,{k:('%.4g'%v[0],v[1],v[2],v[3],v[4]) for k,v in worst.items()},flush=True)
        for f in fails[:8]: print(p,'fail',f)
        if len(fails)>8: print(p,'fails total',len(fails))
