# h(t): share of c=p0 from a smooth neighbour v with c' at +-3 (sector [-5pi/8,3pi/8]); h_sym(t): cone neighbour (sector [-pi/2,pi/2])
import sys,math; sys.path.insert(0,sys.argv[1]); import et
pi=math.pi
out=[]
for t in (1.6,1.8,1.9,2.0,2.1,2.2,2.3,2.4,2.6,3.0):
    h=et.h(t); hs=et.h(t,lo=-pi/2,hi=pi/2); hf=et.h(t,lo=-pi,hi=pi)
    e=pi/3+4*h-pi
    print("t=%.2f h=%.6f h_sym=%.6f full=%.6f  hsym>=h:%s  e=%.6f e*0.995=%.6f"%(t,h,hs,hf,hs>=h,e,0.995*e),flush=True)
