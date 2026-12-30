# Checker for main-main (zeta shared, N=id) W-W shapes at n=p+r, rows 6 and 34,
# using the filled-direction principle (see fork_mm_deg2.md, rule F) plus the annulus fallback.
import sys, itertools, pickle, math
from collections import defaultdict
R_=int(__import__("os").environ.get("RR","4"))
def lab(x): return x//2 if x<6 else 10+x
def anti(x): return x^1
def act(K,x):  # K None = id, else R_K fixes pair K
    if x>=6: return x if K is None else -100
    if K is None: return x
    return x if lab(x)==K else anti(x)
VALS=range(6)

def build(c):
    s1,s2,edges,pairs,S,ns=c
    m=len(S)
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    z=[i for i in range(m) if S[i][1]=='Z/Z'][0]
    def firstS(nb,frm):
        out=[];st=[(nb,frm)]
        while st:
            x,f=st.pop()
            if x<m: out.append(x); continue
            for y in adj[x]:
                if y!=f: st.append((y,x))
        return out
    prevn={z:None}; st=[z]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in prevn: prevn[y]=x; st.append(y)
    parent={z:None}
    for q in range(m):
        if q==z: continue
        y=prevn[q]; nbq=y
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
        return ('Z' if (a if leg==1 else b)=='Z' else 'Y', e[0] if leg==1 else e[1])
    if (t=='u1' and leg==1) or (t=='u2' and leg==2): return ('Y', e)
    return None

def kind_of(S,P,row):
    t,nm,e,d=S[P]
    if t!='sh': return 'unsh'
    if e==(1,1):
        return 'mob' if (row=='row6' or d<=2) else 'free'
    return 'big'

def analyze(c,row,detail=False):
    global CHI
    if row=='row5':
        worst=None
        for ch in (0,1,2):
            CHI=ch
            r_=analyze(c,'row6',detail)
            if r_ is not None and (worst is None or r_[0]<worst[0]): worst=r_
        return worst
    S,z,order,parent,dirs=build(c)
    sides=[P for P in order if P!=z]
    degz=len(dirs[z])
    full=[j for j in (1,2) if all(comp(S,P,j) is not None for P in range(len(S)))]
    hasbig=any(kind_of(S,P,row)=='big' for P in sides)
    # which direction (index at zeta) each side belongs to
    topdir={}
    for di,g in enumerate(dirs[z]):
        st=list(g)
        while st:
            q=st.pop(); topdir[q]=di
            for gg in dirs[q]: st.extend(gg)
    worst=None
    # enumerate top-level values (distinct) ; by octahedral symmetry fix first to 0
    OUT=bool(__import__('os').environ.get('OUT'))
    pool=list(VALS)+([6,7,8,9][:degz] if OUT else [])
    for tv in itertools.permutations(pool,degz):
        inb=[x for x in tv if x<6]
        if OUT:
            if len(inb)==degz: continue
            outs=[x for x in tv if x>=6]
            if outs!=sorted(outs) or (outs and outs[0]!=6): continue
        if inb and inb[0]!=0: continue
        if len(inb)>=2 and inb[1] not in (1,2): continue   # second value: antipode or not (symmetry)
        res=enum_sides(S,z,order,parent,dirs,sides,row,tv,full,degz,topdir,hasbig,detail)
        if res is None: continue
        if worst is None or res[0]<worst[0]: worst=res
    return worst

