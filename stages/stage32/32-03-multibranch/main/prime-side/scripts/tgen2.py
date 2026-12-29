import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, itertools, time
from tgen import types, GJ
from hur import H, tk
from octa import CYC, fix_count, order, NAMES
p=int(sys.argv[1]); m=(p-1)//2
t0=time.time(); worst=None; cnt=0; nofull=0; lattes=0
for T in types(p):
    full=[b for b in range(6) if T[b]==m]
    if len(full)<2: nofull+=1; continue
    if sorted(T)==[0,0,m,m,m,m]: lattes+=1; continue
    npc=max(GJ(p,T,u,v) for u,v in itertools.combinations(full,2))
    S=0
    for pm in CYC:
        c=fix_count(p,T,pm)
        if c: S+=c
    cnt+=1
    r=npc/S if S else float('inf')
    if worst is None or r<worst[0]: worst=(r,T,npc,S)
    if r<=1: print('FAIL',T,npc,S)
print('p',p,'full-pair types (non-Lattes)',cnt,'Lattes',lattes,'no-full',nofull,'min Npc/Sym',worst,'time',round(time.time()-t0,1))
