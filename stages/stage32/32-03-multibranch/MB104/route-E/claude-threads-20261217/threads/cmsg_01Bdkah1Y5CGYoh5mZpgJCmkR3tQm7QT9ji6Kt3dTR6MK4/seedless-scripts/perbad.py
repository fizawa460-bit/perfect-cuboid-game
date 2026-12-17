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
            e=len(cs); charge=e; interior=False
            for comp in set(x for x in lab if x is not None):
                touch=[lab[i]==comp or lab[(i+1)%deg]==comp for i in range(deg)]  # triangle i=(b,u_i,u_i+1)
                if all(touch): charge+=1.5*(6-deg); interior=True; continue
                # count maximal runs
                runs=sum(1 for i in range(deg) if touch[i] and not touch[i-1])
                charge+=runs*1.5*(7/3)
            if charge>top[0]: top=(charge,lab,cs)
    return top
print("smooth",best(8)); print("cone",best(4))
