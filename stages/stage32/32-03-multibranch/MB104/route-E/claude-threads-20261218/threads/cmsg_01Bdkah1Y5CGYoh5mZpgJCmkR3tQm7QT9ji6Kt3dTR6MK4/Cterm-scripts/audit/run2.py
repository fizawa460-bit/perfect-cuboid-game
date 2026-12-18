import sys, math; sys.path.insert(0,'/home/user/work/auditC'); import chain as C, et
from multiprocessing import Pool
def econs(t): return et.h(t)*4+math.pi/3-math.pi
jobs=[]
for eps in (0.13,0.235,0.2357):
  for t in (1.9,1.95,2.0,2.05):
    jobs.append(("C''",eps,t,"exact*0.999"))
  jobs.append(("C''",eps,2.0,"disk"))
  jobs.append(("C''",eps,2.0,"fine"))
def f(j):
  row,eps,t,mode=j
  e=econs(t)*0.999 if mode!="sub" else None
  st=(C.S,C.DIA) if mode!="disk" else (C.DISK,C.S,C.DIA)
  if mode in("disk","fine"): e=2.055543
  b,i=C.bound(row,eps0=eps,Cmode=(t,e),starts=st,h=(0.001 if mode=="fine" else 0.005))
  return j,e,b,i
if __name__=='__main__':
  with Pool(4) as p:
    for j,e,b,i in p.map(f,jobs): print(j,"e=%.5f"%e,"%.4f"%b,i,flush=True)
