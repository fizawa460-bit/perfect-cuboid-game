# {3,8} tiling, Delta(2,3,8) action, fold to octahedron (S4); Gamma0 = kernel.
import numpy as np, math, collections
a=math.pi/4
LMIN=math.acosh((math.cos(a)+math.cos(a)**2)/math.sin(a)**2)
def boost(r):
    c,s=math.cosh(r),math.sinh(r); return np.array([[c,s,0],[s,c,0],[0,0,1.]])
def rot(t):
    c,s=math.cos(t),math.sin(t); return np.array([[1,0,0],[0,c,-s],[0,s,c]],dtype=float)
R=rot(a); B=boost(LMIN); R1=B@R@np.linalg.inv(B)   # rot about o, rot about u0 (u0 = B o)
# octahedron images: R -> right-hand pi/2 about e3 ; R1 -> right-hand pi/2 about e1
def orot(axis):
    M=np.zeros((3,3),dtype=int)
    if axis==2: M=np.array([[0,-1,0],[1,0,0],[0,0,1]])
    if axis==0: M=np.array([[1,0,0],[0,0,-1],[0,1,0]])
    return M
OR=orot(2); OR1=orot(0)
o=np.array([1.,0,0])
def key(v): return tuple(np.round(v,5))
def build(D):
    """BFS over group elements g with d(o,g o)<=D. returns list of (M,O)."""
    p2=np.array([math.cosh(.2),math.sinh(.2)*math.cos(.3),math.sinh(.2)*math.sin(.3)])
    def gkey(M): return key(M@o)+key(M@p2)
    start=(np.eye(3),np.eye(3,dtype=int))
    seen={gkey(start[0]):start}; fr=[start]; bad=0
    gens=[(R,OR),(R1,OR1)]
    while fr:
        nf=[]
        for M,O in fr:
            for G,OG in gens:
                N=M@G; ON=O@OG
                if (N@o)[0]>math.cosh(D)+1e-9: continue
                k=gkey(N)
                if k in seen:
                    if not np.array_equal(seen[k][1],ON): bad+=1
                    continue
                seen[k]=(N,ON); nf.append((N,ON))
        fr=nf
    return list(seen.values()),bad
if __name__=="__main__":
    els,bad=build(6.0)
    print("elements",len(els),"inconsistent",bad)
