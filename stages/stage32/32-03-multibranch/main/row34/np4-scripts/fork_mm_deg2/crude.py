# Crude E-vs-T checker for main-main (Z/Z shared) W-W configurations, rows 6 and 34.
# Model (see fork_mm_deg2.md): rooms = components of P^1 minus S.
import sys, ast, itertools, pickle
from fractions import Fraction as Fr
from collections import defaultdict
PAIR=[(0,1),(2,3),(4,5)]
def lab(x): return x//2
def anti(x): return x^1
# V4 elements: id and R_K (fix pair K pointwise, swap inside the other pairs)
def V4(K):
    if K is None: return lambda x:x
    return lambda x: x if lab(x)==K else anti(x)
V4S=[None,0,1,2]
def act(K,x): return V4(K)(x)

def build(c):
    s1,s2,edges,pairs,S,ns=c
    m=len(S); N=m+ns
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    z=[i for i in range(m) if S[i][1]=='Z/Z'][0]
    # children grouping: for S point P and hull neighbor nb (not toward root), first S points reached
    par={}; dirs={}  # dirs[P] = list of (nb, [children S points]) excluding parent direction
    def firstS(nb,frm):
        out=[];st=[(nb,frm)]
        while st:
            x,f=st.pop()
            if x<m: out.append(x); continue
            for y in adj[x]:
                if y!=f: st.append((y,x))
        return out
    # root the hull tree at z; parent S point and the hull neighbor of q toward parent
    prevn={z:None}; st=[z]; seq=[]
    while st:
        x=st.pop(); seq.append(x)
        for y in adj[x]:
            if y not in prevn: prevn[y]=x; st.append(y)
    parent={z:None}
    for q in range(m):
        if q==z: continue
        y=prevn[q]; nbq=y
        # nbq = neighbor of q toward root; walk up to first S point
        while y>=m: y=prevn[y]
        parent[q]=(y,nbq)
    order=[z]; i=0; dirs={}
    while i<len(order):
        P=order[i]; i+=1
        dl=[]
        for nb in adj[P]:
            if parent[P] is not None and nb==parent[P][1]: continue
            ch=firstS(nb,P); dl.append(ch); order.extend(ch)
        dirs[P]=dl
    return S,z,order,parent,dirs

def comp(S,P,leg):
    t,nm,e,d=S[P]
    if t=='sh':
        a,b=nm.split('/')
        nmj=a if leg==1 else b; ej=e[0] if leg==1 else e[1]
        return ('Z' if nmj=='Z' else 'Y', ej)
    if (t=='u1' and leg==1) or (t=='u2' and leg==2): return ('Z' if nm=='Z' else 'Y', e)
    return None

def analyze(c,row,verbose=False):
    S,z,order,parent,dirs=build(c)
    r=4
    full=[j for j in (1,2) if all(comp(S,P,j) is not None for P in range(len(S)))]
    sides=[P for P in order if P!=z]
    degz=len(dirs[z])
    # enumerate per-side choices
    def choices(P):
        t,nm,e,d=S[P]
        if t=='sh':
            e1,e2=e
            if e1==1 and e2==1:
                lp = (row=='row6') or d<=2
                if lp: return [('mob',K) for K in V4S]
                return [('free',None)]
            out=[]
            ms=[(m1,m2) for m1 in range(1,e1+1) for m2 in range(1,e2+1)]
            if e1==e2:
                for K in V4S:
                    for m1 in range(1,e1+1): out.append(('rel',K,m1,m1))
            for m1,m2 in ms:
                out.append(('none','good',m1,m2)); out.append(('none','bad',m1,m2))
            return out
        return [('unsh',None)]
    best=None
    for ch in itertools.product(*[choices(P) for P in sides]):
        C=dict(zip(sides,ch))
        res=evaluate(S,z,order,parent,dirs,C,row,full,degz)
        if res is None: continue
        if best is None or res[0]<best[0]: best=res+(C,)
    return best

