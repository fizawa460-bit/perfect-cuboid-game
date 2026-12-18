import math
pi=math.pi
L=math.acosh(1+math.sqrt(2)); SIG=math.sqrt(1+(pi/L)**2); c=1/SIG
Rc=math.acosh(1/(math.tan(pi/8)*math.tan(pi/3)))
th=math.tanh(L/2)
def R(phi): return math.atanh(th/math.cos(phi))
def kappa(rho,n=4000):
    # smooth vertex: 16 right triangles, each angle pi/8 at v
    s=0.0; h=(pi/8)/n
    for i in range(n):
        phi=(i+0.5)*h
        s+=math.cosh(min(rho,R(phi)))-1
    return 16*s*h
print("Rc",Rc,"kappa(Rc)",kappa(Rc),2*pi/3)
base=math.exp(c*Rc)/(2*pi/3)
for rho in [0.70,0.75,0.7643,0.78,0.80,0.82,0.84,0.85,0.8607]:
    k=kappa(rho); print(rho,k/(2*pi/3), math.exp(c*rho)/k/base)
