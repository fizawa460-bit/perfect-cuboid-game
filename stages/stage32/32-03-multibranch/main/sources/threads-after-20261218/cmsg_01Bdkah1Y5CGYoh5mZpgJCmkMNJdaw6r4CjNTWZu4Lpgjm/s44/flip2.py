import sys,itertools
from flip import wflip,bflip,key
from nb2 import elems
from collections import Counter
def run(parts,f1,f2):
    n,nu,E=elems(parts,f1,f2)
    cls={key(*e[:4]):e[4] for e in E}
    ttf=[e for e in E if e[4]==(True,True,False)]
    res={}
    for order in ('WB','BW'):
        img=Counter();bad=0
        for e in ttf:
            T1pts={p for t in e[2] for p in t};T2pts={p for t in e[3] for p in t}
            a=min(T1pts&T2pts); r=None
            for m in order:
                r=(wflip if m=='W' else bflip)(e,a)
                if r not in (None,'NOTDISJ'): break
                r=None
            if r is None or r not in cls or not cls[r][2] or (cls[r][0] and cls[r][1]): bad+=1
            else: img[r]+=1
        res[order]=(len(ttf),bad,sum(v-1 for v in img.values()))
    return res
