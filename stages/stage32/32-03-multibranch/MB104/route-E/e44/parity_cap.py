# E44 §6: parity-capacity lemma. For delta=2, s=sigma_chi0 (h4), B_s=0:
#  chi'-match points per pair (x1,x2) in B_chi'^2: <=2 ; chi0-match per pair in B_chi0^2: <=4.
#  fixed points of involution over x: o_{i,x} = n_i mod 2.
#  chi',chi'': all odd points are match points. chi0: o_{i,x} = rowsum + omega_i(x).
import itertools
def best(n1,n2,m1,m2):
    # max of chi' part
    def maxN(cap, w1, w2):
        b=-1
        for N in itertools.product(range(cap+1), repeat=4):
            r=(N[0]+N[1]+w1[0], N[2]+N[3]+w1[1]); c=(N[0]+N[2]+w2[0], N[1]+N[3]+w2[1])
            if all(x%2==n1%2 for x in r) and all(x%2==n2%2 for x in c): b=max(b,sum(N))
        return b
    np_=maxN(2,(0,0),(0,0))
    m0=max(maxN(4,(u,m1-u),(v,m2-v)) for u in range(m1+1) for v in range(m2+1))
    return np_, m0, 2*np_+m0
rows=[]
for a in range(9,16):
    for (n1,n2,m1,m2,j) in [(a,a,2,2,2*a+2),(a,a+1,1,3,2*a+3)]:
        if max(n1,n2)<=9: continue
        if j>32: continue
        npm,m0,jmax=best(n1,n2,m1,m2)
        print((n1,n2), "type",(m1,m2),"j needed",j,"max chi'",npm,"max chi0",m0,"max j",jmax, "SURVIVES" if j<=jmax else "ELIMINATED")
