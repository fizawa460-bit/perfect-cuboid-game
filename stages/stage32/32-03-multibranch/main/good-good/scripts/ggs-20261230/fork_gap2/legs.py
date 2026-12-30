# Legs with a right V4 factor: f = F∘q, q(z)=z^2+z^-2 (deck group V4std={z,-z,1/z,-1/z}),
# F of degree m, simply branched only over B, F(±2),F(∞) in B unramified.  n = 4m.
# Returns list of (Fdesc, O) where O = simple B-points of f (homogeneous normalized), |O| = 2n+4.
import numpy as np, itertools, cmath
INF=complex('inf')
B=[0j,INF,1+0j,-1+0j,1j,-1j]
def hom(z):
    v=np.array([1.0+0j,0j]) if z==INF else np.array([z,1.0+0j])
    return v/np.linalg.norm(v)
def toc(v):
    return INF if abs(v[1])<1e-14*abs(v[0]) else v[0]/v[1]
def mob_from3(p):  # matrix sending 0,inf,1 -> p0,p1,p2 (homog vectors)
    a=np.column_stack([p[0],p[1]]); ab=np.linalg.solve(a,p[2])
    return np.column_stack([ab[0]*p[0],ab[1]*p[1]])
def mob(xs,ys):
    X=mob_from3([hom(x) if not isinstance(x,np.ndarray) else x for x in xs])
    Y=mob_from3([hom(y) if not isinstance(y,np.ndarray) else y for y in ys])
    return Y@np.linalg.inv(X)
def apply(M,z):
    return toc(M@hom(z))
def Mtarget(b1,b2):  # Mobius sending b1->0, b2->inf, and some third B point ->1
    b3=[b for b in B if b!=b1 and b!=b2][0]
    return mob([b1,b2,b3],[0j,INF,1+0j])
def covers(m):
    """list of (F as python function preimage solver): returns for each cover the dict b-> list of simple preimages, crit list"""
    out=[]
    if m==2:
        for b1,b2 in itertools.combinations(B,2):
            M=Mtarget(b1,b2)
            pre={}
            for b in B:
                if b in (b1,b2): continue
                t=apply(M,b); s=cmath.sqrt(t); pre[b]=[s,-s]
            out.append(((b1,b2),pre))
    elif m==3:
        for vals in itertools.combinations(B,4):
            b1,b2,b3,b4=vals
            M=Mtarget(b1,b2)
            t3=apply(M,b3); t4=apply(M,b4); r=t3/t4
            # c(2-3c)^3 - r(1-2c)=0 ; expand (2-3c)^3 = 8-36c+54c^2-27c^3
            poly=np.array([-27,54,-36,8,0],dtype=complex)  # c*(2-3c)^3 coefficients high->low: -27c^4+54c^3-36c^2+8c
            poly=poly+np.array([0,0,0,2*r,-r])
            for c in np.roots(poly):
                if abs(1-2*c)<1e-9 or abs(2-3*c)<1e-9 or abs(c)<1e-9: continue
                d=c*(1-2*c)/(2-3*c)
                if abs(d)<1e-9 or abs(d-1)<1e-9: continue
                g=lambda w: w*w*(w-1)/(w-d)
                k=t3/g(c)
                pre={}
                ok=True
                for b in B:
                    if b in (b1,b2): continue
                    t=apply(M,b)
                    roots=np.roots([k,-k,-t,t*d])  # k w^3 - k w^2 - t w + t d
                    # remove double root if b is a crit value
                    if b in (b3,b4):
                        cc=c if b==b3 else (1-2*c)/(2-3*c)
                        roots=sorted(roots,key=lambda z:abs(z-cc))
                        if abs(roots[0]-cc)>1e-6 or abs(roots[1]-cc)>1e-6: ok=False
                        roots=roots[2:]
                    pre[b]=list(roots)
                pre[b1]=[1+0j]; pre[b2]=[complex(d)]
                if ok: out.append((vals,pre))
    return out
def q_pre(p):
    # z^4 - p z^2 + 1 = 0
    if p==INF: return None
    s=cmath.sqrt(p*p-4); res=[]
    for w2 in ((p+s)/2,(p-s)/2):
        r=cmath.sqrt(w2); res+= [r,-r]
    return res
def legs(m):
    L=[]
    for desc,pre in covers(m):
        simple=[(b,w) for b in pre for w in pre[b]]
        assert len(simple)==2*m+4, (len(simple),desc)
        for tri in itertools.combinations(range(len(simple)),3):
            lam=mob([simple[i][1] for i in tri],[2+0j,-2+0j,INF])
            P=[apply(lam,simple[i][1]) for i in range(len(simple)) if i not in tri]
            O=[];lab=[]
            bad=False
            for (b,_),p in zip([simple[i] for i in range(len(simple)) if i not in tri],P):
                zs=q_pre(p)
                if zs is None: bad=True;break
                O+=zs; lab+=[b]*4
            if bad: continue
            L.append(((desc,tri),np.array([hom(z) for z in O]),lab))
    return L
if __name__=='__main__':
    import sys
    m=int(sys.argv[1]); L=legs(m); print(m,len(L),L[0][1].shape)
