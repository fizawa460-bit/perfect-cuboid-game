from octo import *
from fractions import Fraction as Fr
import sys
Lmax=int(sys.argv[1])
for L in range(2,Lmax+1):
    found={}
    for js in itertools.product(range(2,8),repeat=L):
        js=list(js)
        if not closes(js): continue
        m=sum(j-2 for j in js); Q=6+L-m
        if Q<=0: continue
        found[canon(js)]=Fr(Q,L)
    top=sorted(found.items(),key=lambda kv:-kv[1])
    mx=max(found.values()) if found else None
    print("L=",L,"n=",len(found),"max Q/L=",mx)
    for k,v in top:
        if v>Fr(4,3) or (v>Fr(9,7) and 2 in k): print("   ",k,"m=",sum(j-2 for j in k),"Q/L=",v)
