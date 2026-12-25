# G5-42/43 test: action of the Veech group of the regular octagon (Bolza) on legs.
# Conventions (derived in TEST-T1.md):
#  * finite branch points B_fin = {-1,-i,0,i,1}; infinity is the 6th point.
#  * projection frame rotated by ALPHA: proj(x)=Re(e^{-i ALPHA} x), height(x)=Im(e^{-i ALPHA} x).
#    Position order (left->right): -1, -i, 0, i, 1  (positions 0..4).
#  * base point at height -infinity; gamma_k = vertical stem from below to p_k, small ccw circle.
#  * permutations act on the right; mul(a,b) = "a then b"; path order = left factor first.
#  * big ccw loop = gamma_5 gamma_4 ... gamma_1 (gamma_5 first); g_inf = (g5 g4 g3 g2 g1)^{-1}.
#  * ccw exchange of positions k,k+1 (left point passes below):
#        (g_k, g_{k+1}) -> (g_k^{-1} g_{k+1} g_k , g_k)
#    cw exchange: (g_k,g_{k+1}) -> (g_{k+1}, g_{k+1} g_k g_{k+1}^{-1})
import cmath, math, sys, itertools, random
ALPHA=0.1
ROT=cmath.exp(-1j*ALPHA)
def proj(x): return (x*ROT).real
def hgt(x): return (x*ROT).imag

# ---------- braid word from a motion ----------
def motion_word(paths, nsteps=20000):
    """paths: list of functions t->position (t in [0,1]) for the 5 points, listed in initial position order.
    Returns braid word [(k,+1 ccw / -1 cw)], and final label order (which initial point sits at each position)."""
    lab=list(range(len(paths)))   # lab[pos] = index of point at that position
    word=[]
    prev=[p(0.0) for p in paths]
    order=sorted(range(len(paths)),key=lambda i:proj(prev[i]))
    assert order==lab, order
    for s in range(1,nsteps+1):
        t=s/nsteps
        cur=[p(t) for p in paths]
        neworder=sorted(range(len(paths)),key=lambda i:proj(cur[i]))
        # bubble from old order to new order, one adjacent swap at a time
        o=list(order)
        target={pt:i for i,pt in enumerate(neworder)}
        changed=True
        while changed:
            changed=False
            for k in range(len(o)-1):
                if target[o[k]]>target[o[k+1]]:
                    a,b=o[k],o[k+1]  # a was left, b right
                    # heights at crossing (average of prev and cur)
                    ha=(hgt(prev[a])+hgt(cur[a]))/2; hb=(hgt(prev[b])+hgt(cur[b]))/2
                    if abs(ha-hb)<1e-6: raise Exception('near collision in projection at t=%g'%t)
                    word.append((k, +1 if ha<hb else -1))
                    o[k],o[k+1]=b,a; changed=True
        order=o; prev=cur
    return word, order

def lin(a,b): return lambda t: a+(b-a)*t
def polyline(pts):
    L=[0.0]
    for u,w in zip(pts[:-1],pts[1:]): L.append(L[-1]+abs(w-u))
    tot=L[-1]
    def f(t):
        s=t*tot
        lo,hi=0,len(L)-1
        while hi-lo>1:
            m=(lo+hi)//2
            if L[m]<=s: lo=m
            else: hi=m
        seg=L[hi]-L[lo]
        u=(s-L[lo])/seg if seg>0 else 0
        return pts[lo]+(pts[hi]-pts[lo])*u
    return f
def offset_path(arc, d):
    """arc: list of points; returns polyline offset by d to the RIGHT of travel direction, endpoints kept."""
    out=[arc[0]]
    n=len(arc)
    for i in range(1,n-1):
        v=arc[i+1]-arc[i-1]; v/=abs(v)
        out.append(arc[i]+d*(-1j)*v)
    out.append(arc[-1])
    return out
def halftwist_paths(arc,d=0.04):
    """ccw half twist along arc (list of points from a to b): each endpoint travels along its own right side."""
    fa=polyline(offset_path(arc,d))
    rb=list(reversed(arc))
    fb=polyline(offset_path(rb,d))
    return fa,fb

