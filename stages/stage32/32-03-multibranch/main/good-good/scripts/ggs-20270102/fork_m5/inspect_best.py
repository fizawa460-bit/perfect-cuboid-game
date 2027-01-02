import numpy as np, pickle, sys
sys.path.insert(0,'/tmp/gg2/fork_m5')
from prog import score
m=5
d=pickle.load(open('covers5.pkl','rb'))['covers']
best=None
for tt,lst in d.items():
    for P,Q,S in lst:
        s,info=score(S,m)
        if best is None or s<best[0]: best=(s,info,S,tt)
s,(a,b,c,j,c1),S,tt=best
print('score',s,'tt',tt)
S=np.array(S); za,zb,zc=S[a],S[b],S[c]
al=2*(zb+zc-2*za)/(zb-zc); be=2*(zb-za)-al*zb
rest=np.array([S[i] for i in range(len(S)) if i not in (a,b,c)])
Y=(al*rest+be)/(rest-za)
mu=np.roots([1,-c1,1]); print('c1',c1,'mu',mu,'|mu|',abs(mu))
D=[2,c1]
for k in range(2,22): D.append(c1*D[-1]-D[-2])
Yo=list(np.delete(Y,j))
for k in range(3,22,2):
    i=int(np.argmin(np.abs(np.array(Yo)-D[k]))); print(k,np.round(D[k],6),np.round(Yo[i],6),'rel %.2e'%(abs(D[k]-Yo[i])/max(1,abs(Yo[i]))))
