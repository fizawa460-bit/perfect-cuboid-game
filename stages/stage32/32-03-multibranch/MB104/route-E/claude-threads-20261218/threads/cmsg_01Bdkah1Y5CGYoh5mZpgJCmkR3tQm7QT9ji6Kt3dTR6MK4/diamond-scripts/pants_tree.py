"""'Lonely diamond' surfaces: k slit octahedra (diamonds) + (k-2) octahedra slit along the perfect matching
{(0,2),(1,4),(3,5)} (pants: no cone, all 6 vertices on the 3 bigons), glued crosswise in a tree.
Expect: a = 2k-2, chi = 2, valences {4,8}, 2a+4 = 4k cones, all in diamond clusters [2,2,3,3]; every bigon endpoint's
outer slots are smooth (pattern SSSS).  Uses a copy (dex.py) of audit/diamond_example.build."""
from dex import build
M=[(0,2),(1,4),(3,5)]
def tree(k):
    # pants 0..k-3 in a path; leaves (diamonds) k-2..2k-3 fill the free matching edges
    n_p=k-2; slits=[]; nxt=n_p; used={i:[] for i in range(n_p)}
    for i in range(n_p-1):
        e=M[0] if i%2==0 else M[1]
        slits.append((i,e,i+1,e)); used[i].append(e); used[i+1].append(e)
    for i in range(n_p):
        for e in M:
            if e not in used[i]: slits.append((i,e,nxt,e)); nxt+=1
    return build(slits)
for k in (3,4,5,6,8):
    print(k, tree(k))
