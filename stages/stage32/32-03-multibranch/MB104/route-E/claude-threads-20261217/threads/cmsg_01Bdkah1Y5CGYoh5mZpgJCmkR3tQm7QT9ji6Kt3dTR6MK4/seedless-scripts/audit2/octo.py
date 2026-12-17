# Independent Gamma0 test: fold {3,8} to octahedron {3,4}; gamma in Gamma0 iff folded walk returns to same directed edge.
import itertools
V=[(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)]
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def neg(a): return tuple(-x for x in a)
LINK={}
for v in V:
    b=[u for u in V if sum(x*y for x,y in zip(u,v))==0][0]
    c=cross(v,b)   # ccw seen from outside
    LINK[v]=[b,c,neg(b),neg(c)]
def turn(a,b,j):
    lk=LINK[b]; i=lk.index(a); return (b,lk[(i+j)%4])
def closes(js,start=((1,0,0),(0,0,1))):
    e=start
    for j in js: e=turn(e[0],e[1],j)
    return e==start
def canon(js):
    L=len(js); r=[tuple(js[i:]+js[:i]) for i in range(L)]; rr=js[::-1]; r+=[tuple(rr[i:]+rr[:i]) for i in range(L)]
    return min(r)
