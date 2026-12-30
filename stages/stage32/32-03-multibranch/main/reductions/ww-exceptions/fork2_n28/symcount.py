import sys,ast,collections
_s={}; exec(open('shapes.py').read().split("sym=sys.argv")[0].replace("import sys,ast",""),_s)
canon_tree=_s['canon_tree']; swap_lab=_s['swap_lab']
def kind(nm,e): return 'Z' if nm=='Z' else 'Y%d'%e
f=sys.argv[1]; sym=sys.argv[2]=='sym'
cnt=collections.Counter(); keep={}
for line in open(f):
    if not line.startswith("('"): continue
    v,s1,s2,edges,S,ns=ast.literal_eval(line)
    m=len(S); N=m+ns; lab={}
    for i,(t,nm,e,dg) in enumerate(S):
        if t=='sh': a,b=nm.split('/'); lab[i]='sh:%s:%s'%(kind(a,e[0]),kind(b,e[1]))
        else: lab[i]='%s:%s'%(t,kind(nm,e))
    for i in range(m,N): lab[i]='St'
    k=canon_tree(N,edges,lab)+'|'+str(s1)+str(s2)
    if sym:
        lab2={i:swap_lab(x) for i,x in lab.items()}
        k=min(k,canon_tree(N,edges,lab2)+'|'+str(s2)+str(s1))
    vv=v
    if sym and v.startswith('leaf'): vv='leaf'
    if (vv,k) not in keep: keep[(vv,k)]=line; cnt[vv]+=1
print(dict(cnt))
if len(sys.argv)>3:
    open(sys.argv[3],'w').writelines(keep.values())
