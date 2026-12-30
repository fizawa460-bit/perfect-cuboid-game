# Crossed leaf configurations (Z1 on a leg-2 side Y, Z2 on a leg-1 side X): bound on label-matched
# coincidences by counting zeros of H_tau = f1 - tau o f2 (tau in V4), see fork2_leaf.md.
#  E1 = closed disk at Z1pt away from X, E2 = closed disk at Xpt away from Z1.
#  Z(E_i) = P_i - ord_i, P_i = p + (degrees of all other components in E_i), ord_i <= m_i <= e(partner side),
#  ord_i = 0 unless tau(gamma)=beta.  rest coincidences of type tau <= 2n - Z(E1) - Z(E2).
#  Each coincidence is of type tau for exactly 2 tau in V4.
import ast,sys,collections
def comps(c):
    s1,s2,edges,pairs,S,ns=c
    m=len(S); adj=collections.defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    return m,adj
def side_of(adj,start,block):
    seen={start,block};st=[start];out={start}
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y); out.add(y)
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
def degs(x):
    t,nm,e,d=x
    if t=='sh': return e
    return (e,0) if t=='u1' else (0,e)
def bound(c,p,r,row):
    s1,s2,edges,pairs,S,ns=c; m,adj=comps(c)
    i1=[i for i,x in enumerate(S) if x[0]=='sh' and x[1].split('/')[0]=='Z'][0]   # Z1 on leg-2 side
    i2=[i for i,x in enumerate(S) if x[0]=='sh' and x[1].split('/')[1]=='Z'][0]   # Z2 on leg-1 side
    P=path(adj,i1,i2)
    E1=[t for t in side_of(adj,i1,P[1]) if t<m]; E2=[t for t in side_of(adj,i2,P[-2]) if t<m]
    def Pval(E,i):
        tot=p
        for t in E:
            a,b=degs(S[t]); 
            if t==i: tot+= (b if i==i1 else a)
            else: tot+=a+b
        return tot
    P1=Pval(E1,i1); P2=Pval(E2,i2)
    rest=2*(p+r)-P1-P2
    m1=S[i1][2][1]; m2=S[i2][2][0]
    n=p+r; j=2*n+2 if row=='row6' else 2*n+1
    res={}
    # case same-label in Bbar: N=2, cE<=5 ; both outside Bbar: N<=1, cE<=6 ; otherwise N=0, cE<=6
    for case,N,cE in (('same',2,5),('out',1,6),('other',0,6)):
        rb=(4*rest+N*(m1+m2))//2
        res[case]=cE+cE+rb
    return j,res,(len(E1),len(E2),P1-p,P2-p,rest,m1,m2)
if __name__=='__main__':
    f=sys.argv[1]; row=sys.argv[2]; r=int(sys.argv[3]); ps=[int(x) for x in sys.argv[4].split(',')]
    cnt=collections.Counter()
    for line in open(f):
        if not line.startswith('(('): continue
        c=ast.literal_eval(line); S=c[4]
        z1=any(x[0]=='sh' and x[1].split('/')[0]=='Z' for x in S); z2=any(x[0]=='sh' and x[1].split('/')[1]=='Z' for x in S)
        if not(z1 and z2): continue
        for p in ps:
            j,res,info=bound(c,p,r,row)
            st=tuple((k,v,'<' if v<j else '>=') for k,v in sorted(res.items()))
            cnt[(p,j,info,st)]+=1
    for k,v in sorted(cnt.items()): print(v,k)
