# Refined worst-case check, deg zeta = 1 (single central room R0 with holes at the shared sides), N = id.
# Side modes (b_c in B-bar; the b_c not in B-bar case is handled separately below):
#   (1,1): rc (M != id, T<=4, hole ok) | id (T=0, no hole)
#   (e,e), e>=2: id (T=0, no hole) | rc (g2=r_c g1, rho=-1, hole ok) | un0 (no Omega in the disk) | un1 (>=1 Omega in the disk)
#   (e1!=e2): un1 with >= |s1-s2| Omega in the disk (H'')
# un0 facts (Lemma H in the disk + intersection count of g2 = R g1, R in V4):
#   (2,2): a1=a2=1, rho != 1 (hole ok), T<=4.
#   (3,3): a1=a2 in {1,2}; a=2 forces rho != 1; a=1 allows rho = 1 (no hole).  T <= 8.
import itertools
def s_of(e,a): return 2*e+2+a           # simple non-inward B-bar directions of a side reduction (b_c in B-bar)
def T_un(e1,e2,a1,a2): return min((3*(e1+e2)-min(a1,a2))//2, s_of(e1,a1), s_of(e2,a2))
def T_rc(e,a):
    c=2*e-1-a
    return 4*e-2*max(0,c-e//2-(e-a)//2)
def side_modes(e1,e2):
    out=[]  # (mode, a1, a2, T, hole, minOmega)
    if (e1,e2)==(1,1):
        out+= [('rc',1,1,4,True,0),('id',1,1,0,False,0)]
        return out
    for a1 in range(1,e1+1):
        for a2 in range(1,e2+1):
            d=abs(s_of(e1,a1)-s_of(e2,a2))
            if e1==e2 and a1==a2:
                out.append(('id',a1,a2,0,False,0))
                c=2*e1-1-a1; qmax=e1//2+(e1-a1)//2
                for q in range(0,min(c,qmax)+1):
                    out.append(('rc',a1,a2,4*e1-2*(c-q),True,0,2*q))
            out.append(('un1',a1,a2,T_un(e1,e2,a1,a2),False,max(1,d)))
    if (e1,e2)==(2,2): out.append(('un0',1,1,4,True,0))
    if (e1,e2)==(3,3):
        out.append(('un0',2,2,8,True,0)); out.append(('un0r',1,1,8,False,0))
    return out
def check(row,p,sides,log=False):
    r=sum(e1 for e1,_ in sides); K=2*p+2*r-2; c0=2 if row=='row6' else 1
    worst=None
    for ms in itertools.product(*[side_modes(*s) for s in sides]):
        T=sum(m[3] for m in ms); XB=sum(m[6] if len(m)>6 else 0 for m in ms)
        if row=='row34' and not any(m[0].startswith('un') for m in ms): continue
        D=[sum(2*e[j]-1-m[1+j] for e,m in zip(sides,ms)) for j in (0,1)]
        d=[p+sum(m[1+j] for m in ms) for j in (0,1)]
        holes=all(m[4] for m in ms)
        minOm=sum(m[5] for m in ms)
        unsides=[i for i,m in enumerate(ms) if m[0].startswith('un')]
        if row=='row6':
            # 4 failures (2 per leg).  Place: R0 (w1c,w2c), clean dirty dirs, side disks (>= minOm there, only in un sides)
            for w1c in range(3):
              for w2c in range(3):
                if (d[0]-w1c-d[1]+w2c)%2: continue
                for nside in range(minOm,5):
                    if nside and not unsides: continue
                    if any(m[0]=='un0' or m[0]=='un0r' or m[0]=='un0g' for m in ms) and False: pass
                    rest=4-w1c-w2c-nside
                    if rest<0: continue
                    # dirty clean dirs: each needs >=2 failures with equal parity per leg; worst = as many as possible with (1,1)
                    for ndir in range(0,rest//2+1):
                        if ndir>5: continue
                        if rest-2*ndir and False: pass
                        # leftover failures (rest-2*ndir) must also go somewhere: extra in dirs/R0/sides -> allow (only helps)
                        W=ndir*((p-1)//2)
                        usable=holes and w1c==0 and w2c==0
                        kc=[0,0] if usable else [(d[j]-(w1c,w2c)[j])//2 for j in (0,1)]
                        E=max(K-D[j]-W-kc[j] for j in (0,1))+XB
                        sl=E-(T-c0)
                        if worst is None or sl<worst[0]: worst=(sl,[m[0]+str(m[1:3]) for m in ms],(w1c,w2c),nside,ndir,T,E)
        else:
            # rows 3/4: u (leg1), w (leg2), h1,h2 (in un-side disks, 2 labels each for H'')
            if not unsides: continue
            # h's in un disks; label count in disks: 4 from h's, +1 for each of u,w placed in a disk
            for uw in ('dir','R0u','R0w','R0uw','side_u','side_w','side_uw','side_u_R0w','side_w_R0u'):
                lab_in_disks=4+uw.count('side_')+ (1 if uw=='side_uw' else 0)
                if lab_in_disks<minOm: continue
                inR0=[('u' in uw.split('_')[-1] and 'R0' in uw), ('w' in uw.split('_')[-1] and 'R0' in uw)]
                w1c=1 if uw in ('R0u','R0uw','side_w_R0u') else 0
                w2c=1 if uw in ('R0w','R0uw','side_u_R0w') else 0
                if (d[0]-w1c-d[1]+w2c)%2: continue
                ndir=1 if uw=='dir' else 0
                W=ndir*((p-1)//2)
                usable=holes and w1c==0 and w2c==0
                kc=[0,0] if usable else [(d[j]-(w1c,w2c)[j])//2 for j in (0,1)]
                E=max(K-D[j]-W-kc[j] for j in (0,1))+XB
                # T at un sides reduced by the h's (and u/w) sitting there: put all h in one un side (worst: biggest T elsewhere)
                Tadj=T
                if len(unsides)==1:
                    i=unsides[0]; e=sides[i]; m=ms[i]
                    om1=2+(1 if 'side_u' in uw or uw=='side_uw' else 0); om2=2+(1 if 'side_w' in uw or uw=='side_uw' else 0)
                    tY=min(m[3], s_of(e[0],m[1])-om1, s_of(e[1],m[2])-om2)
                    Tadj=T-m[3]+tY
                sl=E-(Tadj-c0)
                if worst is None or sl<worst[0]: worst=(sl,[m[0]+str(m[1:3]) for m in ms],uw,Tadj,E)
    return worst
if __name__=='__main__':
    shapes=[[(1,1),(1,1),(1,1)],[(1,1),(2,2)],[(1,2),(2,1)],[(3,3)]]
    for row,p in (('row6',7),('row6',13),('row34',7)):
        print(row,'p=',p)
        for s in shapes:
            print('  ',s,check(row,p,s))
