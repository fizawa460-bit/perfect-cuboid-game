import sys, itertools
sys.path.insert(0,'/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0/speedup-20261118')
from hurwitz_char import C
from math import factorial
vals=[0,None,1,-1,1j,-1j]
def img(x,k,inv):
    if inv:
        x = None if x==0 else (0 if x is None else 1/x)
    return None if x is None else x*(1j**k)
def idx(v):
    for i,w in enumerate(vals):
        if (v is None and w is None) or (v is not None and w is not None and abs(v-w)<1e-9): return i
G=[(k,inv) for k in range(4) for inv in (0,1)]
def act(t,g):
    out=[0]*6
    for i in range(6): out[idx(img(vals[i],*g))]=t[i]
    return tuple(out)
gp=int(sys.argv[1])
for n,ms in [(9,[1]),(10,[2,3]),(11,[2,3])]:
    profs=set()
    for m in ms:
        for ox in itertools.product(range(5),repeat=4):
            if sum(ox)!=2*gp+2 or any((n-o)%2 for o in ox): continue
            tx=tuple((n-o)//2 for o in ox)
            for t0 in range(gp):
                ty=(t0,gp-1-t0); oy=[n-2*t for t in ty]
                if min(oy)<0: continue
                if not any(oy[0]<=8+w and oy[1]<=8+m-w and oy[0]>=w and oy[1]>=m-w for w in range(m+1)): continue
                profs.add(ty+tx)
    seen=set(); reps=[]; tot=0
    for t in sorted(profs):
        if t in seen: continue
        orb={act(t,g) for g in G}; seen|=orb
        h=C(n,t)/factorial(n)
        if h: reps.append((t,h,len(orb))); tot+=h*len(orb)
    print(n, 'reps', len(reps), 'total', tot, 'gen', sum(h for _,h,_ in reps))
    print(' '.join(','.join(map(str,t)) for t,h,o in reps))