def enum_sides(S,z,order,parent,dirs,sides,row,tv,full,degz,topdir,hasbig,detail):
    worst=None
    # room values: for each side P, the values (v1,v2) of its d0-room; for zeta dirs: (tv[i],tv[i])
    def rec(idx,assign,dval):
        nonlocal worst
        if idx==len(sides):
            r=score(S,z,order,parent,dirs,sides,row,tv,full,degz,topdir,hasbig,assign,dval)
            if r is not None and (worst is None or r[0]<worst[0]): worst=r+((dict(assign),dict(dval)) if detail else ())
            return
        P=sides[idx]
        a1,a2=dval[P]
        k=kind_of(S,P,row)
        t,nm,e,d=S[P]
        opts=[]
        if k=='mob':
            if a1 is None or a2 is None: return
            if lab(a1)!=lab(a2): return
            for K in (None,0,1,2):
                if act(K,a1)==a2: opts.append(('mob',K,1,1))
        elif k=='free':
            opts.append(('free',None,1,1))
        elif k=='big':
            e1,e2=e
            if a1 is not None and a2 is not None and e1==e2 and lab(a1)==lab(a2):
                for K in (None,0,1,2):
                    if act(K,a1)==a2:
                        for mm in (range(1,e1+1) if a1<6 else [1]): opts.append(('rel',K,mm,mm))
            if e1==e2==2:
                # Lemma H + (N): with no Omega inside the disk, 'none' forces m=1, good, T<=4 ('w0'); otherwise >=1 Omega inside ('w1')
                opts.append(('none','good',1,1,'w0'))
                for m1 in range(1,e1+1):
                    for m2 in range(1,e2+1):
                        opts.append(('none','good',m1,m2,'w1')); opts.append(('none','bad',m1,m2,'w1'))
            else:
                for m1 in range(1,e1+1):
                    for m2 in range(1,e2+1):
                        if (a1 is not None and a1>=6 or a2 is not None and a2>=6) and (m1,m2)!=(1,1): continue
                        opts.append(('none','good',m1,m2)); opts.append(('none','bad',m1,m2))
        else:
            ee=e
            for mm in range(1,ee+1): opts.append(('unsh',t,mm,mm))
        for o in opts:
            # child directions values
            groups=dirs[P]
            # candidate values for child rooms
            def childvals(o):
                kk=o[0]
                if kk=='mob':
                    K=o[1]
                    cands=[(x,act(K,x)) for x in VALS if x!=a1]
                    return cands, True   # distinct directions -> distinct values
                if kk=='rel':
                    K=o[1]
                    return [(x,act(K,x)) for x in VALS], False
                if kk in ('none','free'):
                    return [(x,y) for x in VALS for y in VALS], False
                if kk=='unsh':
                    if o[1]=='u1': return [(x,a2) for x in VALS if True], False
                    else: return [(a1,y) for y in VALS], False
            cands,distinct=childvals(o)
            if o[0]=='unsh' and len(cands)>0 and o[1]=='u1' and False: pass
            for combo in itertools.product(cands,repeat=len(groups)):
                if distinct and len(set(x for x,_ in combo))<len(combo): continue
                nd=dict(dval)
                for g,(x,y) in zip(groups,combo):
                    for q in g: nd[q]=(x,y)
                assign[P]=o
                assign[('cv',P)]=combo
                rec(idx+1,assign,nd)
        assign.pop(P,None)
    dval={}
    for i,g in enumerate(dirs[z]):
        for q in g: dval[q]=(tv[i],tv[i])
    rec(0,{},dval)
    return worst


