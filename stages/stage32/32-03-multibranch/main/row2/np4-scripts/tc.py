# Tame-cell lemma filter: for each leg i, the hull path from any leg-i side to Z_i has no other leg-i node.
import ast,sys
from collections import defaultdict
def legnodes(S,i):
    res={}
    for idx,(t,nm,e,dg) in enumerate(S):
        if t=='sh':
            a,b=nm.split('/'); n=[a,b][i-1]
            res[idx]=n
        elif t=='u%d'%i: res[idx]=nm
    return res
def path(adj,a,b):
    prev={a:None};st=[a]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in prev: prev[y]=x; st.append(y)
    p=[];x=b
    while x is not None: p.append(x); x=prev[x]
    return p
def tc_ok(c):
    s1,s2,edges,pairs,S,ns=c
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    for i in (1,2):
        L=legnodes(S,i)
        z=[k for k,v in L.items() if v=='Z']
        if not z: continue
        z=z[0]
        for k,v in L.items():
            if v=='Z': continue
            pth=path(adj,z,k)
            if any(q in L for q in pth[1:-1]): return False
    return True
if __name__=='__main__':
    tot=ok=0; keep=[]
    for line in open(sys.argv[1]):
        if not line.startswith('(('): continue
        c=ast.literal_eval(line); tot+=1
        if tc_ok(c): ok+=1; keep.append(line)
    print(tot,ok)
    open(sys.argv[2],'w').writelines(keep)
