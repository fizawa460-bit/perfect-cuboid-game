# Separation audit: all pairs of zero-capturing locations (V/E/F) of the {3,8} tiling that can carry
# DIFFERENT classes (some vertex a of L1 and b of L2 with a!=b, a,b non-adjacent) must be > sum of radii.
# Same-type pairs are checked unconditionally. Also checks circle-inside-good-disk and Rouche displacements.
import numpy as np, math, sys
sys.path.insert(0,'.')
from geo import *   # reuses tiling group E (elements up to d<=4.2), l, Rc, rin, d, P, boost, rot
rg=float(sys.argv[1]) if len(sys.argv)>1 else 1.2
eps0=0.999*math.asinh(math.sin(pi/8)*math.sinh(rg))
rv,re_,rf=0.70,0.30,rg-Rc
# base cells: vertex O, vertex v2, third vertex of triangle (O,v2,w)
w=rot(pi/4)@boost(l)@O
def mid(a,b):
    # hyperbolic midpoint
    m=a+b; return m/math.sqrt(m@J@m)
def cen(a,b,c):
    m=a+b+c; return m/math.sqrt(m@J@m)
verts={}
def vid(p):
    k=tuple(np.round(p,5))
    if k not in verts: verts[k]=(len(verts),p)
    return verts[k][0]
base_tri=(O,v2,w)
faces=set(); edges=set()
for A in E:
    t=[A@x for x in base_tri]; ids=tuple(sorted(vid(x) for x in t))
    if max(d(O,x) for x in t)>5.0: continue
    faces.add(ids)
    for i,j in ((0,1),(1,2),(0,2)): edges.add(tuple(sorted((ids[i],ids[j]))))
V={i:p for (i,p) in verts.values()}
adj={i:set() for i in V}
for a,b in edges: adj[a].add(b); adj[b].add(a)
locs=[]
for i in V: locs.append(('V',(i,),V[i],rv))
for a,b in edges: locs.append(('E',(a,b),mid(V[a],V[b]),re_))
for f in faces: locs.append(('F',f,cen(*[V[i] for i in f]),rf))
print("rg=%.2f eps0=%.5f radii V %.3f E %.3f F %.4f ; #V %d #E %d #F %d"%(rg,eps0,rv,re_,rf,len(V),len(edges),len(faces)))
def diffpossible(A,B):
    return any(a!=b and b not in adj[a] for a in A for b in B)
# reference locations near origin: vertex O, edge (O,v2), face (O,v2,w)
o=vid(O); o2=vid(v2); ow=vid(w)
refs=[l_ for l_ in locs if (l_[0]=='V' and l_[1]==(o,)) or (l_[0]=='E' and set(l_[1])=={o,o2}) or (l_[0]=='F' and set(l_[1])=={o,o2,ow})]
worst={}
for L1 in refs:
    for L2 in locs:
        if L2 is L1 or (L2[0]==L1[0] and L2[1]==L1[1]): continue
        dist=d(L1[2],L2[2])
        if dist>4: continue
        same=L1[0]==L2[0]
        need=same or diffpossible(L1[1],L2[1])
        if not need: continue
        tag=(L1[0],L2[0],'same-type' if same else 'diff-class')
        slack=dist-(L1[3]+L2[3])
        if tag not in worst or slack<worst[tag][0]: worst[tag]=(slack,dist,L1[3]+L2[3])
for t,v in sorted(worst.items()): print("%-28s min dist %.4f  radii sum %.4f  slack %+.4f"%(str(t),v[1],v[2],v[0]))
def rotdisp(th,r): return 2*math.asinh(math.sin(th/2)*math.sinh(r))
print("face: disp %.4f (>eps0 %s), circle in good disk: Rc+rf=%.4f<=rg ; rf<rin %s"%(rotdisp(2*pi/3,rf),rotdisp(2*pi/3,rf)>eps0,Rc+rf,rf<rin))
print("edge: disp %.4f (>eps0 %s), l/2+re=%.4f<=rg %s"%(2*re_,2*re_>eps0,l/2+re_,l/2+re_<=rg))
print("vertex: disp(pi/4) %.4f (>eps0 %s), rv<l/2 %s ; LemmaZ 2rv=%.2f"%(rotdisp(pi/4,rv),rotdisp(pi/4,rv)>eps0,rv<l/2,2*rv))
print("C0' orbit step 2eps0=%.4f < 1.1284 : %s"%(2*eps0,2*eps0<math.acosh(math.cosh(l/2)**2)))
# Euclidean-Rouche (conservative) versions, for reference
def euc(r,th):
    rho=math.tanh(r/2); ch=2*rho*math.sin(th/2); lo,hi=0,2
    for _ in range(100):
        m=(lo+hi)/2; t=math.tanh(m/2); lo,hi=((m,hi) if t*(1-rho*rho)/(1-t*rho)<ch else (lo,m))
    return lo
print("Euclidean-Rouche thresholds: face %.4f edge %.4f vertex %.4f"%(euc(rf,2*pi/3),euc(re_,pi),euc(rv,pi/4)))
