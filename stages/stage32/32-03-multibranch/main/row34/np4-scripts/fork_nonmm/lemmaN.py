# Lemma N (tame Riemann-Hurwitz on leg regions): for each leg i, the hull path from any leg-i side
# to Z_i contains no other leg-i component.
import ast,sys
from collections import defaultdict
def comps_of(S,i):
    # returns dict terminal-> component kind for leg i ('Z' or 'Y<e>') or None
    out={}
    for t,(typ,nm,e,dg) in enumerate(S):
        if typ=='sh':
            a,b=nm.split('/'); x=a if i==1 else b; ee=e[0] if i==1 else e[1]
            out[t]='Z' if x=='Z' else 'Y%d'%ee
        elif typ=='u%d'%i:
            out[t]='Z' if nm=='Z' else 'Y%d'%e
    return out
def path(adj,a,b):
    prev={a:None};st=[a]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in prev: prev[y]=x; st.append(y)
    P=[];x=b
    while x is not None: P.append(x); x=prev[x]
    return P[::-1]
def lemmaN_ok(c):
    s1,s2,edges,pairs,S,ns=c
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    for i in (1,2):
        C=comps_of(S,i)
        z=[t for t,k in C.items() if k=='Z'][0]
        for t,k in C.items():
            if k=='Z': continue
            P=path(adj,t,z)
            if any(q in C for q in P[1:-1]): return False
    return True
if __name__=='__main__':
    import collections
    tot=collections.Counter(); keep=[]
    for line in open(sys.argv[1]):
        if not line.startswith('(('): continue
        c=ast.literal_eval(line)
        mm=any(x[1]=='Z/Z' for x in c[4])
        ok=lemmaN_ok(c)
        tot[(('MM' if mm else 'nonMM'),ok)]+=1
        if ok: keep.append(line)
    print(dict(tot))
    open(sys.argv[2],'w').writelines(keep)