def evaluate(S,z,order,parent,dirs,C,row,full,degz):
    # status propagation: rooms' status in {VS,VD,LD}; at Moebius-V4 side P with parent room status st:
    # we track only status symbolically with worst-case freedom; return (margin_const, margin_p, info)
    # margin = E_lower - T_upper + (1 if row6 else 0)  ... contradiction iff margin>=0 for row6 (E>=T-1), rows34 E>=T
    # E_lower = A*p + B ; we return linear form
    T=0
    # parent-room status of each side: computed top-down; for worst case we let free statuses be chosen to maximize T
    # Simplification: status of room containing d0 of P
    st={}
    for P in order:
        if P==z: continue
        Q=parent[P][0]
        if Q==z: st[P]='VS'
        else:
            st[P]=st.get(('room',P),'?')
    # Evaluate T per side and child-room statuses
    room_status={}
    Tsum=0; bad=False
    for P in order:
        if P==z: continue
        t,nm,e,d=S[P]
        sp=st[P] if st[P]!='?' else room_status.get(P,'free')
        ch=C[P]
        kind=ch[0]
        kids=dirs[P]  # list of child groups (rooms with children)
        if kind=='mob':
            K=ch[1]
            if sp=='VS':
                # M fixes parent value: K must be None or label of parent value; WLOG parent value label = K0
                if K not in (None,'K0') and K is not None: pass
            # we encode: for VS parent, allowed M: id or R_{K0}; for VD parent: two nontrivial choices; LD impossible (LP)
            if sp=='LD': return None
            if sp=='VS':
                if K not in (None,0): return None   # label it K0=0
                moved = 0 if K is None else 4
                Tnd = moved
            elif sp=='VD':
                if K is None: return None
                Tnd=3
            else:  # free parent (child of non-mob side): any
                Tnd=4 if K is not None else 0
            # child rooms: each child group occupies one direction; status: if M=id -> VS; else choose VS or VD (worst case)
            for g in kids:
                for q in g:
                    room_status[q]= 'VS' if K is None else 'free'
            # T from childless VD rooms: Tnd minus directions used by child rooms (child room T counted separately)
            Tsum+=Tnd
            for g in kids:
                if K is not None:
                    Tsum+= max(0, 1+len(g)-1)  # child room points 1+|g| (m=1 children), replaces its 1
        elif kind=='free':
            Tsum+=5
            for g in kids:
                for q in g: room_status[q]='free'
                Tsum+=len(g)
        elif kind=='rel':
            K,m1,m2=ch[1],ch[2],ch[3]
            e1,e2=e
            if sp=='LD': return None
            if sp=='VS' and K not in (None,0): return None
            if sp=='VD' and K is None: return None
            moved=0 if K is None else 4
            Tsum+= e1*moved
            for g in kids:
                for q in g: room_status[q]='VS' if K is None else 'free'
                Tsum+= sum(1 for q in g)  # extra child points
        elif kind=='none':
            e1,e2=e; m1,m2=ch[2],ch[3]
            mm=min(m1,m2)
            if sp=='VS': Tb=(3*(e1+e2)-mm)//2
            elif sp=='VD': Tb=(3*(e1+e2)-2*mm)//2
            else: Tb=(3*(e1+e2))//2
            Tsum+=Tb
            for g in kids:
                for q in g: room_status[q]='free'
                Tsum+=len(g)
        elif kind=='unsh':
            ee=e
            Tsum+=ee
            for g in kids:
                for q in g: room_status[q]='free'
                Tsum+=len(g)
        # propagate
        for g in kids:
            for q in g:
                st[q]=room_status[q] if room_status[q]!='free' else 'free'
    # E lower bound for each full leg j
    bestE=None
    for j in full:
        sigk_c=2*4-2   # Sigma k = 2p + 2r - 2 -> p-coefficient 2, const 6
        # rooms at zeta
        clean=6-degz
        rooms=[]  # (pcoef, const, usable)
        for _ in range(clean): rooms.append((Fr(1,2),Fr(-1,2),True))
        for g in dirs[z]:
            msum=0; usable=True
            for q in g:
                ch=C[q]; cj=comp(S,q,j)
                if ch[0]=='mob': mj=1; usable &= ch[1] is not None
                elif ch[0]=='free': mj=1; usable=False
                elif ch[0]=='rel': mj=ch[2]; usable &= ch[1] is not None
                elif ch[0]=='none':
                    mj=ch[2] if j==1 else ch[3]; usable &= (ch[1]=='good' and ch[2]==ch[3])
                else: mj=1 if cj[1]==1 else cj[1]; usable=False   # unshared: m<=e, worst m=e
                msum+=mj
            # kmax floor((p+msum)/2) <= (p+msum)/2
            rooms.append((Fr(1,2),Fr(msum,2),usable))
        # deep k for leg j
        deep=0
        for P in order:
            if P==z: continue
            cj=comp(S,P,j); ej=cj[1]
            ch=C[P]
            if ch[0]=='rel': mj=ch[2]
            elif ch[0]=='none': mj=ch[2] if j==1 else ch[3]
            else: mj=1
            deep+=2*ej-1-mj
            for g in dirs[P]:
                Cg=0
                for q in g:
                    chq=C[q]; cq=comp(S,q,j)
                    if chq[0]=='rel': Cg+=chq[2]
                    elif chq[0]=='none': Cg+=(chq[2] if j==1 else chq[3])
                    elif chq[0]=='unsh': Cg+=cq[1]
                    else: Cg+=1
                deep+=(1+Cg)//2
        # Omega kills: row6 2 usable rooms, rows34 1 usable room (pick largest)
        nk=2 if row=='row6' else 1
        use=[x for x in rooms if x[2]]; unuse=[x for x in rooms if not x[2]]
        use.sort(key=lambda x:(x[0],x[1]),reverse=True)
        killed=use[:nk]; use=use[nk:]
        Ep=2-sum(x[0] for x in unuse+killed)
        Ec=6-sum(x[1] for x in unuse+killed)-deep
        cand=(Ep,Ec)
        if bestE is None or (Ep,Ec)>bestE: bestE=(Ep,Ec)
    Ep,Ec=bestE
    slack=1 if row=='row6' else 0
    # contradiction iff Ep*p+Ec >= Tsum - slack
    # margin at p: Ep*p + Ec - Tsum + slack ; return value at p=23 and slope
    return (Ep*23+Ec-Tsum+slack, Ep, Ec-Tsum+slack)

if __name__=='__main__':
    f,row=sys.argv[1],sys.argv[2]
    sh,ex=pickle.load(open(f+'.shapes.pkl','rb'))
    closed=0; openl=[]
    for k in sorted(sh):
        if 'sh:Z:Z' not in k: continue
        c=ex[k]
        dz=[x for x in c[4] if x[1]=='Z/Z'][0][3]
        if dz<2: continue
        b=analyze(c,row)
        if b is None: print('NOSOL?',k); continue
        mg,ep,ec,C=b
        thr = None
        if ep>0:
            import math
            thr=math.ceil((-ec)/ep) if ec<0 else 0
        ok = mg>=0
        print(('OK ' if ok else 'NO ')+'margin23=%s slope=%s const=%s thr=%s cnt=%d'%(mg,ep,ec,thr,sh[k]),k)
