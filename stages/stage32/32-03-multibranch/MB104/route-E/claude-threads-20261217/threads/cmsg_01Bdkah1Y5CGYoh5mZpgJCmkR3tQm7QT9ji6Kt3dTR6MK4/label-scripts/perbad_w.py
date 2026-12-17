import itertools
def best(deg):
    top=(-1e9,None)
    labs=[None,0,1,2,3]
    for lab in itertools.product(labs,repeat=deg):
        ok=all(not(lab[i] is not None and lab[(i+1)%deg] is not None and lab[i]!=lab[(i+1)%deg]) for i in range(deg))
        if not ok or all(x is None for x in lab): continue
        hpos=[i for i in range(deg) if lab[i] is not None]
        for cone in itertools.product([0,1],repeat=len(hpos)):
            cs={hpos[t] for t in range(len(hpos)) if cone[t]}
            if any(((i+1)%deg) in cs for i in cs): continue
            e=len(cs); charge=e*WE; interior=False
            for comp in set(x for x in lab if x is not None):
                touch=[lab[i]==comp or lab[(i+1)%deg]==comp for i in range(deg)]  # triangle i=(b,u_i,u_i+1)
                if all(touch): charge+=WX*(6-deg); interior=True; continue
                # count maximal runs
                runs=sum(1 for i in range(deg) if touch[i] and not touch[i-1])
                charge+=runs*WX*(7/3)
            if charge>top[0]: top=(charge,lab,cs)
    return top

import sys
for name,Bs,Bc in [("count |H| (seedless note)",1,1),("Psi16 loss, Bc=6",11,6),("Psi16 loss, matched anchors Bc=2",11,2),("K_near loss, Bc=0",3,0),("C' loss",49/3,26/3),("C' matched Bc=14/3",49/3,14/3)]:
    WX=Bs+Bc/2; WE=(Bs+Bc)/2
    if name.startswith("count"): WX=1.5; WE=1
    s=best(8); c=best(4)
    print("%-34s smooth b: %.2f (+own %.2f = %.2f)   cone b: %.2f"%(name,s[0],Bs,s[0]+Bs,c[0]))
