import sys,pickle,numpy as np
sys.path.insert(0,'/tmp/g2/wk/speedup-20261118')
import monodromy as md
FINV=dict(md.FIN)
ORDER=sorted([y for y,_ in md.FIN],key=lambda y: np.angle(FINV[y]-md.W0))+[1]   # product sequence, first applied first
def comp(a,b): return tuple(a[b[x]] for x in range(len(a)))   # a∘b
def to_seq(t): return [t[y] for y in ORDER]
def from_seq(s):
    t=[None]*6
    for k,y in enumerate(ORDER): t[y]=s[k]
    return tuple(t)
def hmove(s,i,inv):
    s=list(s); a,b=s[i],s[i+1]
    if not inv: s[i],s[i+1]=comp(comp(a,b),a),a      # (a b a, a): new_b∘new_a = a∘(a b a)= b a ✓
    else: s[i],s[i+1]=b,comp(comp(b,a),b)
    return s
def Aij(s,i,j,inv=False):
    if not inv:
        for k in range(i+1,j): s=hmove(s,k,1)
        s=hmove(s,i,0); s=hmove(s,i,0)
        for k in range(j-1,i,-1): s=hmove(s,k,0)
    else:
        for k in range(i+1,j): s=hmove(s,k,1)
        s=hmove(s,i,1); s=hmove(s,i,1)
        for k in range(j-1,i,-1): s=hmove(s,k,0)
    return s
def check_rel(t):
    n=len(t[0]); P=tuple(range(n))
    for y in ORDER: P=comp(t[y],P)
    return P==tuple(range(n))
def orbit(t0):
    c0=md.canon(t0)[0]; seen={c0:md.canon(t0)[1]}; Q=[c0]
    while Q:
        c=Q.pop(); s=to_seq(c)
        for i in range(6):
            for j in range(i+1,6):
                for inv in (0,1):
                    t2=from_seq(Aij(s,i,j,inv)); cf,au=md.canon(t2)
                    if cf not in seen: seen[cf]=au; Q.append(cf)
    return seen
if __name__=='__main__':
    b=sys.argv[1]; T=pickle.load(open('tup_'+b,'rb'))
    found=[k for k in T if k is not None]
    print('ORDER',ORDER,'rel ok',all(check_rel(t) for t in found))
    orbs=[]; rest=set(found)
    while rest:
        t=next(iter(rest)); O=orbit(t); orbs.append(O); rest-=set(O)
        print('orbit size',len(O),'weighted',sum(1/a for a in O.values()),'found in it',len(set(found)&set(O)))
    pickle.dump(orbs,open('orb_'+b,'wb'))
