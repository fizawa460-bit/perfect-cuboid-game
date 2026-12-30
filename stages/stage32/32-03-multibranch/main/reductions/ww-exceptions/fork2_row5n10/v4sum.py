# V4-sum count for crossed configurations (Z1 sits on a leg-2 side of degree e2, Z2 on a leg-1 side of degree e1).
# Sum over tau in V4={z,-z,1/z,-1/z} of #zeros(f1 - tau f2) = 4*(d1+d2); each label-matched coincidence is a zero
# for exactly 2 taus  =>  sum of extras <= 4(d1+d2) - 2j.
# At a hull-leaf terminal where leg i is its main (local degree p, Moebius o Frob) and the other leg is a side of degree e:
#   per tau, zeros in the outward directions = p+e - [tau(gamma)=beta]*m  (m <= e local degree of the side at d0),
#   coincidences in outward directions <= #outward Bbar-directions of the main leg (<=6, or 5 if beta in Bbar),
#   each counted for 2 taus.  Worst case over beta in/out of Bbar:
#     beta in Bbar : 4(p+e) - 2m - 2*5
#     beta not in  : 4(p+e) - 1*m - 2*6   (at most one tau with tau(gamma)=beta)
import ast,sys,collections
def loc(p,e):
    return min(4*(p+e)-2*m-10 for m in range(1,e+1)) if False else min(min(4*(p+e)-2*m-10, 4*(p+e)-m-12) for m in range(1,e+1))
def main(f,ps,r,row):
    cnt=collections.Counter()
    for line in open(f):
        if not line.startswith('(('): continue
        c=ast.literal_eval(line); s1,s2,edges,pairs,S,ns=c
        z1=[i for i,x in enumerate(S) if x[0]=='sh' and x[1].split('/')[0]=='Z']
        z2=[i for i,x in enumerate(S) if x[0]=='sh' and x[1].split('/')[1]=='Z']
        if not(z1 and z2): continue
        i1,i2=z1[0],z2[0]
        leaf=S[i1][3]==1 and S[i2][3]==1
        e2=S[i1][2][1]; e1=S[i2][2][0]
        for p in ps:
            n=p+r
            if row in ('row5','row6'): d1=d2=n; j=2*n+2
            bound=4*(d1+d2)-2*j
            lb=loc(p,e2)+loc(p,e1)
            cnt[(p,leaf,'closed' if (leaf and lb>bound) else 'open',tuple(sorted(x[2] for x in S)),lb,bound)]+=1
    for k in sorted(cnt): print(k,cnt[k])
main(sys.argv[1],[int(x) for x in sys.argv[2].split(',')],int(sys.argv[3]),sys.argv[4])
