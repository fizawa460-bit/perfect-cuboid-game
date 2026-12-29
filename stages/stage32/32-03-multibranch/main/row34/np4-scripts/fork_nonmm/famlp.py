# LP for the family: Z1, Z2 unshared and adjacent, every side shared and a leaf at Z1 or Z2.
import ast, sys, itertools
from collections import defaultdict
from fractions import Fraction as F
exec(open('xlp.py').read().split("if __name__")[0])
def parse(c):
    s1,s2,edges,pairs,S,ns=c
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    if ns: return None
    z1=[i for i,x in enumerate(S) if x[0]=='u1' and x[1]=='Z']
    z2=[i for i,x in enumerate(S) if x[0]=='u2' and x[1]=='Z']
    if not z1 or not z2: return None
    z1,z2=z1[0],z2[0]
    if z2 not in adj[z1]: return None
    Qs=[]
    for i,x in enumerate(S):
        if i in (z1,z2): continue
        if x[0]!='sh' or 'Z' in x[1]: return None
        if len(adj[i])!=1: return None
        at=adj[i][0]
        if at==z1: Qs.append((1,x[2][0],x[2][1]))
        elif at==z2: Qs.append((2,x[2][0],x[2][1]))
        else: return None
    return Qs
def opts(Qs,r):
    """enumerate discrete data; yield dict"""
    for bB,gB in itertools.product([0,1],[0,1]):
        for same in ([0,1] if bB and gB else [0]):
            perQ=[]
            for (at,e1,e2) in Qs:
                ch=[]
                for vB in (0,1):
                    for lab in ([0,1] if vB and (gB if at==1 else bB) else [0]):
                        # at==1: leg1 inward value v (vB), leg2 inward gamma; at==2: leg2 inward value v, leg1 inward beta
                        if at==1: r1=range(1,e1+1) if vB else [1]; r2=range(1,e2+1) if gB else [1]
                        else: r1=range(1,e1+1) if bB else [1]; r2=range(1,e2+1) if vB else [1]
                        for m1 in r1:
                            for m2 in r2: ch.append((vB,lab,m1,m2))
                perQ.append(ch)
            for combo in itertools.product(*perQ):
                yield dict(bB=bB,gB=gB,same=same,Q=list(zip(Qs,combo)))
