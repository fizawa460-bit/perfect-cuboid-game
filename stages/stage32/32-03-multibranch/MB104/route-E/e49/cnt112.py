import pickle,mpmath
mpmath.mp.dps=60
def P(s):
    s=s.strip('()').replace(' ','')
    k=max(s.rfind('+'),s.rfind('-'))
    while s[k-1] in 'eE': k=max(s.rfind('+',0,k-1),s.rfind('-',0,k-1))
    return mpmath.mpc(mpmath.mpf(s[:k][:90]),mpmath.mpf(s[k:-1][:90]))
r=pickle.load(open('h7_112233_24000.pkl','rb'))
V=[[P(s) for s in c] for c,e in r]
def nd(idx):
    keys=set(tuple(mpmath.nstr(v[i],25) for i in idx) for v in V); return len(keys)
print('entries',len(V),'distinct full',nd(range(6)),'distinct n1',nd([1]),'distinct n0',nd([0]))
