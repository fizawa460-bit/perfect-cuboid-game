import sys,itertools
from collections import Counter,defaultdict,deque
sys.path.insert(0,'/home/user/s44/f4')
t=int(sys.argv[1])
def pairings(lst):
    if not lst: yield []; return
    a=lst[0]
    for i in range(1,len(lst)):
        for rest in pairings(lst[1:i]+lst[i+1:]): yield [(a,lst[i])]+rest
H=4*t+2; L1,L2=4*t,4*t+1
def faces(alpha,sigma,hs):
    phi={h:sigma[alpha[h]] for h in hs}
    seen={}; nf=0
    for h in hs:
        if h not in seen:
            x=h
            while x not in seen: seen[x]=nf; x=phi[x]
            nf+=1
    return seen,nf
def canon(alpha,sigma,face,fa,fb):
    # BFS from L1
    lab={L1:0}; order=[L1]; q=deque([L1])
    while q:
        x=q.popleft()
        for y in (alpha[x],sigma[x]):
            if y not in lab: lab[y]=len(order); order.append(y); q.append(y)
    # face labels canonical: a,b, rest by first appearance
    fl={fa:'a',fb:'b'}; k=0
    for x in order:
        if face[x] not in fl: fl[face[x]]=k; k+=1
    return tuple((lab[alpha[x]],lab[sigma[x]],fl[face[x]]) for x in order)
