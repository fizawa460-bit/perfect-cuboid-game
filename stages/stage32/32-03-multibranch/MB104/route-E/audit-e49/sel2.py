import pickle,mpmath as mp,re
mp.mp.dps=160
def P(s):
    s=s.strip('()').replace(' ','')
    k=max(s.rfind('+'),s.rfind('-'))
    while s[k-1] in 'eE': k=max(s.rfind('+',0,k-1),s.rfind('-',0,k-1))
    return mp.mpc(mp.mpf(s[:k]),mp.mpf(s[k:-1]))
r=pickle.load(open('h7_112233_150.pkl','rb'))
V=[[P(s) for s in c] for c,e in r]
txt=open('poly7_112233_f28.gp').read().strip().rstrip(';').replace(' ','')
co={}
for term in re.findall(r'[+-]?[^+-]+',txt):
    m=re.match(r'([+-]?\d*)\*?(x(\^(\d+))?)?$',term)
    c=m.group(1); c=int(c) if c not in ('','+','-') else (-1 if c=='-' else 1)
    e=0 if m.group(2) is None else (int(m.group(4)) if m.group(4) else 1)
    co[e]=co.get(e,0)+c
print('deg',max(co),'terms',len(co))
def ev(z): return sum(mp.mpf(c)*z**e for e,c in co.items()), sum(abs(mp.mpf(c))*abs(z)**e for e,c in co.items())
idx=[i for i,v in enumerate(V) if (lambda a:abs(a[0])<a[1]*mp.mpf(10)**-100)(ev(v[1]))]
print('entries with n1 root of f28:',len(idx),'distinct n0',len(set(mp.nstr(V[i][0],30) for i in idx)))
pickle.dump(idx,open('idx56.pkl','wb'))
d=pickle.load(open('src112.pkl','rb'))
pickle.dump({'n':7,'prof':d['prof'],'covers':[d['covers'][i] for i in idx]},open('src56.pkl','wb'))
