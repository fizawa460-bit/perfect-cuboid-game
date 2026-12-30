exec(open("close4s.py").read().split("\nres=pickle.load")[0])
import pickle
res=pickle.load(open('covers4_final.pkl','rb'))
tt=((1,1,1,1),(1,1,1,1),(2,1,1),(2,2),(2,1,1),(2,2)); cnt=need[tt]
have=res[tt][:]
nvar,PQ,eqs,rest,A,Bv=build(tt)
tries=0
while len(have)<cnt and tries<60000:
    tries+=1
    x0=(rng.normal(size=nvar)+1j*rng.normal(size=nvar))*rng.choice([0.1,0.3,0.5,1,2,4,8,16])
    x=newton(eqs,x0,it=100)
    if x is None: continue
    Pc,Qc=PQ(x)
    if not valid(Pc,Qc,tt): continue
    if any(match((Pc,Qc),h) for h in have): continue
    have.append((Pc,Qc)); print('new at',tries,flush=True)
print(len(have),tries)
res[tt]=have
pickle.dump(res,open('covers4_pre.pkl','wb'))
