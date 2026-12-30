exec(open('covers4s.py').read().split('res={}\ntot=0')[0])
import pickle
res=pickle.load(open('covers4_final.pkl','rb'))
tt=((1,1,1,1),(1,1,1,1),(2,1,1),(2,2),(2,1,1),(2,2)); cnt=need[tt]
nvar,PQ,eqs,rest,A,Bv=build(tt)
found=[]; tries=0
while len(found)<cnt and tries<20000:
    tries+=1
    x0=(rng.normal(size=nvar)+1j*rng.normal(size=nvar))*rng.choice([0.3,0.5,1,2,4,8])
    x=newton(eqs,x0,it=80)
    if x is None: continue
    Pc,Qc=PQ(x)
    if not valid(Pc,Qc,tt): continue
    found.append((Pc,Qc))
    if len(found)>=40: break
print('raw valid',len(found),tries)
res.setdefault(tt,[]); res[tt]+=found
pickle.dump(res,open('covers4_pre.pkl','wb'))
