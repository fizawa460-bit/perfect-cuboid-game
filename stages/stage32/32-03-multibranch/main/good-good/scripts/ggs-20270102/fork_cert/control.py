# positive/negative controls for prog_cert
import sys; m=int(sys.argv[1]); sys.argv=['x',str(m)]
exec(open('/tmp/gg2/fork_cert/cert.py').read().split('# ---- main loop ----')[0])
rng=np.random.default_rng(5)
for trial in range(3):
    mu=complex(*rng.normal(size=2))*1.1
    pts=[np.inf,2,-2]+[mu**k+mu**-k for k in range(1,4*m+2,2)]
    M=rng.normal(size=4)+1j*rng.normal(size=4)
    S=np.array([M[0]/M[2] if z==np.inf else (M[0]*z+M[1])/(M[2]*z+M[3]) for z in pts]); rng.shuffle(S)
    a=prog_cert(D(S,1e-11)); S2=S.copy(); S2[4]+=1e-6; b=prog_cert(D(S2,1e-11))
    print('m',m,'exact progression: (total,inconclusive,by-matching)',a,' perturbed 1e-6:',b)
