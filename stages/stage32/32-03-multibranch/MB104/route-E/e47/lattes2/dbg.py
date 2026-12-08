import scan2, numpy as np, mpmath as mp
from mixlib import *
orig=scan2.true_count
def tc(t1,t2,A1,B1,A2,B2,key,off):
    r=orig(t1,t2,A1,B1,A2,B2,key,off)
    if r>3:
        print("TC",r,t1['lg'].L,t1['lg'].T,t2['lg'].L,t2['lg'].T,(A1,B1,A2,B2),"dps",t1['lg'].dps,t2['lg'].dps)
        for v,k,b in t1['lg'].pts: print("   1:",mp.nstr(v,12),NM[k],b)
        for v,k,b in t2['lg'].pts: print("   2:",mp.nstr(v,12),NM[k],b)
        raise SystemExit
    return r
scan2.true_count=tc
scan2.scan_a(5,["M0'/M0'"])
