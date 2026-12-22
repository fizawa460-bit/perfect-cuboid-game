import sys, itertools
from fractions import Fraction as Fr
from p2lib import *
bad=[]; stats={'nodes':0,'leaves':0}
def status(node,t):
    """return 'in' (inactive), 'act', or ('und', g) """
    for g in t['conds']:
        mn=minv(node,g)
        if mn!='unb' and mn>=1: continue
        mx=maxv(node,g)
        if mx!='unb' and mx<=0: return 'in'
        return ('und',g)
    return 'act'
def lower_site(node,T):
    """returns (affine lower bound or None if needs branching, branch constraint list)"""
    acc=ZERO; branch=None; und_pos=[]
    for t in T:
        s=status(node,t)
        if s=='in': continue
        if s!='act':
            if t['start']: und_pos.append((t,s[1])); continue
            return None,[ge(s[1],1),le(s[1],0)],und_pos
        if t['cnt'] is None: acc=add(acc,ONE,t['w']); continue
        L,U=t['cnt']
        # need fixed argmax L / argmin U / sign
        fixed=None
        for i,l in enumerate(L):
            if all((lambda r: r!='unb' and r>=0)(minv(node,add(l,l2,-1))) for j,l2 in enumerate(L) if j!=i): fixed=i;break
        if fixed is None:
            if not t['start'] or True:
                # branch: choose pair comparison
                for i in range(len(L)):
                    for j in range(i+1,len(L)):
                        d=add(L[i],L[j],-1); mn=minv(node,d); mx=maxv(node,d)
                        if (mn=='unb' or mn<0) and (mx=='unb' or mx>0):
                            return None,[ge(d,0),le(d,0)],und_pos
        fu=None
        for j,u in enumerate(U):
            if all((lambda r: r!='unb' and r>=0)(minv(node,add(u2,u,-1))) for k,u2 in enumerate(U) if k!=j): fu=j;break
        if fu is None:
            for i in range(len(U)):
                for j in range(i+1,len(U)):
                    d=add(U[i],U[j],-1); mn=minv(node,d); mx=maxv(node,d)
                    if (mn=='unb' or mn<0) and (mx=='unb' or mx>0):
                        return None,[ge(d,0),le(d,0)],und_pos
        val=add(add(U[fu],L[fixed],-1),ONE)
        mn=minv(node,val); mx=maxv(node,val)
        if mn!='unb' and mn>=0: acc=add(acc,val,t['w']); continue
        if mx!='unb' and mx<=0: continue
        return None,[ge(val,0),le(val,0)],und_pos
    return acc,None,und_pos
def solve(node,sites,depth=0):
    stats['nodes']+=1
    accs=[]; 
    for T in sites:
        a,br,undp=lower_site(node,T)
        if a is None:
            for c in br:
                n2=node+[c]
                if feas(n2): solve(n2,sites,depth+1)
            return
        accs.append((a,undp))
    # leaf candidate: check with sign branching of wall sites
    ok,fail=check(node,accs)
    if ok: stats['leaves']+=1; return
    # refine: branch on an undecided START condition (largest weight) in any site
    cand=[(t['w'],g) for a,undp in accs for t,g in undp]
    if not cand or depth>60:
        bad.append((node,[a for a,_ in accs])); return
    cand.sort(key=lambda z:-z[0])
    g=cand[0][1]
    for c in (ge(g,1),le(g,0)):
        n2=node+[c]
        if feas(n2): solve(n2,sites,depth+1)
def check(node,accs):
    AQ=accs[0][0]; parts=[a for a,_ in accs[1:]]
    res=[True]
    def rec(node,i,tot):
        if not res[0]: return
        if i==len(parts):
            mn=minv(node,tot)
            if mn=='unb' or mn<0: res[0]=False
            return
        a=parts[i]
        for neg in (False,True):
            n2=node+[le(a,0) if neg else ge(a,0)]
            if feas(n2): rec(n2,i+1,add(tot,a) if neg else tot)
    rec(node,0,AQ)
    return res[0],None
S=scal(SIG,2)
walls=[add(add(scal(C2,2),scal(C1,-2)),ONE,-2), add(add(scal(C1,2),scal(C2,-2)),ONE,-2), add(add(scal(C1,2),scal(C2,2)),ONE,-2)]
dom=[ge(SIG,1),ge(C1,1),ge(C2,1)]
TQ=terms_at(S,ZERO)
def prefilter(node,T): return [t for t in T if feas(node+[ge(g,1) for g in t['conds']])]
for act in itertools.product((0,1),repeat=3):
    node=list(dom); sites_raw=[TQ]
    for K,a in zip(walls,act):
        t=add(K,S,-1)
        if a:
            node+=[ge(t,2), ge(add(S,t,-1),0)]
            sites_raw.append(terms_at(S,t))
    if not feas(node): continue
    inact=[K for K,a in zip(walls,act) if not a]
    regs=[node]
    for K in inact:
        t=add(K,S,-1); new=[]
        for n in regs:
            for c in (le(t,1), ge(add(t,S,-1),1)):
                if feas(n+[c]): new.append(n+[c])
        regs=new
    for n in regs:
        sites=[prefilter(n,T) for T in sites_raw]
        solve(n,sites)
    print("walls active",act,"regions",len(regs),"nodes",stats['nodes'],"leaves",stats['leaves'],"bad",len(bad),flush=True)
print("BAD",len(bad))
for n,a in bad[:5]: print(a,n)
