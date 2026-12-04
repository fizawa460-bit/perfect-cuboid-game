import pickle, mpmath as mp, sys
mp.mp.dps=2480
d=pickle.load(open('/tmp/claude-0/K5hp_anti.pkl','rb'))
for ix in map(int,sys.argv[1:]):
    t,re,im,_=d[ix]; K=mp.mpc(mp.mpf(re),mp.mpf(im))
    # singleton test
    print(ix,'K in Q(i)?', bool(mp.pslq([K.real,1],maxcoeff=10**1200,maxsteps=10**6)) and bool(mp.pslq([K.imag,1],maxcoeff=10**1200,maxsteps=10**6)),flush=True)
    s2=mp.sqrt(2); pw=[mp.mpc(1)]
    for j in range(16): pw.append(pw[-1]*K)
    for D in (4,6,8,12,16):
        v=[pw[j].real+s2*pw[j].imag for j in range(D+1)]
        rel=mp.pslq(v,maxcoeff=10**(2300//(D+1)),maxsteps=10**7)
        ok = rel and abs(mp.polyval(rel[::-1],K))<mp.mpf(10)**-1500*abs(K)**D
        print(ix,'deg over Q <=',D,':',bool(ok),flush=True)
        if ok: break
