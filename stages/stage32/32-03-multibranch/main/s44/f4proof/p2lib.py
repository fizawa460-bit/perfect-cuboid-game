# Claim (2): axis compensation.  x=(sig,c1,c2), s=2sig>=2, Q=(s,0).
# For each wall K in {2(c2-c1)-2, 2(c1-c2)-2, 2(c1+c2)-2} with P_K=(s,K-s), 2<=K-s<=s:
#   Delta(Q) + sum_K [2<=K-s<=s] * min(0, Delta(P_K)) >= 0
import pickle, sys, itertools
from fractions import Fraction as Fr
from lp import lp_min
D=pickle.load(open('disj.pkl','rb'))
NV=3
def aff(*a): return tuple(Fr(x) for x in a)   # (sig,c1,c2,const)
def add(p,q,mq=1): return tuple(x+mq*y for x,y in zip(p,q))
def scal(p,m): return tuple(m*x for x in p)
SIG=aff(1,0,0,0); C1=aff(0,1,0,0); C2=aff(0,0,1,0); ONE=aff(0,0,0,1); ZERO=aff(0,0,0,0)
def compose(f,S,T,shift):
    # f over (s,t,c1,c2,1); s=S+shift, t=T+shift
    r=scal(add(S,ONE,shift),f[0]); r=add(r,scal(add(T,ONE,shift),f[1])); r=add(r,scal(C1,f[2])); r=add(r,scal(C2,f[3])); r=add(r,scal(ONE,f[4]))
    return r
def isint(g): return all(x.denominator==1 for x in g)
def terms_at(S,T):
    out=[]
    for o in D:
        sh=0 if o['kind']=='END' else 1
        st=(o['kind']=='START'); w=o['w'] if st else -o['w']
        conds=[]; ok=True
        for c in o['cons']:
            g=compose(c,S,T,sh)
            if not isint(g): ok=False;break
            conds.append(add(g,ONE)); conds.append(add(scal(g,-1),ONE))   # g>=0 and -g>=0  as (.)>=1
        if not ok: continue
        if not o['free']:
            for e,f,cf in o['ys']:
                g=compose(f,S,T,sh)
                if not isint(g): ok=False;break
                n=2 if e in o['ge2'] else 1
                conds.append(add(g,ONE,-(n-1)))
            if ok: out.append(dict(w=w,conds=conds,cnt=None,start=st))
            continue
        kv=o['free'][0]; nk=2 if kv in o['ge2'] else 1
        L=[scal(ONE,nk)]; U=[]; U2=[]
        for e,f,cf in o['ys']:
            g=compose(f,S,T,sh); a=cf[0]
            if not isint(g): ok=False;break
            n=2 if e in o['ge2'] else 1
            if a==0: conds.append(add(g,ONE,-(n-1)))
            elif a==1: U.append(add(g,ONE,-n))
            elif a==-1: L.append(add(scal(g,-1),ONE,n))
            elif a==2: U2.append(add(g,ONE,-n))
        if not ok: continue
        # unify U2 into U as rational bounds: START lower bound floor(u/2)>=(u-1)/2 ; END upper bound floor(u/2)<=u/2
        Ub=U+[scal(add(u,ONE,-1),Fr(1,2)) if st else scal(u,Fr(1,2)) for u in U2]
        out.append(dict(w=w,conds=conds,cnt=(L,Ub),start=st))
    return out
def ge(g,v=0):  # constraint g >= v  -> (-glin) . x <= g0 - v
    return (tuple(-x for x in g[:NV]), g[NV]-v)
def le(g,v=0):
    return (tuple(g[:NV]), v-g[NV])
def LP(node,obj,sense=1):
    st,v=lp_min([sense*x for x in obj[:NV]],[a for a,b in node],[b for a,b in node])
    if st=='opt': return sense*v+obj[NV]
    return st
def feas(node): return lp_min([0]*NV,[a for a,b in node],[b for a,b in node])[0]!='inf'
def minv(node,g):
    r=LP(node,g,1); return r
def maxv(node,g):
    r=LP(node,g,-1); return r
def decide_terms(node, sites, k_site, idx, acc, cont):
    """sites: list of term lists; acc: list of affine lower-bound sums per site. Branch through all terms."""
    stats[0]+=1
    if k_site==len(sites): return cont(node,acc)
    T=sites[k_site]
    if idx==len(T): return decide_terms(node,sites,k_site+1,0,acc,cont)
    t=T[idx]
    # conditions
    for g in t['conds']:
        mn=minv(node,g)
        if mn!='unb' and mn>=1: continue
        mx=maxv(node,g)
        if mx!='unb' and mx<=0:   # term inactive
            return decide_terms(node,sites,k_site,idx+1,acc,cont)
        # branch
        for c in (ge(g,1),le(g,0)):
            n2=node+[c]
            if feas(n2): decide_terms(n2,sites,k_site,idx,acc,cont)
        return
    # all conditions hold
    if t['cnt'] is None:
        acc2=list(acc); acc2[k_site]=add(acc2[k_site],ONE,t['w'])
        return decide_terms(node,sites,k_site,idx+1,acc2,cont)
    L,U=t['cnt']
    # branch on argmax L and argmin U
    for i,l in enumerate(L):
        ni=node+[ge(add(l,l2,-1),0) for j,l2 in enumerate(L) if j!=i]
        if not feas(ni): continue
        for j,u in enumerate(U):
            nj=ni+[ge(add(u2,u,-1),0) for jj,u2 in enumerate(U) if jj!=j]
            if not feas(nj): continue
            val=add(add(u,l,-1),ONE)   # count = u - l + 1 (if >=0 ; integrality: START uses lower bound, END upper)
            # START: count >= max(0,val) ; END: count <= max(0,val)
            for pos in (True,False):
                c=ge(val,0) if pos else le(val,0)
                n3=nj+[c]
                if not feas(n3): continue
                acc2=list(acc)
                if pos: acc2[k_site]=add(acc2[k_site],val,t['w'])
                decide_terms(n3,sites,k_site,idx+1,acc2,cont)
def finish(node,acc):
    AQ=acc[0]; parts=acc[1:]
    def rec(node,i,tot):
        if i==len(parts):
            mn=minv(node,tot)
            if mn=='unb' or mn<0: bad.append((node,tot))
            return
        a=parts[i]
        for neg in (False,True):
            n2=node+[le(a,0) if neg else ge(a,0)]
            if not feas(n2): continue
            rec(n2,i+1,add(tot,a) if neg else tot)
    rec(node,0,AQ)
