import numpy as np
rng=np.random.default_rng(1)
th=np.exp(2j*np.pi*np.arange(4096)/4096)
def wind(v): return int(np.round(np.sum(np.diff(np.unwrap(np.angle(np.append(v,v[0])))))/(2*np.pi)))
# (1) their stated Rouche: |f+g|<|f|+|g| => Z(f)=Z(f+g) ; counterexample f=z, g=-z+1/2 on unit circle
z=th; f=z; g=-z+0.5
print('cond holds:', np.all(np.abs(f+g)<np.abs(f)+np.abs(g)), 'Z(f)=',wind(f),'Z(f+g)=',wind(f+g))
# (2) N3: random univalent phi_i (small perturbation of affine) on unit disc, zeros v,w; count zeros of phi1^4-phi2^4
stats={}; viol=0; tested=0
for t in range(4000):
    v=(rng.normal()+1j*rng.normal())*0.3; w=(rng.normal()+1j*rng.normal())*0.3
    if abs(v)>0.8 or abs(w)>0.8: continue
    c1=np.exp(1j*rng.uniform(0,2*np.pi))*rng.uniform(.5,2); c2=c1*np.exp(1j*rng.normal()*0.3)*rng.uniform(.7,1.4)
    e1,e2=rng.normal(size=2)*0.15
    phi1=c1*(z-v)*(1+e1*(z-v)); phi2=c2*(z-w)*(1+e2*(z-w))   # univalent on disc for small e
    ang=np.unwrap(np.angle(phi1/phi2)); width=ang.max()-ang.min()
    if width>=np.pi/2: continue
    tested+=1
    Z=wind(phi1**4-phi2**4); stats[Z]=stats.get(Z,0)+1
    if Z<3: viol+=1
print('N3 tested',tested,'zero counts',stats,'violations',viol)
