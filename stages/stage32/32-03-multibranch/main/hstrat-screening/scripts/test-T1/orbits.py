# Orbits of the Veech group <r,P> on legs; invariants of each component Y_j -> W_8.
import sys, pickle
from fractions import Fraction as Fr
from collections import Counter, defaultdict
p=int(sys.argv[1]); n=p
D=pickle.load(open('/home/user/legs_%d.pkl'%p,'rb'))
L,arrof,R,P,Q,Qg,loops=D['L'],D['arrof'],D['R'],D['P'],D['Q'],D['Qgeom'],D['loops']
N=len(L)
def mul(a,b): return tuple(b[a[i]] for i in range(n))
def inv(a):
    r=[0]*n
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def cyc(a):
    seen=set();c=[]
    for i in range(len(a)):
        if i in seen: continue
        j=i;l=0
        while j not in seen: seen.add(j);j=a[j];l+=1
        c.append(l)
    return c
# checks
R4=list(range(N))
for _ in range(4): R4=[R[x] for x in R4]
print('r^4 = id on legs:',R4==list(range(N)))
print('cycle type Q=rP^-1 vs Q from 5pi/8 cylinders equal:',sorted(cyc(Q))==sorted(cyc(Qg)))
def loopperm(t,w):
    g=tuple(range(n))
    for (k,e) in w: g=mul(g, t[k] if e>0 else inv(t[k]))
    return g
def v_of(t):
    vh=sum(Fr(2,l) for l in cyc(loopperm(t,loops['C1'])))+sum(Fr(1,l) for l in cyc(loopperm(t,loops['C2'])))
    vd=sum(Fr(1,l) for l in cyc(loopperm(t,loops['Da'])))+sum(Fr(1,l) for l in cyc(loopperm(t,loops['Db'])))
    return vh,vd
# orbits
comp=[-1]*N; orbs=[]
for s in range(N):
    if comp[s]>=0: continue
    o=[s]; comp[s]=len(orbs); q=0
    while q<len(o):
        x=o[q];q+=1
        for y in (R[x],P[x]):
            if comp[y]<0: comp[y]=len(orbs); o.append(y)
    orbs.append(o)
def restr_cyc(perm,o):
    S=set(o); seen=set(); c=[]
    for x in o:
        if x in seen: continue
        j=x;l=0
        while j not in seen: seen.add(j); j=perm[j]; l+=1
        c.append(l)
    return Counter(c)
rows=[]
for j,o in enumerate(orbs):
    d=len(o)
    cr,cp,cq=restr_cyc(R,o),restr_cyc(P,o),restr_cyc(Q,o)
    # orbifold Riemann-Hurwitz over W8 = P^1 with points b (order 4), cusp_h, cusp_d
    nr=sum(cr.values()); np_=sum(cp.values()); nq=sum(cq.values())
    twog2=-2*d+(d-nr)+(d-np_)+(d-nq)
    vh=Fr(0); vd=Fr(0)
    for x in o:
        a,b=v_of(L[x]); vh+=a; vd+=b
    Lam=Fr(2*p,9)+Fr(2,9*d)*(vh+vd)
    tc=Counter(''.join(map(str,arrof[x])) for x in o)
    rows.append((d,dict(sorted(tc.items())),dict(sorted(cr.items())),dict(sorted(cp.items())),dict(sorted(cq.items())),twog2//2+1,Lam,vh/d,vd/d))
rows.sort(key=lambda r:(-r[0],str(r[1])))
print('p=%d legs %d, components (Veech orbits) %d'%(p,N,len(orbs)))
for r in rows:
    print('deg %d | genus %d | Lambda %s (=%.5f) | <vh>=%s <vd>=%s'%(r[0],r[5],r[6],float(r[6]),r[7],r[8]))
    print('    r-cycles(b) %s | P-cycles(cusp_h) %s | Q-cycles(cusp_d) %s'%(r[2],r[3],r[4]))
    print('    types %s'%r[1])
pickle.dump(dict(comp=comp,orbs=orbs,rows=rows),open('/home/user/orb_%d.pkl'%p,'wb'))
