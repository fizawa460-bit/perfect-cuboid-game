"""E40: degree-7 spread covers (chordal gap > 1e-2, as E31 s26) from all_7_exact.pkl to a plain pickle (complex + string hp). Needs mpmath>=1.4 to read the input."""
import pickle,numpy as np,mpmath as mp
d=pickle.load(open('/mnt/project-files/fastmono/all_7_exact.pkl','rb'))
def chord(a,b):
    if a is None and b is None: return 0.0
    if a is None: return 1/np.sqrt(1+abs(b)**2)
    if b is None: return 1/np.sqrt(1+abs(a)**2)
    return abs(a-b)/np.sqrt((1+abs(a)**2)*(1+abs(b)**2))
def conv(e):
    p,q,an,aut=e
    an2={}
    for y in range(6):
        an2[y]=([None if z is None else complex(z) for z in an[y][0]],[None if z is None else complex(z) for z in an[y][1]])
    hp={}
    for y,zs in an.get('hp',{}).items():
        hp[y]=[None if z is None else (mp.nstr(mp.re(z),45),mp.nstr(mp.im(z),45)) for z in zs]
    an2['hp']=hp
    return (np.array([complex(x) for x in p]),np.array([complex(x) for x in q]),an2,aut)
def spread(e):
    an=e[2]; pts=[z for y in range(6) for k in (0,1) for z in an[y][k]]
    m=min(chord(pts[i],pts[j]) for i in range(len(pts)) for j in range(i+1,len(pts)))
    return m>1e-2
out={}
for key in ('reps','all'):
    L=[conv(e) for e in d[key]]
    out[key]=[e for e in L if spread(e)]
    print(key,len(L),len(out[key]),flush=True)
pickle.dump(out,open('/mnt/project-files/fastmono/all_7_spread_plain.pkl','wb'))
