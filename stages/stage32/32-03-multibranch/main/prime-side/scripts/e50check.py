import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from symfix import layers
from wew2 import bound2
from wewall import bound
p=7
for T in [(1,1,2,2,3,3),(0,2,2,2,3,3),(1,2,1,2,3,3),(0,1,2,3,3,3),(1,1,1,3,3,3),(2,2,2,2,2,2)]:
    AT,subs,fix,exact=layers(p,T)
    for S in sorted(subs,key=len):
        if fix[S][0]==0 or len(S)==1: continue
        b2=[float(bound2(p,list(d))) for d,h in fix[S][1]]
        b1=[bound(p,list(d)) for d,h in fix[S][1]]
        print(T,'|H|',len(S),'fix',fix[S][0],'exact',exact[S],'placements',[(len([x for x in d if x!=(1,)*p]),h) for d,h in fix[S][1]],'K3-new',b1,'two-sided',b2)
