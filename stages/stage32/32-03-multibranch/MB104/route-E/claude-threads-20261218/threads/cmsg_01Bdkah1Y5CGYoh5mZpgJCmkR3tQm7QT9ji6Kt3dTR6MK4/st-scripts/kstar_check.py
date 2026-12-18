# checks for Lemma K*:
# (1) u = sinh(rho) cos(theta) and cosh(rho) solve Delta_h u = 2u (disk model finite differences)
# (2) psi = (1 - cosh rho / cosh 1)/2 solves Delta_h psi - 2 psi = -1
# (3) J closed form vs quadrature
# (4) random holomorphic near-isometries G of the disk: |grad_h w(0)| / sup_{B_h(0,1)} |w| <= G1 + G2*(...)/eps
import math, cmath, random
r=math.tanh(0.5)
def rho(z): return 2*math.atanh(abs(z))
def lam(z): return 2/(1-abs(z)**2)
def lap_h(f,z,h=1e-4):
    return ((f(z+h)+f(z-h)+f(z+1j*h)+f(z-1j*h)-4*f(z))/h**2)/lam(z)**2
u=lambda z: math.sinh(rho(z))*math.cos(cmath.phase(z)) if z!=0 else 0.0
u0=lambda z: math.cosh(rho(z))
psi=lambda z: (1-math.cosh(rho(z))/math.cosh(1))/2
mx=0
for z in (0.1+0.2j,0.3-0.1j,-0.25+0.3j,0.05+0.4j):
    mx=max(mx,abs(lap_h(u,z)-2*u(z)),abs(lap_h(u0,z)-2*u0(z)),abs(lap_h(psi,z)-2*psi(z)+1))
print("(1)(2) max residual",mx)
N=200000; J=sum((1-((k+.5)*r/N)**2/r**2)*4/(1-((k+.5)*r/N)**2)**2 for k in range(N))*r/N
G1=4/(math.pi*math.sinh(1)); JJ=math.sinh(1)+1-(math.sinh(1)-1)/r**2; G2=(JJ/2)*(1+(1-1/math.cosh(1)))
print("(3) J quad",J,"closed",JJ)
random.seed(1); worst=0
def w_of(G,dG,z): return math.log(abs(dG(z))*(1-abs(z)**2)/(1-abs(G(z))**2))
for t in range(400):
    n=random.randint(2,6); sc=10**random.uniform(-4,-1.5)
    a=[complex(random.gauss(0,1),random.gauss(0,1))*sc/k**random.uniform(0,2) for k in range(2,n+1)]
    a1=1+complex(random.gauss(0,1),random.gauss(0,1))*sc*0.3
    G=lambda z: a1*z+sum(c*z**k for k,c in zip(range(2,n+1),a))
    dG=lambda z: a1+sum(k*c*z**(k-1) for k,c in zip(range(2,n+1),a))
    # sup |w| on |z|<=r : boundary + interior grid
    sup=0
    for i in range(1,25):
        for j in range(72):
            z=r*i/24*cmath.exp(2j*math.pi*j/72); sup=max(sup,abs(w_of(G,dG,z)))
    sup=max(sup,abs(w_of(G,dG,0)))
    h=1e-6
    gx=(w_of(G,dG,h)-w_of(G,dG,-h))/(2*h); gy=(w_of(G,dG,1j*h)-w_of(G,dG,-1j*h))/(2*h)
    grad=math.hypot(gx,gy)/2
    bound=G1*sup+G2*(math.exp(2*sup)-1-2*sup)
    worst=max(worst,grad/bound)
print("(4) max grad/bound over 400 random maps",worst)
# (5) sign check of the Liouville equation: Delta_h w = e^{2w}-1 for w = log|G'|_hyp (disk model)
G=lambda z: 0.9*z+0.05*z*z-0.02j*z**3; dG=lambda z: 0.9+0.1*z-0.06j*z*z
ww=lambda z: math.log(abs(dG(z))*(1-abs(z)**2)/(1-abs(G(z))**2))
res=max(abs(lap_h(ww,z,1e-3)-(math.exp(2*ww(z))-1)) for z in (0.1+0.1j,-0.2+0.3j,0.35j,0.3))
print("(5) max |Delta_h w-(e^{2w}-1)| =",res,"  (w ~",ww(0.3),")")
# (6) l=1 kernel coefficient for radius R and the constant 4/(pi sinh R) e^{R-1}
for R in (1.0,1.5,2.0,3.0): print("(6) R",R,"4/(pi sinh R)=",4/(math.pi*math.sinh(R)),"  e^{R-1}*that=",math.exp(R-1)*4/(math.pi*math.sinh(R)))