inH=Counter(); outH=Counter(); collapse=Counter(); nG=0; noab=0; nopath=0
for pr in pairings(list(range(H))):
    alpha=[0]*H
    for a,b in pr: alpha[a]=b; alpha[b]=a
    if alpha[L1]==L2: continue
    sigma=[0]*H; vert=[0]*H
    for v in range(t):
        for i in range(4): h=4*v+i; sigma[h]=4*v+(i+1)%4; vert[h]=v
    sigma[L1]=L1; sigma[L2]=L2; vert[L1]=t; vert[L2]=t+1
    par=list(range(t+2))
    def f(x):
        while par[x]!=x: x=par[x]
        return x
    for h in range(H): par[f(vert[h])]=f(vert[alpha[h]])
    if len({f(v) for v in range(t+2)})>1: continue
    face,nf=faces(alpha,sigma,range(H))
    if (t+2)-H//2+nf!=2: continue
    fa,fb=face[L1],face[L2]
    if fa==fb: continue
    nG+=1
    edges=[(h,alpha[h]) for h in range(H) if h<alpha[h] and h not in (L1,L2) and alpha[h] not in (L1,L2)]
    fe=[(face[h],face[g]) for h,g in edges]
    from fractions import Fraction
    abs_=[i for i,(x,y) in enumerate(fe) if {x,y}=={fa,fb}]
    if abs_:
        v={i:Fraction(1,len(abs_)) for i in abs_}
    else:
        noab+=1
        # state graph: nodes (face,sign); arcs labelled (edge i, sign)
        def nbrs(st):
            x,sg=st
            for i,(p,r) in enumerate(fe):
                if p==r==x and x not in (fa,fb): yield (x,-sg),i,sg
                elif x in (p,r) and p!=r:
                    if FB[0] and sg<0 and vert[edges[i][0]]==vert[edges[i][1]]: continue
                    y=r if p==x else p
                    if y==fb and sg==1: yield 'GOAL',i,sg
                    elif y not in (fa,fb): yield (y,-sg),i,sg
        def runbfs():
            start=(fa,1); dist={start:0}; order=[start]; q=deque([start]); gd=None
            while q:
                st=q.popleft()
                if gd is not None and dist[st]>=gd: continue
                for ns,i,sg in nbrs(st):
                    if ns=='GOAL':
                        gd=dist[st]+1 if gd is None else gd
                        continue
                    if ns not in dist: dist[ns]=dist[st]+1; q.append(ns); order.append(ns)
            return start,dist,order,gd
        FB=[True]
        start,dist,order,gd=runbfs()
        if gd is None:
            FB[0]=False; start,dist,order,gd=runbfs()
        if gd is None: nopath+=1; continue
        # count paths forward
        npf={start:1}
        for st in order:
            if st not in npf or dist[st]>=gd: continue
            for ns,i,sg in nbrs(st):
                if ns!='GOAL' and dist.get(ns)==dist[st]+1: npf[ns]=npf.get(ns,0)+npf[st]
        # backward counts to goal
        npb={}
        for st in reversed(order):
            if dist[st]>=gd: npb[st]=0; continue
            c=0
            for ns,i,sg in nbrs(st):
                if ns=='GOAL' and dist[st]+1==gd: c+=1
                elif ns!='GOAL' and dist.get(ns)==dist[st]+1: c+=npb.get(ns,0)
            npb[st]=c
        tot=npb[start]; v=Counter()
        for st in order:
            if st not in npf or dist[st]>=gd: continue
            for ns,i,sg in nbrs(st):
                if ns=='GOAL' and dist[st]+1==gd: v[i]+=Fraction(sg*npf[st],tot)
                elif ns!='GOAL' and dist.get(ns)==dist[st]+1: v[i]+=Fraction(sg*npf[st]*npb.get(ns,0),tot)
        v={i:x for i,x in v.items() if x!=0}
    FB=[False]
    for i,val in v.items():
        h,g=edges[i]
        if vert[h]==vert[g]:
            hs=[x for x in range(H) if x not in (h,g)]
            s2={x:sigma[x] for x in hs}
            # loop h..g at same vertex: remove both; predecessor links
            ph=[x for x in range(H) if sigma[x]==h][0]; pg=[x for x in range(H) if sigma[x]==g][0]
            s2[ph]=sigma[h] if sigma[h]!=g else sigma[g]
            s2[pg]=sigma[g] if sigma[g]!=h else sigma[h]
            if ph==g: pass
            a2={x:alpha[x] for x in hs}; face2={x:face[x] for x in hs}
            if ph in s2 and s2[ph] in (h,g): s2[ph]=sigma[s2[ph]]
            if pg in s2 and s2[pg] in (h,g): s2[pg]=sigma[s2[pg]]
            key=('pinch',canon(a2,s2,face2,fa,fb))
            iscol=(fe[i][0] in (fa,fb)) and (fe[i][0]!=fe[i][1]) and any(alpha[x] in (L1,L2) for x in (sigma[h],sigma[g]))
            if iscol: collapse['facecollapse']+=val; continue
            if val>0: outH[key]+=val
            else: inH[key]+=-val
            continue
        # contract edge i
        u,w=vert[h],vert[g]
        s2=dict()
        hs=[x for x in range(H) if x not in (h,g)]
        for x in hs: s2[x]=sigma[x]
        # rotation at merged vertex: sigma h -> ... ; predecessor of h at u maps to sigma[g]; predecessor of g at w maps to sigma[h]
        ph=[x for x in range(H) if sigma[x]==h][0]; pg=[x for x in range(H) if sigma[x]==g][0]
        s2[ph]=sigma[g]; s2[pg]=sigma[h]
        a2={x:alpha[x] for x in hs}
        face2={x:face[x] for x in hs}
        key=canon(a2,s2,face2,fa,fb)
        if val>0: outH[key]+=val
        else: inH[key]+=-val
print('G',nG,'noab',noab,'nopath',nopath,'collapse',dict(collapse))
keys=set(inH)|set(outH)
bad=[(k,inH[k],outH[k]) for k in keys if inH[k]>outH[k]]
print('H with in',sum(1 for k in keys if inH[k]),'H total',len(keys),'in>out',len(bad))
for k,i,o in bad[:10]: print(float(i),float(o))
print('sum in',sum(inH.values()),'sum out',sum(outH.values()))
rat=sorted((outH[k]/inH[k],inH[k],outH[k]) for k in keys if inH[k]>0)
print('min out/in ratios',[(float(r),float(i),float(o)) for r,i,o in rat[:6]])
