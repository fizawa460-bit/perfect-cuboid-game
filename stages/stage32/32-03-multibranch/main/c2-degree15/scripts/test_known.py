import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sym import *
# p=13 {1,1,5,5} alternating: 0,inf have k=6; +-1 k=1; +-i k=5 ; y->-y (M=diag(-1,1)) fixed legs: expect 200
n=13; t=(6,6,1,1,5,5)
Mneg=[M for M in INVOL if perm_on_B(M)==(0,1,3,2,5,4)][0]
print('p13 1155 y->-y', fix_count(n,type_data(n,t),Mneg)[0], 'N', H(n,[ktype(n,k) for k in t]))
# all involutions in stabilizer, p=11 adjacency classes
for n,t in [(11,(5,5,1,4,1,4)),(11,(5,5,2,3,2,3)),(11,(5,5,1,1,4,4)),(11,(5,5,2,2,3,3)),(13,(6,6,1,5,1,5))]:
    S=[M for M in GROUP if tuple(t[j] for j in perm_on_B(M))==t]
    print(n,t,'N',H(n,[ktype(n,k) for k in t]),'|Stab|',len(S),[ (perm_on_B(M), fix_count(n,type_data(n,t),M)[0]) for M in S if order(M)==2])
