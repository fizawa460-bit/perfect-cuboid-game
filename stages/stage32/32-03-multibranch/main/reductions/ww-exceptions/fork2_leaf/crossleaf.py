# Row 5, crossed configurations (Z1 on a leg-2 side, Z2 on a leg-1 side) that the leaf lemma
# does not close at small p. Capacity bound on label-matched coincidences:
#  outer directions of each terminal: <= 1 coincidence per outer Bbar-direction (one leg is a side
#  there; by Lemma N its outer rooms have local degree <=2, so <=1 simple point), and the number of
#  outer Bbar-directions is 6 - [room value in Bbar] (main: Moebius o Frob; deg-1 side: Moebius) or,
#  for a side of degree e on both legs, min(2e_1+4, 2e_2+4) - [room value in Bbar].
#  hull rooms: zeros of h = f1 - tau f2 in the room = sum over ends of ord (main end: min(p,m)=m<=e;
#  shared side end: <= e1+e2 by counting poles); 0 if the room value is not in Bbar.
import ast,sys,collections
def rooms(c):
    s1,s2,edges,pairs,S,ns=c; m=len(S)
    adj=collections.defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    seen=set(); out=[]
    # components of hull minus terminals: start from each edge incident to a terminal
    for t in range(m):
        for nb in adj[t]:
            key=None
            if nb<m:
                k=tuple(sorted((t,nb)))
                if ('e',k) in seen: continue
                seen.add(('e',k)); out.append([t,nb]); continue
            if nb in seen: continue
            comp={nb};st=[nb];ends=set()
            while st:
                x=st.pop()
                for y in adj[x]:
                    if y<m: ends.add(y)
                    elif y not in comp: comp.add(y); st.append(y)
            seen|=comp; out.append(sorted(ends))
    return out
def bound(c,p):
    s1,s2,edges,pairs,S,ns=c
    best=0
    for inB in (True,False):
        tot=0
        for t,nm,e,d in S:
            a,b=nm.split('/')
            if a=='Z' or b=='Z': base=6
            else: base=min(2*e[0]+4,2*e[1]+4,6) if False else min(2*e[0]+4,2*e[1]+4)
            # outer B-directions available: at most 6 for a main (Frobenius bijection on directions)
            if a=='Z' or b=='Z': base=6
            tot+=base-(d if inB else 0)
        for R in rooms(c):
            if not inB: continue
            for x in R:
                t,nm,e,d=S[x]; a,b=nm.split('/')
                if a=='Z': tot+=e[1]
                elif b=='Z': tot+=e[0]
                else: tot+=e[0]+e[1]
        best=max(best,tot)
    return best
if __name__=='__main__':
    f=sys.argv[1]; ps=[int(x) for x in sys.argv[2].split(',')]; r=int(sys.argv[3])
    cnt=collections.Counter()
    for line in open(f):
        if not line.startswith('(('): continue
        c=ast.literal_eval(line); S=c[4]
        z1=any(x[0]=='sh' and x[1].split('/')[0]=='Z' for x in S)
        z2=any(x[0]=='sh' and x[1].split('/')[1]=='Z' for x in S)
        if not(z1 and z2): continue
        assert all(x[0]=='sh' for x in S)
        for p in ps:
            need=2*(p+r)+2
            b=bound(c,p)
            cnt[(p,'closed' if b<need else 'open', tuple(sorted(x[2] for x in S)))]+=1
    for k in sorted(cnt): print(k,cnt[k])
