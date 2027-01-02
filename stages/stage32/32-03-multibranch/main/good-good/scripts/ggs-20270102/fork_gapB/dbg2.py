import numpy as np, sys
m=int(sys.argv[1]); N=2*m+4
buf=np.fromfile(f'simple{m}.bin').reshape(-1,N,3)
def O_of(cv,a,bb,cc):
    S=buf[cv,:,0]+1j*buf[cv,:,1]
    za,zb,zc=S[a],S[bb],S[cc]; al=2*(zb+zc-2*za)/(zb-zc); be=2*(zb-za)-al*zb
    O=[]
    for i in range(N):
        if i in (a,bb,cc): continue
        w=(al*S[i]+be)/(S[i]-za); P=np.sqrt(w+2); M=np.sqrt(w-2); A=(P+M)/2; Bq=(P-M)/2
        z1,iz=(A,1/A) if abs(A)>=abs(Bq) else (1/Bq,Bq)
        O+= [z1,-z1,iz,-iz]
    return np.array(O)
def mob(p,q,t):
    a,b,c=p; l=((t-a)*(c-b))/((t-b)*(c-a)); a,b,c=q
    return (a*(c-b)-l*b*(c-a))/((c-b)-l*(c-a))
for line in open(f'surv{m}.txt'):
    f=line.split()
    if f[0]!='X': continue
    cv,a,bb,cc=map(int,f[1:5]); O=O_of(cv,a,bb,cc)
    if f[6]=='GEN':
        pi=list(map(int,f[7:10])); qi=list(map(int,f[10:13]))
        im=[]
        for t in range(len(O)):
            if t in pi: im.append(O[qi[pi.index(t)]])
            else: im.append(mob(O[pi],O[qi],O[t]))
    else: continue
    d=np.array([np.abs(O-v).min()/(1+abs(v)) for v in im])
    print(line.strip(), 'numgood', (d<1e-6).sum(), 'dist sorted', np.round(np.sort(d)[-6:],6))
