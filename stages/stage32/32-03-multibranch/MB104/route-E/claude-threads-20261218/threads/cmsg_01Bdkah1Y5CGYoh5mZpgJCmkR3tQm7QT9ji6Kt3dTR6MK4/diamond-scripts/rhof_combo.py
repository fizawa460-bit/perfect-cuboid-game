"""Combine the (unaudited) Lemma-R chain (rhof-scripts/chainS_rhof.py, imported read-only) with the diamond-discharge
start grid gD2.json.  Starts: disk + audited Lemma S (ugrid.json) + gD2 (this work)."""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rhof-scripts'))
import chainS_rhof as C
UG=[(float(k),v) for k,v in json.load(open(sys.argv[1])).items()]
GD=[(float(k),v) for k,v in json.load(open(sys.argv[2])).items()]
for mode in ("old","two"):
    C.MODE=mode
    for lab,st in [("(ii')+S grid",C.build_starts(True,UG)),("(ii')+S+diamond-discharge",C.build_starts(True,UG+GD))]:
        out=[]
        for rl,rk in C.ROWS:
            b,info=C.bound(st,True,**rk); out.append("%s %.4f (T*=%.2f)"%(rl,b,info[0]))
        print("[%s] %-28s "%(mode,lab)+" | ".join(out),flush=True)