def score(S,z,order,parent,dirs,sides,row,tv,full,degz,topdir,hasbig,A,dval):
    T=0
    LDexists=False
    rooms={}      # rid -> dict(P,vals,children,cost)
    roomsP=defaultdict(list)
    subtree={}
    def sub(P):
        out=[P]
        for g in dirs[P]:
            for q in g: out+=sub(q)
        return out
    for P in sides:
        o=A[P]; kk=o[0]; t,nm,e,d=S[P]; a1,a2=dval[P]
        combo=A[('cv',P)]; groups=dirs[P]
        used=defaultdict(int)
        for gi,(g,(x,y)) in enumerate(zip(groups,combo)):
            pts=1+sum((min(S[q][2]) if S[q][0]=='sh' else S[q][2]) for q in g)
            if x!=y and lab(x)==lab(y): T+=pts
            if lab(x)!=lab(y): LDexists=True
            rid=(P,'c',gi); rooms[rid]=dict(P=P,vals=(x,y),children=g); roomsP[P].append(rid)
            used[x]+=1
        if kk=='mob':
            K=o[1]
            for x in VALS:
                if x==a1 or used[x]: continue
                y=act(K,x)
                if x!=y: T+=1
                rid=(P,'d',x); rooms[rid]=dict(P=P,vals=(x,y),children=[]); roomsP[P].append(rid)
        elif kk=='rel':
            K=o[1]; e1=e[0]
            for x in VALS:
                y=act(K,x)
                mult=e1-(o[2] if x==a1 else 0)-used[x]
                if mult<=0: continue
                if x!=y: T+=mult
                rid=(P,'d',x); rooms[rid]=dict(P=P,vals=(x,y),children=[]); roomsP[P].append(rid)
        elif kk=='none':
            e1,e2=e; mm=min(o[2],o[3])
            if a1>=6 or a2>=6: tt=(3*(e1+e2))//2
            elif len(o)>4 and o[4]=='w0': tt=4
            elif a1==a2: tt=(3*(e1+e2)-mm)//2
            elif lab(a1)==lab(a2): tt=(3*(e1+e2)-2*mm)//2
            else: tt=(3*(e1+e2))//2
            if not groups and __import__('os').environ.get('SBOUND'):
                # each mismatched coincidence sits in its own non-d0 direction of P where both reductions are unramified over B-bar
                sb=min((2*e1+4 if a1>=6 else 2*e1+2+o[2]), (2*e2+4 if a2>=6 else 2*e2+2+o[3]))
                tt=min(tt,sb)
            T+=tt
            LDexists=True
        elif kk=='free':
            T+=5; LDexists=True
        elif kk=='unsh':
            T+=e; LDexists=True
    if row=='row34' and not LDexists:
        return (10**6,'tool1',0,T)
    fillable_kind=lambda P: A[P][0] in ('mob','rel')
    def holeable(P,beta,cval):
        o=A[P]; v1,v2=dval[P]
        if v1!=v2 or v1 not in (beta,cval): return False
        if o[0] in ('mob','rel'): return o[1] is not None
        if o[0]=='none': return (o[1]=='good' or bool(__import__('os').environ.get('RHOLE'))) and o[2]==o[3]
        return False
    allmob=all(A[P][0]=='mob' for P in sides)
    best=None
    for j in full:
        dinfo=[]
        for i in range(6-sum(1 for x in tv if x<6)): dinfo.append(dict(kp=-1,deep=0,usable=True,killsets=[[('clean',i)]],cost={('clean',i):2}))
        for di,g in enumerate(dirs[z]):
            beta=tv[di]
            OUTDIR=beta>=6
            msum=0; m1s=m2s=0
            for q in g:
                o=A[q]
                if o[0] in ('mob','free'): mj=1; m1s+=1; m2s+=1
                elif o[0]=='rel': mj=o[2]; m1s+=o[2]; m2s+=o[2]
                elif o[0]=='none': mj=o[2] if j==1 else o[3]; m1s+=o[2]; m2s+=o[3]
                else:
                    mj=o[2]
                    if o[1]=='u1': m1s+=o[2]
                    else: m2s+=o[2]
                msum+=mj
            allP=[]
            for q in g: allP+=sub(q)
            deep=0
            for q in allP:
                cj=comp(S,q,j)
                if cj is None: continue
                ej=cj[1]; o=A[q]
                if o[0] in ('rel','unsh'): mq=o[2]
                elif o[0]=='none': mq=o[2] if j==1 else o[3]
                else: mq=1
                deep+=2*ej-1-mq
                for gg in dirs[q]:
                    Cg=sum(comp(S,q2,j)[1] for q2 in gg if comp(S,q2,j) is not None)
                    deep+=(1+Cg)//2
            # enumerate (c, holes)
            Rid=('R',di)
            choices=[]
            for cval in VALS:
                if cval==beta: continue
                for mask in range(1<<len(allP)):
                    H=set(allP[i] for i in range(len(allP)) if mask>>i&1)
                    # region: S points not inside a hole (a hole's strict subtree excluded)
                    inside=set()
                    for h in H:
                        for q in sub(h):
                            if q!=h: inside.add(q)
                    if H & inside: continue
                    ok=True; req=[Rid]
                    for q in allP:
                        if q in inside: continue
                        if q in H:
                            if not holeable(q,beta,cval): ok=False; break
                            continue
                        if not fillable_kind(q): ok=False; break
                        for rid in roomsP[q]:
                            x,y=rooms[rid]['vals']
                            if x in (beta,cval) or y in (beta,cval):
                                if x!=y: ok=False; break
                                req.append(rid)
                        if not ok: break
                    if ok: choices.append(frozenset(req))
            usable=len(choices)>0
            costR=2 if (m1s-m2s)%2==0 else 1
            cc=1 if hasbig else 2
            costs={Rid:costR}
            for ch in choices:
                for rid in ch:
                    if rid!=Rid: costs[rid]=cc
            if OUTDIR: dinfo.append(dict(kp=0,deep=deep,usable=True,killsets=[],cost={},out=True)); continue
            dinfo.append(dict(kp=msum-(1 if msum%2==0 else 0),deep=deep,usable=usable,killsets=[list(ch) for ch in choices],cost=costs,rid=Rid))
        # Lemma H (H'): at a shared side with e1!=e2, Omega must sit in >= F_P distinct non-d0 directions of P
        FP={}
        for P in sides:
            t_,nm_,e_,d_=S[P]
            HF=bool(__import__('os').environ.get('HFIX'))
            if t_!='sh' or (e_[0]==e_[1] and not HF): continue
            o=A[P]
            m1_=o[2] if o[0] in ('none','rel') else 1
            m2_=o[3] if o[0] in ('none','rel') else 1
            if HF:
                a1_,a2_=dval[P]
                c1=2*e_[0]+4 if a1_>=6 else 2*e_[0]+2+m1_
                c2=2*e_[1]+4 if a2_>=6 else 2*e_[1]+2+m2_
            else: c1=2*e_[0]+4-(1 if m1_==1 else 0); c2=2*e_[1]+4-(1 if m2_==1 else 0)
            FP[P]=abs(c1-c2)
        for P in sides:
            o=A[P]
            if o[0]=='none' and len(o)>4 and o[4]=='w1': FP[P]=max(FP.get(P,0),1)
        if __import__("os").environ.get("NOFP"): FP={}
        # antichain max
        Fbest=0
        Ps=list(FP)
        for mask in range(1<<len(Ps)):
            ch=[Ps[i] for i in range(len(Ps)) if mask>>i&1]
            okc=True
            for x in ch:
                for y in ch:
                    if x!=y and y in sub(x): okc=False
            if okc: Fbest=max(Fbest,sum(FP[x] for x in ch))
        if row=='row6': budget=max(0,4-Fbest)
        else:
            budget=0 if Fbest>4 else 2
            # an unshared leaf side of leg i carries all 3 failures of leg i (deficit 4-deg=3), so u or w is pinned there
            if any(S[P][0] in ('u1','u2') and S[P][3]==1 for P in sides): budget=0
            if __import__('os').environ.get('B0'): budget=0
        # adversary: choose set of rooms (Omega) with total cost<=budget maximizing loss
        cleanvals=[v for v in VALS if v not in tv]
        def allowed(rid):
            if CHI is None: return True
            if rid[0]=='clean': return lab(cleanvals[rid[1]])==CHI
            if rid[0]=='R': return lab(tv[rid[1]])==CHI
            x,y=rooms[rid]['vals']
            return lab(x)==CHI or lab(y)==CHI
        allrooms={}
        for d in dinfo:
            for rid,cst in d['cost'].items():
                if allowed(rid): allrooms[rid]=cst
        rl=list(allrooms)
        bestloss=None
        def killed(d,Om):
            if d.get('out'): return False
            if not d['usable']: return True
            return all(any(r in Om for r in ks) for ks in d['killsets'])
        # subsets of size<=budget
        for size in range(0,budget+1):
            for Om in itertools.combinations(rl,size):
                if sum(allrooms[r] for r in Om)>budget: continue
                Oms=set(Om)
                lp_=Fr(0); lc=Fr(0)
                for d in dinfo:
                    if killed(d,Oms): lp_+=Fr(1,2); lc+=Fr(d['kp'],2)
                if CHI is not None and allmob:
                    if any(d.get('rid') in Oms and d['kp']%2==1 and killed(d,Oms) for d in dinfo): lc-=1
                if bestloss is None or (lp_,lc)>bestloss: bestloss=(lp_,lc)
        deepall=sum(d['deep'] for d in dinfo)
        Ep=2-bestloss[0]; Ec=Fr(2*R_-2)-bestloss[1]-deepall
        if best is None or (Ep,Ec)>best: best=(Ep,Ec)
    if best is None: return (-10**9,0,0,T)
    Ep,Ec=best
    slack=1 if row=='row6' else 0
    need=T-slack
    if Ep>0: thr=max(0,math.ceil((need-Ec)/Ep))
    elif Ec>=need: thr=0
    else: thr=10**9
    return (-thr, Ep, Ec, T)

from fractions import Fraction as Fr
CHI=None
if __name__=='__main__':
    f,row=sys.argv[1],sys.argv[2]
    mindeg=int(sys.argv[3]) if len(sys.argv)>3 else 2
    sh,ex=pickle.load(open(f+'.shapes.pkl','rb'))
    for k in sorted(sh):
        if 'sh:Z:Z' not in k: continue
        c=ex[k]
        dz=[x for x in c[4] if x[1]=='Z/Z'][0][3]
        if dz<mindeg: continue
        b=analyze(c,row)
        if b is None: print('NOCONF',sh[k],k); continue
        thr=-b[0]
        print('thr=%s Ep=%s Ec=%s T=%s cnt=%d degz=%d'%(thr if thr<10**8 else 'INF',b[1],b[2],b[3],sh[k],dz),k)
