import sys,ast
from collections import Counter,defaultdict
def canon_tree(N,edges,lab):
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    # find center(s)
    deg={i:len(adj[i]) for i in range(N)}
    leaves=[i for i in range(N) if deg[i]<=1]; rem=N; d=dict(deg); removed=set()
    while rem>2:
        nl=[]
        for l in leaves:
            removed.add(l); rem-=1
            for y in adj[l]:
                if y not in removed:
                    d[y]-=1
                    if d[y]==1: nl.append(y)
        leaves=nl
    centers=[i for i in range(N) if i not in removed]
    def enc(x,par):
        return '('+lab[x]+''.join(sorted(enc(y,x) for y in adj[x] if y!=par))+')'
    if len(centers)==1: return enc(centers[0],-1)
    a,b=centers
    return min(enc(a,b)+enc(b,a),enc(b,a)+enc(a,b))
def swap_lab(l):
    if l.startswith('sh'):
        _,x,y=l.split(':'); return 'sh:'+y+':'+x
    if l.startswith('u1'): return 'u2'+l[2:]
    if l.startswith('u2'): return 'u1'+l[2:]
    return l
sym=sys.argv[2]=='sym'
shapes=Counter(); ex={}
for line in open(sys.argv[1]):
    if not line.startswith('(('): continue
    c=ast.literal_eval(line)
    s1,s2,edges,pairs,S,ns=c
    m=len(S); N=m+ns
    def kind(nm,e): return 'Z' if nm=='Z' else 'Y%d'%e
    lab={}
    for i,(t,nm,e,dg) in enumerate(S):
        if t=='sh':
            a,b=nm.split('/'); lab[i]='sh:%s:%s'%(kind(a,e[0]),kind(b,e[1]))
        else: lab[i]='%s:%s'%(t,kind(nm,e))
    for i in range(m,N): lab[i]='St'
    k1=canon_tree(N,edges,lab)+'|'+str(tuple(s1))+str(tuple(s2))
    if sym:
        lab2={i:swap_lab(v) for i,v in lab.items()}
        k2=canon_tree(N,edges,lab2)+'|'+str(tuple(s2))+str(tuple(s1))
        k1=min(k1,k2)
    shapes[k1]+=1
    ex.setdefault(k1,c)
print(len(shapes))
mm=[k for k in shapes if 'sh:Z:Z' in k]
print('MM shapes',len(mm),'nonMM shapes',len(shapes)-len(mm))
import pickle; pickle.dump((shapes,ex),open(sys.argv[1]+'.shapes.pkl','wb'))
