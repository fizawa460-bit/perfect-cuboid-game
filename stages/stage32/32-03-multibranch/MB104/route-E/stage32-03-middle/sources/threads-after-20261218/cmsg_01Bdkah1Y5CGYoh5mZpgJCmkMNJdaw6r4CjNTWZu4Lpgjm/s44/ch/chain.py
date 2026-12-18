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
    # choose v: a-b edge first
    v=None
    for i,(x,y) in enumerate(fe):
        if {x,y}=={fa,fb}: v={i:1}; break
    if v is None:
        noab+=1
        # BFS over (face, sign-parity) : need alternating path; a bridge (x,x) with -1 acts as parity flip at x
        # state (face, need) where 'need' = sign of next edge (+1 or -1). start at fa need +1; edge (x,y) with sign sg: x gets sg, y gets sg; balance at intermediate face: incoming sg_in + outgoing sg_out =0
        # bridge at x with sign sg contributes 2sg to x.
        start=(fa,1); prev={start:None}; q=deque([start]); goal=None
        while q:
            st=q.popleft(); x,sg=st
            for i,(p,r) in enumerate(fe):
                if p==r==x and x not in (fa,fb):
                    # x has received -sg already (incoming had sign -sg ... ) handle: at x after incoming edge sign s_in, net s_in; next edge sign sg=-s_in. Bridge with sign sg gives 2sg -> net s_in+2sg=-s_in, so next edge sign = s_in = -sg
                    ns=(x,-sg)
                    if ns not in prev: prev[ns]=(st,i,sg); q.append(ns)
                    continue
                if x in (p,r) and p!=r:
                    y=r if p==x else p
                    if y==fb and sg==1:
                        goal=(st,i,sg); break
                    if y in (fa,fb): continue
                    ns=(y,-sg)
                    if ns not in prev: prev[ns]=(st,i,sg); q.append(ns)
            if goal: break
        if goal is None: nopath+=1; continue
        v=Counter(); st,i,sg=goal; v[i]+=sg
        while prev[st] is not None:
            st,i,sg=prev[st]; v[i]+=sg
        v=dict(v)
    for i,val in v.items():
        h,g=edges[i]
        if vert[h]==vert[g]:
            if val>0: collapse[(fe[i][0]==fe[i][1])]+=1
            else: collapse['neg-loop']+=1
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
for k,i,o in bad[:10]: print(i,o)
print('sum in',sum(inH.values()),'sum out',sum(outH.values()))