def build(D,r,f,Hmin,pmin):
    V={}
    def v(name):
        if name not in V: V[name]=len(V)
        return V[name]
    rows=[]
    P=v('p'); rows.append(({P:1},'>=',pmin))
    bB,gB,same=D['bB'],D['gB'],D['same']
    # Z1 directions (leg1), Z2 directions (leg2)
    dirs={1:[],2:[]}  # (name, E offset, group 'X'/'Y')
    E1star=0;E2star=0; sig={1:0,2:0}; dirtyB={1:0,2:0}; dirtyLab={1:0,2:0}
    if bB: dirtyB[1]+=1
    if gB: dirtyB[2]+=1
    if bB and gB and same: dirtyLab[1]+=1; dirtyLab[2]+=1
    for qi,((at,e1,e2),(vB,lab,m1,m2)) in enumerate(D['Q']):
        if at==1:
            if bB is not None: pass
            E2star+= m2 if gB else 0
            if vB:
                dirtyB[1]+=1; dirtyLab[1]+=lab
                dirs[1].append(('q%d'%qi,m1,'X' if lab else 'Y'))
            in1B=vB; in2B=gB
        else:
            E1star+= m1 if bB else 0
            if vB:
                dirtyB[2]+=1; dirtyLab[2]+=lab
                dirs[2].append(('q%d'%qi,m2,'X' if lab else 'Y'))
            in1B=bB; in2B=vB
        u1=2*e1+4+(m1-2)*in1B; u2=2*e2+4+(m2-2)*in2B
        sig[1]+=u1; sig[2]+=u2
        D.setdefault('u',[]).append((u1,u2))
    for i,otherB in ((1,gB),(2,bB)):
        if dirtyB[i]>6 or dirtyLab[i]>2: return None
        xc=(2-dirtyLab[i]) if otherB else 0
        yc=6-dirtyB[i]-xc
        if not otherB:
            dirs[i]=[(n,E,'Y') for n,E,g in dirs[i]]
        for k in range(xc): dirs[i].append(('cx%d'%k,0,'X'))
        for k in range(yc): dirs[i].append(('cy%d'%k,0,'Y'))
    Jt={}; Ht={}
    tot={1:{},2:{}}
    # big regions: R_A (leg1 over beta), R_B (leg2 over gamma)
    big={1:(bB,E1star),2:(gB,E2star)}
    for i in (1,2):
        j=3-i
        # own direction simple counts s_i[d]
        for n,E,g in dirs[i]:
            s=v('s%d_%s'%(i,n)); tot[i][s]=1
            rows.append(({s:1,P:-1},'<=',E))
            if E%2==0: rows.append(({s:1},'>=',1))
        # other leg's big region simple points distributed in these cells
        hasB,Es=big[j]
        if hasB:
            S=v('S%d'%j); tot[j][S]=1
            rows.append(({S:1,P:-1},'<=',Es))
            if Es%2==0: rows.append(({S:1},'>=',1))
    # cells: for Z_i dirs: t_j (other leg big region pts) in each dir, plus ann, plus other
    for i in (1,2):
        j=3-i
        hasB,Es=big[j]
        if not hasB: continue
        S=V['S%d'%j]
        cells=[]
        for n,E,g in dirs[i]:
            t=v('t%d_%s'%(j,n)); cells.append(t)
            s=V['s%d_%s'%(i,n)]
            if g=='X':
                J=v('J%d_%s'%(i,n)); Jt[J]=1
                rows.append(({J:1,s:-1},'<=',0)); rows.append(({J:1,t:-1},'<=',0))
            else:
                h=v('h%d_%s'%(i,n)); Ht[h]=1
                rows.append(({h:1,s:-1},'<=',0)); rows.append(({h:1,t:-1},'<=',0))
        ta=v('t%d_ann'%j); cells.append(ta)
        cells.append(v('t%d_oth'%j))
        rows.append(({**{c:1 for c in cells},S:-1},'==',0))
    if bB and gB:
        a1=V['t1_ann']; a2=V['t2_ann']
        if same:
            J=v('Jann'); Jt[J]=1
        else:
            J=v('Hann'); Ht[J]=1
        rows.append(({J:1,a1:-1},'<=',0)); rows.append(({J:1,a2:-1},'<=',0))
    for qi,(u1,u2) in enumerate(D['u']):
        J=v('JQ%d'%qi); H=v('HQ%d'%qi); Jt[J]=1; Ht[H]=1
        rows.append(({J:1,H:1},'<=',min(u1,u2)))
    NS=2*r+4
    for i in (1,2):
        rows.append(({**tot[i],P:-2},'==',NS-sig[i]))
    rows.append(({**Jt,P:-2},'==',NS-f))
    if Ht: rows.append((dict(Ht),'>=',Hmin))
    elif Hmin>0: return 'inf'
    return V,rows
def prange(D,r,f,Hmin,pmin):
    b=build(D,r,f,Hmin,pmin)
    if b is None or b=='inf': return None
    V,rows=b
    st,lo,x=solve(len(V),rows,{V['p']:1},'min')
    if st=='infeasible': return None
    st2,hi,x2=solve(len(V),rows,{V['p']:1},'max')
    return (lo, None if st2=='unbounded' else -hi if False else hi, x, V)
if __name__=='__main__':
    log,row,r,pmin=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
    f,Hmin=(3,2) if row=='row34' else (2,0)
    seen=set()
    for line in open(log):
        if not line.startswith('(('): continue
        c=ast.literal_eval(line)
        if len(c)==6 and any(x[1]=='Z/Z' for x in c[4]): continue
        Qs=parse(c)
        key=(tuple(sorted(Qs)) if Qs else None, str(c[2]) if Qs is None else '')
        if Qs is None: print('NOT IN FAMILY',c); continue
        k=tuple(sorted(Qs))
        if k in seen: continue
        seen.add(k)
        worst=None; feas=0; ntot=0
        for D in opts(Qs,r):
            ntot+=1
            res=prange(D,r,f,Hmin,pmin)
            if res is None: continue
            feas+=1
            lo,hi,x,V=res
            if worst is None or (hi is None) or (worst[1] is not None and hi>worst[1]): worst=(lo,hi,D)
        print(k,'cases',ntot,'feasible',feas,'worst',None if worst is None else (worst[0],worst[1]))
        if worst: print('   ',worst[2])
