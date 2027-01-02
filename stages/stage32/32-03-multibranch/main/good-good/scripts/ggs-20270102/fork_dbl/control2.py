# positive control for the pairing pipeline: R=(w-mu)(w-1/mu)/((w-2)(w-1/2)) is invariant under w->1/w,
# so R(3)=R(mu^2) must force mu^2 in {3,1/3} (non-cyclotomic factor must survive)
from cover import *
F=PF(67108859)
pt=lambda n,d:(F.norm(n),F.norm(d))
a=pt([0,1],[1]); b=pt([1],[0,1]); c=pt([2],[1]); d=pt([1],[2]); e=pt([3],[1]); f=pt([0,0,1],[1])
cond=F.sub(F.mul(formval(F,[a,b],e),formval(F,[c,d],f)),F.mul(formval(F,[a,b],f),formval(F,[c,d],e)))
g=gcdall(F,[cond,cond]); r,cy=strip_cyclo(F,g)
inv3=pow(3,F.p-2,F.p)
print('non-cyclotomic rest degree',len(r)-1,'cyclo',cy)
for cand in [3,inv3]:
    print('mu^2 =',cand,'divides:',len(F.divmod_(r,F.norm([-cand,0,1]))[1])==0)
q,_=F.divmod_(r,F.mul(F.norm([-3,0,1]),F.norm([-inv3,0,1])))
q=F.smul(F.inv(q[-1]),q); print('extra factor (monic, mod p):',[int(x) if x<F.p//2 else int(x)-F.p for x in q])
