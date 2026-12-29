import math
from rt import acb, arb
def make_loop(rng,amp,nh=2):
    cf=[[ (rng.gauss(0,1)+1j*rng.gauss(0,1))*amp*rng.choice([1,1,0.3]) for k in range(nh)] for j in range(4)]
    base=[1,-1,1j,-1j]
    def zf(t):
        zs=[];ds=[]
        for j in range(4):
            z=base[j]; d=0
            for k in range(len(cf[j])):
                e=complex(math.cos(2*math.pi*(k+1)*t),math.sin(2*math.pi*(k+1)*t))
                z+=cf[j][k]*(e-1); d+=cf[j][k]*2j*math.pi*(k+1)*e
            zs.append(acb(arb(repr(z.real)),arb(repr(z.imag)))); ds.append(acb(arb(repr(d.real)),arb(repr(d.imag))))
        return zs,ds
    return zf
