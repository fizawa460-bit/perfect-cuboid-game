import pickle,glob,numpy as np,sys
S=[]
for f in sys.argv[1:]: S+=pickle.load(open(f,'rb'))
out=[]
for v,lam in S:
    a1,a0,b0,c1,c0,d0=v
    ra=np.roots([1,a1,a0]); rc=np.roots([1,c1,c0])
    pts1=list(ra)+[-b0,1]; pts2=list(rc)+[-d0,-1]
    def md(p): return min(abs(p[i]-p[j]) for i in range(len(p)) for j in range(i+1,len(p)))
    if md(pts1)<1e-5 or md(pts2)<1e-5: continue
    c=1/(2*lam)
    out.append((c,v))
cs=[]
for c,v in out:
    if not any(abs(c-x)<1e-7 and np.linalg.norm(v-w)<1e-6 for x,w in cs): cs.append((c,v))
for c,v in sorted(cs,key=lambda t:(round(t[0].real,6),round(t[0].imag,6))):
    sym = abs(v[3]+v[0])<1e-6 and abs(v[4]-v[1])<1e-6 and abs(v[5]+v[2])<1e-6
    print("%.12f %+.12fi"%(c.real,c.imag), "sym" if sym else "")
print(len(S),len(out),len(cs))
