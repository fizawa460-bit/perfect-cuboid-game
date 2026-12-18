# Local Rouche / separation checks for good radius rg=1.2, eps0=0.549 (all hyperbolic, exact formulas).
import math
pi=math.pi; L=math.acosh(1+math.sqrt(2)); Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
rin=math.acosh(math.cosh(Rc)/math.cosh(L/2)); h=Rc+rin
rg=1.2; eps=0.999*math.asinh(math.sin(pi/8)*math.sinh(rg))
def rot(th,r): return 2*math.asinh(math.sin(th/2)*math.sinh(r))
# circle radii chosen
rf=rg-Rc; re=0.30; rv=0.70
print("eps0=%.5f  rin=%.4f h=%.4f"%(eps,rin,h))
print("face  : radius %.4f <= rg-Rc=%.4f ; disp(2pi/3)=%.4f > eps0 %s"%(rf,rg-Rc,rot(2*pi/3,rf),rot(2*pi/3,rf)>eps))
print("edge  : radius %.4f <= rg-l/2=%.4f ; disp(pi)=%.4f > eps0 %s"%(re,rg-L/2,2*re,2*re>eps))
print("vertex: radius %.4f <  l/2=%.4f, <=rg ; disp(pi/4)=%.4f > eps0 %s"%(rv,L/2,rot(pi/4,rv),rot(pi/4,rv)>eps))
print("LemmaZ: eps0 < 2r (r=%.2f) %s"%(rv,eps<2*rv))
# separations (distance between locations, needed > sum of radii)
d_v_oppmid=h; d_v_adjface=h+rin; d_face_adjmid=None
# face centre of triangle T to midpoint of an edge of a neighbouring triangle (not the shared edge):
# put shared edge midpoint m0; neighbour's face centre f' at rin beyond; its other edge midpoints at rin from f' at angle 2*pi/3 from m0 direction
ch=math.cosh(2*rin)*0+ (math.cosh(rin)*math.cosh(rin)-math.sinh(rin)*math.sinh(rin)*math.cos(2*pi/3))
d_fp_mid=math.acosh(ch)   # distance f' to other midpoint (sanity: should be 2*asinh(sin(pi/3) sinh rin))
# distance from f (at -rin from m0) to that midpoint: use coordinates in hyperboloid
import numpy as np
def pt(r,th): return np.array([math.cosh(r),math.sinh(r)*math.cos(th),math.sinh(r)*math.sin(th)])
def dist(p,q): return math.acosh(max(1.0,p[0]*q[0]-p[1]*q[1]-p[2]*q[2]))
def boost(d): return np.array([[math.cosh(d),math.sinh(d),0],[math.sinh(d),math.cosh(d),0],[0,0,1]])
f=pt(rin,pi); fp=pt(rin,0.0)
mid2=boost(rin)@pt(rin,pi-2*pi/3)  # from f' toward a midpoint at angle 2pi/3 from direction back to m0
d_face_adjmid=dist(f,mid2)
d_ff=2*rin
d_ee=2*math.asinh(math.sin(pi/4)*math.sinh(L/2))
d_vv=2*math.asinh(math.sin(pi/4)*math.sinh(L))
d_v_mid2=math.acosh(math.cosh(L)*math.cosh(L/2))
d_ff_sameσ=2*math.asinh(math.sin(pi/4)*math.sinh(Rc))
rows=[("vertex - opposite edge midpoint",d_v_oppmid,rv+re),("vertex - adjacent face centre",d_v_adjface,rv+rf),
("face - neighbour's other midpoint",d_face_adjmid,rf+re),("face - adjacent face (diff class)",d_ff,2*rf),
("edge - edge via bad vertex (angle pi/2)",d_ee,2*re),("vertex - vertex (non-adjacent, angle pi/2)",d_vv,2*rv),
("vertex - midpoint of (b,u), angle pi/2",d_v_mid2,rv+re),("face-face same sigma (min)",d_ff_sameσ,2*rf)]
for name,d,s in rows: print("%-42s d=%.4f  radii sum=%.4f  ok=%s"%(name,d,s,d>s))
