# Lemma K''' with Wewers-count piece bounds: the designated bad 3-point piece tau contributes B(tau) >= prod_j ceil(t_lb(L_j))
# (t_lb = gcd(p-1,r-1)(r-2)!/|Aut L|; (r-2)! = exact number of labelled normalised tails, all simple).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import itertools, time, ast
from math import ceil
from hur import Trans, tk
import fastM
from fastM import M
from swz import node_classes as _nc_all, ind
from hur import allparts
from functools import lru_cache as _lc2
@_lc2(None)
def _byind(p,k): return tuple(l for l in allparts(p) if p not in l and sum(l)-len(l)==k)
@_lc2(None)
def nck(x,y,k):
    p=sum(x)
    if k>ind(x)+ind(y) or (ind(x)+ind(y)-k)%2: return ()
    return tuple(l for l in _byind(p,k) if M(x,y,l)>0)
from symfix import layers, full_pair_npc, conj_class, ID
from kprime import kprime_npc
from tgen import types
from wew import t_lb, B_exact
from functools import lru_cache as _lc
@_lc(None)
def _blb(p,tau):
    # genus-0 compatible 3-point degree-p data with no part p are always realizable (SWZ Thm 1.1; Wang et al. verify p<32),
    # so no transitivity test is needed here.
    if any(p in L for L in tau): return 0
    return int(B_exact(p,tau))
def Blb(p,tau): return _blb(p,tuple(tau))
def norm(d): return tuple(sorted(d,reverse=True))
def Blb_old(p,tau):
    if any(p in L for L in tau): return 0
    if Trans(tuple(tau))==0: return 0
    b=1
    for L in tau: b*=ceil(t_lb(p,L))
    return b
def tripod(p,classes,need=None):
    best=0
    pairings=set()
    for perm in itertools.permutations(range(6)):
        pairings.add(tuple(sorted([tuple(sorted(perm[0:2])),tuple(sorted(perm[2:4])),tuple(sorted(perm[4:6]))])))
    for P in pairings:
        prs=[(classes[i],classes[j]) for i,j in P]
        if any(ind(x)+ind(y)==p-1 for x,y in prs): continue
        tot=0
        L0=_nc_ind_any(prs[0]); L1=_nc_ind_any(prs[1])
        for l1 in L0:
            for l2 in L1:
                k3=2*p-2-ind(l1)-ind(l2)
                for l3 in nck(*prs[2],k3):
                    b=Blb(p,(l1,l2,l3))
                    if b==0: continue
                    tot+=M(*prs[0],l1)*M(*prs[1],l2)*M(*prs[2],l3)*b
                    if need is not None and tot>need: return tot
        best=max(best,tot)
    return best
def _nc_ind_any(pr):
    x,y=pr; p=sum(x); out=[]
    for k in range(0,ind(x)+ind(y)+1):
        out.extend(nck(x,y,k))
    return out
def bound(p,data,need=None):
    data=[norm(d) for d in data if norm(d)!=(1,)*p]
    r=len(data); best=0
    if r==3: return Blb(p,data)
    if r==4:
        for (a,b),(c,d) in [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]:
            for (x,y),(z,w) in [((a,b),(c,d)),((c,d),(a,b))]:
                X,Y,Z,W=data[x],data[y],data[z],data[w]
                if ind(X)+ind(Y)==p-1: continue
                tot=0
                for lam in nck(Z,W,2*p-2-ind(X)-ind(Y)):
                    tot+=M(Z,W,lam)*Blb(p,(X,Y,lam))
                best=max(best,tot)
        return best
    if r==5:
        for c in range(5):
            others=[i for i in range(5) if i!=c]
            for pa in itertools.combinations(others,2):
                pb=tuple(i for i in others if i not in pa)
                A=(data[pa[0]],data[pa[1]]); Bp=(data[pb[0]],data[pb[1]])
                if ind(A[0])+ind(A[1])==p-1 or ind(Bp[0])+ind(Bp[1])==p-1: continue
                tot=0
                for l1 in _nc_ind_any(A):
                    k2=2*p-2-ind(l1)-ind(data[c])
                    for l2 in nck(*Bp,k2):
                        tot+=M(*A,l1)*M(*Bp,l2)*Blb(p,(l1,data[c],l2))
                best=max(best,tot)
        return best
    if r==6: return tripod(p,data,need)
    return 0
if __name__=="__main__":
    p=int(sys.argv[1]); only=sys.argv[2] if len(sys.argv)>2 else None
    want=None
    if only:
        want=set()
        for line in open(only):
            if line.startswith('(') and 'NO' in line:
                want.add((ast.literal_eval(line.split(' |H|')[0]),int(line.split('|H| ')[1].split()[0]),int(line.split('exact ')[1].split()[0])))
    t0=time.time(); res={'ok':0,'no':0}
    Ts=types(p) if want is None else sorted(set(w[0] for w in want))
    for T in Ts:
        AT,subs,fix,exact=layers(p,T)
        if fix[frozenset([ID])][0]==0: continue
        done=set()
        for S in sorted(subs,key=len):
            if exact[S]<=0: continue
            cc=conj_class(S,AT)
            if cc in done: continue
            done.add(cc)
            bigger=fix[S][0]-exact[S]
            if want is not None and (T,len(S),exact[S]) not in want: continue
            b=0; per=[]
            for d,h in fix[S][1]:
                x=bound(p,list(d),None); per.append(x); b=max(b,x)
            ok=b>bigger
            res['ok' if ok else 'no']+=1
            print(T,'|H|',len(S),'exact',exact[S],'bigger',bigger,'wew-bound',b,'per-placement',per,'OK' if ok else 'NO',flush=True)
    print('p',p,res,'time',round(time.time()-t0,1))
