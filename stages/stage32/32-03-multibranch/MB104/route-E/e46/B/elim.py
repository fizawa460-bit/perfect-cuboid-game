#!/usr/bin/env python3
"""one-sided injectivity test: reorder variables (side vars first, shared last), msolve -e, then degree of elimination ideal.
usage: elim.py file.ms"""
import sys,subprocess,re,time
f=sys.argv[1]
L=open(f).read().strip().split("\n")
V=L[0].split(","); P=L[1]; polys="\n".join(L[2:])
shared=[v for v in V if re.match(r"^(c|wp|wq)\d",v)]
side=[v for v in V if v not in shared]
o=f.replace(".ms","_re.ms")
open(o,"w").write(",".join(side+shared)+"\n"+P+"\n"+polys+"\n")
t=time.time()
r=subprocess.run(["msolve","-t","4","-g","2","-e",str(len(side)),"-f",o,"-o",o+".gb"],capture_output=True,text=True)
t1=time.time()-t
txt=open(o+".gb").read()
body=txt[txt.index("["):]
body=body.strip().rstrip(":").strip()
assert body[0]=="[" and body[-1]=="]"
els=[e.strip() for e in body[1:-1].split(",\n")]
J=[e for e in els if not any(re.search(r"\b"+re.escape(s)+r"\b",e) for s in side)]
o2=f.replace(".ms","_J.ms")
open(o2,"w").write(",".join(shared)+"\n"+P+"\n"+",\n".join(J)+"\n")
t=time.time()
r2=subprocess.run(["msolve","-t","4","-v","1","-P","1","-f",o2,"-o",o2+".out"],capture_output=True,text=True)
t2=time.time()-t
dims=re.findall(r"Dimension of quotient: (\d+)",r2.stdout)
print(f"shared={len(shared)} side={len(side)} |GBelim|={len(els)} |J|={len(J)} t_elim={t1:.1f}s t_J={t2:.1f}s degJ={dims}")
