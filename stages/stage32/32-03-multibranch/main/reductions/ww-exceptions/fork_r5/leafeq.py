# Leaf configurations at p = 4r+3 (equality case of the leaf lemma), r=5, p=23.
# Leaf: main Z_j of leg j sits (as a hull leaf) on a side Y of the other leg, degree e.
# Equality forces: (a) every side of leg j has degree 1 (a side of degree e' puts >= e'-1 double points of leg j
#   in rooms not facing Z_j (Lemma N), outside the 5 clean directions); (b) exactly 2 failures of leg j in Z_j's clean
#   directions; (c) other leg has >= 2e-2 failures at Y (unramified B-bar directions of its reduction at Y, other than d0,
#   number >= 2e+3, and can coincide only in the 5 clean B-bar directions). Remaining failure budget must cover the
#   deficits 4-deg of the other unshared points of each leg.
import ast,sys,collections
row=sys.argv[1]; f=sys.argv[2]
if row=='row6': D={1:2,2:2}; TOT=4
elif row=='row34': D={1:3,2:3}; TOT=4
else: D={1:1,2:3}; TOT=4
cnt=collections.Counter(); keep=[]
for line in open(f):
    v,s1,s2,edges,S,ns=ast.literal_eval(line)
    if not v.startswith('leaf'): continue
    m=len(S)
    # find leaf main(s)
    leafs=[]
    for i,x in enumerate(S):
        if x[0]=='sh' and x[3]==1:
            a,b=x[1].split('/')
            if (a=='Z')!=(b=='Z'):
                j=1 if a=='Z' else 2
                e=x[2][1] if j==1 else x[2][0]
                leafs.append((j,e,i))
    closed=False; why=''
    for j,e,i in leafs:
        o=3-j
        sj=s1 if j==1 else s2
        if row=='row2' and j==1: closed=True; why='row2 leafZ1 closes p>=19'; break
        if any(x!=1 for x in sj): closed=True; why='(a) leaf leg has side degree>1'; break
        used={j:2,o:max(0,2*e-2)}
        if used[o]>D[o]: closed=True; why='(c) other leg failures at Y'; break
        # deficits of other unshared points
        dj=do=0
        for k,x in enumerate(S):
            if x[0]=='sh': continue
            leg=int(x[0][1]); dfc=max(0,4-x[3])
            if leg==j: dj+=dfc
            else: do+=dfc
        if used[j]+dj>D[j] or used[o]+do>D[o] or used[j]+dj+used[o]+do>TOT+ (2 if row=='row34' else 0):
            closed=True; why='(b) budgets'; break
    cnt[why if closed else 'open']+=1
    if not closed: keep.append(line)
print(dict(cnt))
open(f+'.leafeq_open','w').writelines(keep)
