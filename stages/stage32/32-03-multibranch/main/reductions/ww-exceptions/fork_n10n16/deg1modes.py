# deg zeta = 1, main-main, N=id, all sides shared and adjacent to central room R0 (Lemma N survivors).
# Exact worst-case check with side modes: id (g1=g2), rc (g2=r_c g1, rho=-1), un (unrelated; label-changing allowed).
import itertools, sys
def tbound(mode,e1,e2,a1,a2,bcin):
    # a_j = inward local degree e0_j. returns max T_Y or None if mode impossible
    if mode in ('id','rc'):
        if e1!=e2 or a1!=a2: return None
        if mode=='id': return 0
        if not bcin: return None             # r_c must fix b_c; nontrivial V4 fixes only B-bar points
        e,a=e1,a1; c=2*e-1-a
        return 4*e-2*max(0,c-e//2-(e-a)//2)
    if e1==1 and e2==1: return None          # deg-1 shared sides are V4-related (Lemma V / H+O)
    m0 = min(a1,a2) if bcin else 0           # x0 is an r_c-solution when b_c in B-bar
    s1=(4*e1+1-(2*e1-1-a1)) if bcin else 2*e1+4
    s2=(4*e2+1-(2*e2-1-a2)) if bcin else 2*e2+4
    return min((3*(e1+e2)-m0)//2, s1, s2)
def check(row,p,r,sides,verbose=False):
    c0 = 2 if row=='row6' else 1
    K = 2*p+2*r-2
    worst=None
    for bcin in (True,False):
        a_opts=[ [(a1,a2) for a1 in (range(1,e1+1) if bcin else [1]) for a2 in (range(1,e2+1) if bcin else [1])] for e1,e2 in sides]
        for aa in itertools.product(*a_opts):
            for modes in itertools.product(('id','rc','un'),repeat=len(sides)):
                T=0; ok=True
                for (e1,e2),(a1,a2),m in zip(sides,aa,modes):
                    t=tbound(m,e1,e2,a1,a2,bcin)
                    if t is None: ok=False;break
                    T+=t
                if not ok: continue
                if row=='row34' and 'un' not in modes: continue   # h points need a label-changing side
                if bcin:
                    D=[sum(2*s[j]-1-a[j] for s,a in zip(sides,aa)) for j in (0,1)]
                    d=[p+sum(a[j] for a in aa) for j in (0,1)]
                else:
                    D=[sum(2*s[j]-2 for s in sides) for j in (0,1)]; d=[p,p]
                r0usable_sides = bcin and all(m=='rc' for m in modes)
                unside = 'un' in modes
                # failure placements (non-h): R0 gets (w1,w2), clean dirty dirs list of (w1,w2), rest at un sides
                nf = 2 if row=='row6' else 1
                for w1c in range(nf+1):
                  for w2c in range(nf+1):
                    if bcin and (d[0]-w1c-d[1]+w2c)%2: continue
                    if not bcin and (w1c or w2c): continue
                    rem1,rem2=nf-w1c,nf-w2c
                    # clean dirty directions: groups with equal parity
                    groups=[]
                    def gen(r1,r2,acc):
                        yield acc,r1,r2
                        for g1 in range(r1+1):
                            for g2 in range(r2+1):
                                if g1+g2>0 and (g1-g2)%2==0 and (not acc or (g1,g2)<=acc[-1]):
                                    yield from gen(r1-g1,r2-g2,acc+[(g1,g2)])
                    for acc,l1,l2 in gen(rem1,rem2,[]):
                        if (l1 or l2) and not unside: continue   # leftover failures must sit at un sides
                        ndir = 5 if bcin else 6
                        if len(acc)>ndir: continue
                        W=[sum((p-g[j])//2 for g in acc) for j in (0,1)]
                        usable = r0usable_sides and w1c==0 and w2c==0
                        if bcin and not usable:
                            kc=[(d[j]-(w1c,w2c)[j])//2 for j in (0,1)]
                        else: kc=[0,0]
                        E=max(K-D[j]-W[j]-kc[j] for j in (0,1))
                        E=min(E,(p-1)//2*(ndir-len(acc))+(min(d)//2 if usable else 0)) if False else E
                        slack=E-(T-c0)
                        if worst is None or slack<worst[0]:
                            worst=(slack,bcin,aa,modes,(w1c,w2c),acc,T,E)
    return worst
if __name__=='__main__':
    shapes=[[(1,1),(1,1),(1,1)],[(1,1),(2,2)],[(1,2),(2,1)],[(3,3)]]
    for row,p in (('row6',13),('row6',7),('row34',7),('row6',17),('row34',11)):
        print(row,'p=',p)
        for s in shapes:
            w=check(row,p,3,s)
            print('  ',s,'impossible (no un side)' if w is None else ('slack %d'%w[0]),'' if w is None else w[1:])