# ---------- arcs from the flat structure (traced; see traj.py) ----------
sys.path.insert(0,__file__.rsplit('/',1)[0])
from traj import trace
def arc_of(a,phi,sgn=1,keep=400):
    pts,end=trace(a,phi,sgn=sgn)
    step=max(1,len(pts)//keep)
    arc=pts[::step]
    arc[0]=a; arc[-1]=end
    return arc

POS=[-1,-1j,0,1j,1]           # initial points at positions 0..4
NAME=['-1','-i','0','i','1']

def build_words():
    # r: x -> e^{i theta} x, theta: 0 -> pi/2
    rpaths=[(lambda x0:(lambda t: x0*cmath.exp(1j*math.pi/2*t)))(x0) for x0 in POS]
    wr,ordr=motion_word(rpaths)
    # P = H(0,-1)^2 * H(i,-i):  full ccw twist on segment [-1,0], ccw half twist on traced arc i->-i
    arc_c2=arc_of(1j,0.0)          # i -> -i, crosses R at ~0.66
    arc_c1=arc_of(-1,0.0)          # -1 -> 0 along the real segment
    # stage 1: full twist of -1 and 0: two successive half twists along [-1,0]
    def ht_stage(arc, idx_a, idx_b, base):
        fa,fb=halftwist_paths(arc)
        P=[]
        for i,x0 in enumerate(base):
            if i==idx_a: P.append(fa)
            elif i==idx_b: P.append(fb)
            else: P.append((lambda c:(lambda t:c))(x0))
        return P
    words=[]
    cur=list(POS)
    # half twist 1 on [-1,0]
    w1,o1=motion_word(ht_stage(arc_c1,0,2,cur)); words+=w1
    cur2=[cur[i] for i in o1]   # points sitting at positions now (same set)
    # after exchange, the point at the position of -1 is the old 0 point etc; geometric positions same set
    w2,o2=motion_word(ht_stage(arc_c1,0,2,[POS[i] for i in range(5)])); words+=w2
    # half twist on i -> -i  (positions 3 and 1)
    w3,o3=motion_word(ht_stage(arc_c2,3,1,list(POS))); words+=w3
    return wr,words,(arc_c1,arc_c2)

def build_Q():
    # second cusp, direction 5pi/8: cylinders around {1,i} (arc wraps around 0) and {-1,-i}; equal moduli
    a1=arc_of(1,5*math.pi/8)      # 1 -> i
    a2=arc_of(-1,5*math.pi/8)     # -1 -> -i
    def stage(arc,ia,ib):
        fa,fb=halftwist_paths(arc,d=0.03)
        P=[]
        for i,x0 in enumerate(POS):
            if i==ia: P.append(fa)
            elif i==ib: P.append(fb)
            else: P.append((lambda c:(lambda t:c))(x0))
        return P
    w=[]
    wa,_=motion_word(stage(a1,4,3)); w+=wa
    wb,_=motion_word(stage(a2,0,1)); w+=wb
    return w,(a1,a2)

# ---------- loop words (for core-curve monodromy) ----------
def loop_word(poly):
    """closed polyline (list of points, first==last). Cuts = upward vertical rays (in rotated frame) from each p_k.
    crossing a cut right->left = gamma_k, left->right = gamma_k^{-1}. Returns word in path order."""
    w=[]
    for u,v in zip(poly[:-1],poly[1:]):
        # subdivide
        n=max(1,int(abs(v-u)/0.002))
        for s in range(n):
            a=u+(v-u)*s/n; b=u+(v-u)*(s+1)/n
            for k,pk in enumerate(POS):
                pa,pb=proj(a)-proj(pk),proj(b)-proj(pk)
                if (pa<0)!=(pb<0):
                    # height of crossing
                    tt=pa/(pa-pb); hc=hgt(a)+(hgt(b)-hgt(a))*tt
                    if hc>hgt(pk):
                        w.append((k, +1 if pa>0 else -1))
    return w
def around_arc(arc,d=0.03):
    """closed loop around a thin neighbourhood of arc (ccw)."""
    right=offset_path(arc,d)
    left=offset_path(list(reversed(arc)),d)
    # cap ends with small semicircles
    def cap(c,frm,to):
        a0=cmath.phase(frm-c); a1=cmath.phase(to-c)
        while a1<a0: a1+=2*math.pi
        return [c+d*cmath.exp(1j*(a0+(a1-a0)*s/20)) for s in range(21)]
    # replace endpoints by points at distance d
    R=right[1:-1]; L=left[1:-1]
    loop=R+cap(arc[-1],R[-1],L[0])+L+cap(arc[0],L[-1],R[0])
    loop.append(loop[0])
    return loop

if __name__=='__main__':
    wr,wp,arcs=build_words()
    print('r word',wr)
    print('P word',wp)
    wq,arcsq=build_Q()
    print('Q word',wq)
    for nm,arc in [('C1',arcs[0]),('C2',arcs[1]),('Da',arcsq[0]),('Db',arcsq[1])]:
        print(nm,'loop word',loop_word(around_arc(arc)))
