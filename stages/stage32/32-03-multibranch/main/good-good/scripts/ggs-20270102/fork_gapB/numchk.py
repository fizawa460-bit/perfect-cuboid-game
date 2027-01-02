import numpy as np, sys, collections
exec(open('dbg2.py').read().split('for line in')[0])
cnt=collections.Counter(); worst=[]
cache={}
for line in open(f'surv{m}.txt'):
    f=line.split()
    if f[0]!='X': continue
    cv,a,bb,cc=map(int,f[1:5]); key=(cv,a,bb,cc)
    if key not in cache: cache={key:O_of(*key)}
    O=cache[key]
    if f[6]=='GEN':
        pi=list(map(int,f[7:10])); qi=list(map(int,f[10:13]))
        im=np.array([O[qi[pi.index(t)]] if t in pi else mob(O[pi],O[qi],O[t]) for t in range(len(O))])
    else:
        x=O[int(f[7])]; T=(O-x)/(O+x); im=x*(1-T)/(1+T)
    d=np.abs(O[None,:]-im[:,None]).min(1)/(1+np.abs(im))
    nb=(d>1e-8).sum(); cnt[nb]+=1
    if nb<5: worst.append(line.strip())
print(dict(sorted(cnt.items())[:12])); print('numerically <5 bad:',len(worst)); print(worst[:5])
