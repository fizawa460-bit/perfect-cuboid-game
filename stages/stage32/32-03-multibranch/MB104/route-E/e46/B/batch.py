#!/usr/bin/env python3
"""For each case (n,g,jp,jpp): one-sided GB (msolve -g 2, timed), degree of quotient, staged joint test
(GB side1 + GB side2 renamed + nontriviality) -> expect [1] (no nontrivial pair) or not.
usage: batch.py n g jp jpp [timeout]"""
import sys,subprocess,time,re,os
n,g,jp,jpp=map(int,sys.argv[1:5]); TO=int(sys.argv[5]) if len(sys.argv)>5 else 300
D="/tmp/e46/B/sys/"
env=dict(os.environ,SIDES="1"); subprocess.run(["python3",D+"gen.py",str(n),str(g),str(jp),str(jpp),"0"],env=env,capture_output=True)
env=dict(os.environ,SIDES="2"); subprocess.run(["python3",D+"gen.py",str(n),str(g),str(jp),str(jpp),"1"],env=env,capture_output=True)
b1=f"{D}s1bN2_{n}_{g}_{jp}_{jpp}_0"; b2=f"{D}s2bN2_{n}_{g}_{jp}_{jpp}_1"
for b in (b1,b2): subprocess.run(["Singular","-q",b+".sing"],capture_output=True)
nv=open(b1+".ms").readline().count(",")+1
t=time.time()
try:
    r=subprocess.run(["msolve","-t","4","-g","2","-v","1","-f",b1+".ms","-o",b1+".gb"],capture_output=True,text=True,timeout=TO)
except subprocess.TimeoutExpired:
    print(f"n={n} g={g} jp={jp} jpp={jpp} nv1={nv} oneside GB TIMEOUT>{TO}s"); sys.exit()
t1=time.time()-t
gb=open(b1+".gb").read(); body=gb[gb.index("["):].strip().rstrip(":").strip()[1:-1]
G=[e.strip() for e in body.split(",\n")]
if G==["1"]:
    print(f"n={n} g={g} jp={jp} jpp={jpp} nv1={nv} oneside GB=[1] (no cover of this type) t={t1:.1f}s"); sys.exit()
# degree: vdim of the leading monomial ideal (Singular)
t=time.time()
V1=open(b1+".ms").readline().strip()
lead=[]
for e in G:
    # grevlex reduced GB from msolve: leading term is the first term printed? not guaranteed -> let Singular compute lead()
    pass
scr=f'ring S=(65521),({V1}),dp; ideal G={",".join(G)}; ideal L=lead(G); attrib(L,"isSB",1); print(vdim(L)); print(dim(L)); quit;'
open(b1+"_vd.sing","w").write(scr)
r=subprocess.run(["Singular","-q",b1+"_vd.sing"],capture_output=True,text=True,timeout=TO)
vd=r.stdout.split(); deg=vd[0] if vd and vd[1]=="0" else "posdim:"+" ".join(vd)
t2=time.time()-t
J=open(b2+".ms").read().strip().split("\n")
nt=[e for e in " ".join(J[2:]).split(",") if "y0" in e]
G2=[re.sub(r"\b(na|da|om|v|ap|aq|bx|by)1_",r"\g<1>2_",re.sub(r"\bsa1\b","sa2",x)) for x in G]
open(b2+"_st.ms","w").write(J[0]+"\n"+J[1]+"\n"+",\n".join(G+G2+nt)+"\n")
t=time.time()
try:
    r=subprocess.run(["msolve","-t","4","-g","2","-f",b2+"_st.ms","-o",b2+"_st.gb"],capture_output=True,text=True,timeout=TO)
    out=open(b2+"_st.gb").read(); res="(1) NO nontrivial pair" if re.search(r"\[1\]",out[-50:]) and "length of basis:      1 " in out else "NOT (1): "+out[out.index('length'):out.index('length')+40].replace("\n"," ")
except subprocess.TimeoutExpired:
    res=f"joint TIMEOUT>{TO}s"
t3=time.time()-t
print(f"n={n} g={g} jp={jp} jpp={jpp} nv1={nv} deg1={deg} tGB1={t1:.1f}s tVdim={t2:.1f}s joint: {res} t={t3:.1f}s")
